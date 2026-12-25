"""Shared MCP plumbing for the vmware-aria tool modules.

The tool functions live in ``vmware_aria/mcp_server/tools/*.py`` grouped by domain
(resources, alerts, alert_definitions, capacity, anomaly, health, reports).
Each module registers its tools onto the single ``mcp`` instance defined here,
so this module must stay free of any import from the tool packages to avoid a
circular import (the tools import *from* ``_shared``, never the reverse).

What lives here:

* ``mcp`` — the one shared :class:`FastMCP` instance every tool registers on.
* ``_safe_error`` — agent-safe error stringifier (AriaApiError / ConnectionError
  teaching hints pass through; everything else is masked).
* ``_get_connection`` — lazy connection-manager helper.
* ``_target_name`` — audit display-name helper.
* ``_audit`` — the shared :class:`AuditLogger` for write tools.

``vmware_aria/mcp_server/server.py`` re-exports these (and every tool function) so the
historical import paths ``from vmware_aria.mcp_server.server import _safe_error, mcp, <fn>``
keep resolving.
"""


import json
import logging
import os
import ssl
import threading
from pathlib import Path
from typing import Any, Optional

from mcp.server.fastmcp import FastMCP
from vmware_policy import sanitize
from vmware_policy.pool import PoolTimeoutError

from vmware_aria.config import ConfigError, load_config
from vmware_aria.connection import AriaApiError, ConnectionManager
from vmware_aria.notify.audit import AuditLogger
from vmware_aria import __version__

logger = logging.getLogger("vmware_aria.mcp_server")


def _safe_error(exc: Exception, tool: str) -> str:
    """Return an agent-safe error string; log full detail server-side only.

    Raw exception text can carry API response bodies, internal paths, or
    host:port pairs. Full traceback goes to the server log; the agent sees only
    a control-char-stripped, length-capped message.

    The rule is a property, not a list: every exception this skill raises on
    purpose passes through, and only genuinely unplanned ones are reduced. That
    covers the builtin validation errors, ``AriaApiError`` (the connection
    layer's teaching errors — "404: list the parent collection first", "503:
    platform booting"), ``ConnectionError``, which ``connection.py`` raises when
    a host answers but is not an Aria suite-api endpoint, and ``ConfigError``,
    the missing-password error whose entire remedy is the env var name it
    carries.

    ``ConfigError`` is deliberately narrower than the ``OSError`` it subclasses.
    Allowing the base class through admitted every other OS-level failure with
    it, and ``sanitize()`` strips control characters and truncates — it redacts
    nothing. ``socket.gaierror`` quotes the name that failed to resolve; this
    package authored none of that text, and it reached the agent verbatim for as
    long as the base class was listed.

    Swapping the entry is necessary but not sufficient, which is why the
    ``ssl.SSLError`` reduction sits *ahead* of the allowlist rather than in it:
    ``ssl.SSLCertVerificationError`` inherits from ``ValueError`` as well as
    ``OSError``, and ``ValueError`` predates all of this. An allowlist cannot
    express "not this one", so the exclusion has to be checked first. Only
    ``ssl.SSLError`` — ``socket.gaierror`` and ``ConnectionRefusedError`` have
    ``OSError`` as their only base and are already reduced, so naming them here
    would make this guard sound broader than it is.

    Measured reach, so nobody has to guess: on this skill's own transport it
    never fires. httpx maps a certificate failure to ``httpx.ConnectError``,
    which is not an ``ssl.SSLError`` and not on the allowlist either, and
    ``connection.py`` translates it into an authored ``AriaApiError`` before it
    gets here. The guard covers a raw TLS error arriving by some other route;
    the leak that actually happened was ``connection.py`` interpolating that
    exception's text into a message the allowlist passes through.

    Anything else is reduced to its type — an unplanned exception's text was
    written for a developer reading a traceback, not for an agent choosing what
    to do next, and it is the one that can carry credentials.
    """
    logger.error("Tool %s failed", tool, exc_info=True)
    if isinstance(exc, ssl.SSLError):
        return f"{type(exc).__name__}: operation failed."
    if isinstance(
        exc,
        (
            AriaApiError, ValueError, FileNotFoundError, KeyError, PermissionError, ConnectionError, ConfigError,
            PoolTimeoutError,  # vmware-policy's own text: the target and the remedy, nothing from the platform
        ),
    ):
        return sanitize(str(exc), 300)
    return f"{type(exc).__name__}: operation failed."


_audit = AuditLogger()

_BASE_INSTRUCTIONS = (
    "VMware Aria Operations (vRealize Operations) monitoring, alerting, and capacity planning. "
    "Query VM/host/cluster metrics, manage alerts, check capacity and rightsizing recommendations, "
    "detect anomalies, and monitor Aria platform health. "
    "VCF Operations 9.x is the current product family name, including 9.1.1.0; "
    "a release omitted from an example or the bundled 9.1 API index is not an unsupported-version verdict. "
    "Use get_aria_health for the reported product version and base each requested capability on its own API evidence. "
    "A successful call establishes that operation worked in the observed scope, not that every tool is verified. "
    "Keep authentication/permission errors, individual missing endpoints and unverified features separate from "
    "whole-product compatibility. Preserve declared minimum versions and the indexed-path allowlist. "
    "For VM lifecycle operations use vmware-aiops. "
    "For NSX networking use vmware-nsx."
)

_TARGET_RULE = (
    " Choosing a target: every tool that queries Aria Operations takes `target`. "
    "Choose it from what the user asked. If the request does not say which "
    "instance, and more than one is configured, ask the user which one before "
    "querying. A result does not repeat the target that answered, so pass "
    "`target` explicitly and say in the answer which instance you queried."
)


def _target_instructions() -> str:
    """Server instructions that name the configured targets and how to choose one.

    ``initialize`` hands the client these instructions, and for a skill whose
    every tool takes ``target`` that text is the only place the client learns
    which targets exist. Without it the model calls tools with no target, gets
    whatever ``default_target`` happens to be, and answers confidently about the
    wrong system — measured on Monitor 2026-09-15, where a standalone ESXi host
    was the default and "how many VMs does the vCenter have" was answered from
    that host.

    Built from the loaded config on every call rather than written out here: a
    hardcoded sentence would drift from the operator's file the day they edit it.
    Never raises — a missing or broken config must not stop the server from
    starting, and the tools report that error themselves with the remedy.
    """
    try:
        cfg = load_config()
    except Exception as exc:  # noqa: BLE001 — instructions are advisory, startup is not
        # Say so rather than dropping the listing: a client shown no listing at
        # all cannot tell "this skill has no targets" from "this skill could not
        # read them", and the first reading is the one that produces a confident
        # answer about a system nobody chose. Only the exception's type — its
        # text quotes the config path.
        detail = f"could not be read ({type(exc).__name__}) — run `vmware-aria doctor`"
    else:
        listed = "; ".join(
            f"{name} ({t.host}{', default' if name == cfg.default_target else ''})"
            for name, t in cfg.targets.items()
        )
        detail = (
            f"{listed}. Each is a VCF Operations / Aria Operations instance"
            if listed
            else "none yet — add one under `targets:` in ~/.vmware-aria/config.yaml"
        )
    from vmware_aria.fleet_lcm import fleet_targets
    try:
        fleet_aliases = ", ".join(fleet_targets()) or "none"
    except Exception:
        fleet_aliases = "configuration unreadable"
    fleet_info = f" Fleet LCM aliases (separate service): {fleet_aliases}. Use explicit target with list_fleet_lcm_components/get_fleet_lcm_component; restart after Fleet configuration edits."
    return fleet_info + f"{_BASE_INSTRUCTIONS} Configured targets: {detail}.{_TARGET_RULE}"


mcp = FastMCP("vmware-aria", instructions=_target_instructions())

# FastMCP takes no version argument and leaves the lowlevel server's at
# None, which makes `initialize` answer with the MCP SDK's version rather
# than ours. Set it so a client can tell which release it is talking to.
mcp._mcp_server.version = __version__

# ---------------------------------------------------------------------------
# Connection helper
# ---------------------------------------------------------------------------

_conn_mgr: Optional[ConnectionManager] = None
# Calls run in worker threads at once (HLD §16): without the lock two first
# calls could each build a manager, and the loser's pool — with its logins —
# would be dropped unclosed.
_conn_mgr_lock = threading.Lock()


def _get_connection(target: Optional[str] = None) -> Any:
    """Return an AriaClient, lazily initialising the connection manager."""
    global _conn_mgr  # noqa: PLW0603
    mgr = _conn_mgr
    if mgr is None:
        with _conn_mgr_lock:
            if _conn_mgr is None:
                config_path_str = os.environ.get("VMWARE_ARIA_CONFIG")
                config_path = Path(config_path_str) if config_path_str else None
                config = load_config(config_path)
                _conn_mgr = ConnectionManager(config)
            mgr = _conn_mgr
    return mgr.connect(target)


def _target_name(target: Optional[str]) -> str:
    """Return display name for audit log entries."""
    return target or "default"


_DOCTOR_HINT = "Run 'vmware-aria doctor' to verify connectivity."

#: For an error about the request itself: a malformed id, an id Aria does not
#: hold, an endpoint this appliance's version lacks, a missing password env var.
#: The message already names the fix and doctor would report green, so telling
#: the model to verify connectivity sent it after the wrong problem (2026-10-24
#: conversation round: a non-UUID alert_id and a 9.x-only 404 both got it).
_FIX_IN_MESSAGE_HINT = "The error message says what to change; connectivity is not the problem."

#: HTTP statuses whose cause is the request, not the connection. 401/403 stay
#: with doctor: it is what checks the login.
_REQUEST_STATUSES = frozenset({400, 404, 409, 422})


def _hint_for(exc: Exception) -> str:
    """The ``hint`` that goes next to ``_safe_error``'s text in an error reply.

    ``ssl.SSLError``, ``json.JSONDecodeError`` and ``UnicodeError`` subclass
    ``ValueError`` but were not written by this skill and are about the
    endpoint, so they keep the doctor hint (the exclusion vmware-storage and
    vmware-monitor make).
    """
    if isinstance(exc, AriaApiError):
        return _FIX_IN_MESSAGE_HINT if exc.status_code in _REQUEST_STATUSES else _DOCTOR_HINT
    if isinstance(exc, (ssl.SSLError, json.JSONDecodeError, UnicodeError)):
        return _DOCTOR_HINT
    # Not KeyError: _safe_error passes it through, but a missing key while
    # parsing a response is a bug, not a request the caller can fix.
    if isinstance(exc, (ValueError, ConfigError)):
        return _FIX_IN_MESSAGE_HINT
    return _DOCTOR_HINT


def _gated(tool: str, run: Any) -> dict:
    """Run one confirm-gated write (HLD §7) and shape every outcome as a dict.

    A refusal (``GateRefusedError``) keeps its full teaching text and the blast
    radius it measured; any other failure goes through ``_safe_error``. Both come
    back as ``{"error": ...}``, which ``@vmware_tool`` audits as a failure.
    """
    from vmware_aria.ops.write_gate import GateRefusedError

    try:
        out = run()
    except GateRefusedError as exc:
        logger.info("Tool %s refused: %s", tool, exc)
        out = {"error": sanitize(str(exc), 1000), "blast_radius": exc.blast_radius}
    except Exception as exc:  # noqa: BLE001 — reduced to a safe string by _safe_error
        out = {"error": _safe_error(exc, tool), "hint": _hint_for(exc)}
    return out
