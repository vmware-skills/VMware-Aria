"""Explicit Fleet endpoints, one-call JWT lifetime, and component read projection."""

from __future__ import annotations

import ipaddress
import math
import re
from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from uuid import UUID

import httpx
import yaml
from vmware_policy import sanitize

from vmware_aria.config import ConfigError, TargetConfig, resolve_config_path


@dataclass(frozen=True)
class FleetTarget(TargetConfig):
    operations_host: str = ""
    operations_port: int = 443
    operations_verify_ssl: bool = True


def _origin(host: str, port: int) -> str:
    if not isinstance(host, str) or not host or any(c in host for c in "/@?#\\"):
        raise ConfigError("Fleet hosts must be bare hostnames or IP addresses; edit fleet_targets.")
    try:
        ip = ipaddress.ip_address(host)
        host = f"[{host}]" if ip.version == 6 else host
    except ValueError:
        if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?", host):
            raise ConfigError("Invalid Fleet hostname; edit fleet_targets.") from None
    if type(port) is not int or not 1 <= port <= 65535:
        raise ConfigError("Fleet ports must be integers from1 to65535.")
    return f"https://{host}:{port}"


@lru_cache(maxsize=1)
def fleet_targets() -> dict[str, FleetTarget]:
    """One process snapshot shared by role/environment resolution and transport.

    Restart after a Fleet configuration edit. Credentials still resolve per call.
    """
    path = resolve_config_path()
    if not path.exists():
        return {}
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        raise ConfigError("Invalid Fleet YAML; fix the configuration syntax.") from None
    if not isinstance(raw, dict):
        raise ConfigError("Fleet configuration must be an object.")
    rows = raw.get("fleet_targets", {})
    if not isinstance(rows, dict):
        raise ConfigError("fleet_targets must be a mapping of explicit aliases.")
    result = {}
    for name, row in rows.items():
        if name in raw.get("targets", {}):
            raise ConfigError("Fleet aliases must differ from Operations target aliases.")
        if not isinstance(row, dict) or any(k in row for k in ("password", "token", "jwtToken")):
            raise ConfigError("Fleet credentials belong in password environment variables.")
        try:
            target = FleetTarget(**row)
        except TypeError:
            raise ConfigError("Fleet target requires host, username and operations_host; check field names.") from None
        if not all(isinstance(v, str) for v in (target.username, target.auth_source, target.environment)):
            raise ConfigError("Fleet username, auth_source and environment must be strings.")
        _origin(target.host, target.port)
        _origin(target.operations_host, target.operations_port)
        if type(target.verify_ssl) is not bool or type(target.operations_verify_ssl) is not bool:
            raise ConfigError("Fleet TLS verification settings must be booleans.")
        result[name] = target
    return result


def _json_request(client: httpx.Client, method: str, path: str, **kwargs) -> dict:
    """No auth fallback/replay or raw response/transport exception in public errors."""
    try:
        response = client.request(method, path, **kwargs)
    except httpx.HTTPError:
        raise ValueError("Fleet request transport failed; check configured endpoints and TLS trust.") from None
    if not 200 <= response.status_code < 300:
        raise ValueError(
            f"Fleet {method} {path} returned HTTP {response.status_code}; "
            "check the configured account role, endpoint and service version."
        )
    try:
        data = response.json()
    except (ValueError, UnicodeError):
        raise ValueError("Fleet response was not valid JSON; check the service version.") from None
    if not isinstance(data, dict):
        raise ValueError("Fleet response must be an object; check the service schema.")
    return data


@contextmanager
def connection(target: str):
    cfg = fleet_targets().get(target)
    if cfg is None:
        raise ConfigError("Unknown Fleet target; add its explicit alias under fleet_targets and restart.")
    # Resolve rotated credentials together. Tokens never leave this context.
    username, password = cfg.get_username(target), cfg.get_password(target)
    with httpx.Client(
        base_url=_origin(cfg.operations_host, cfg.operations_port),
        verify=cfg.operations_verify_ssl,
        timeout=30,
        follow_redirects=False,
    ) as ops:
        acquired = _json_request(
            ops,
            "POST",
            "/suite-api/api/auth/token/acquire",
            json={"username": username, "password": password, "authSource": cfg.auth_source},
        )
        token = acquired.get("token")
        if not isinstance(token, str) or not token or any(ord(c) < 32 or ord(c) == 127 for c in token):
            raise ValueError("Operations acquire response omitted token; verify the issuer schema.")
        try:
            exchanged = _json_request(
                ops,
                "POST",
                "/suite-api/api/auth/token/exchange",
                headers={"Authorization": f"OpsToken {token}"},
                json={"serviceKeys": ["fleet-lcm"]},
            )
            jwt = exchanged.get("jwtToken")
            if not isinstance(jwt, str) or not jwt or "\r" in jwt or "\n" in jwt:
                raise ValueError("Operations exchange response omitted a valid JWT; verify Fleet registration.")
            with httpx.Client(
                base_url=_origin(cfg.host, cfg.port),
                verify=cfg.verify_ssl,
                timeout=30,
                follow_redirects=False,
                headers={"Authorization": f"Bearer {jwt}", "Accept": "application/json"},
            ) as client:
                yield client
        finally:
            # Cleanup is attempted once; a failure cannot replay the data request.
            try:
                _json_request(
                    ops, "POST", "/suite-api/api/auth/token/release", headers={"Authorization": f"OpsToken {token}"}
                )
            except ValueError:
                pass


def _text(value):
    return sanitize(value, 300) if isinstance(value, str) else None


def _component_identity(value) -> UUID:
    """Compare UUID values while keeping the vendor's spelling in the report."""
    try:
        return UUID(value)
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Fleet component identity is not a UUID; coverage unknown.") from None


def _component(row: dict) -> dict:
    if not isinstance(row, dict):
        raise ValueError("Fleet component must be an object; check the service schema.")
    _component_identity(row.get("id"))
    result = {
        key: _text(row.get(key))
        for key in (
            "id",
            "componentType",
            "componentTypeDescription",
            "deploymentType",
            "version",
            "fqdn",
            "scope",
            "sddcLcmId",
            "importStatus",
        )
    }
    nodes = row.get("nodes", [])
    if not isinstance(nodes, list):
        raise ValueError("Fleet component nodes must be an array.")
    if any(not isinstance(n, dict) for n in nodes):
        raise ValueError("Fleet node entries must be objects.")
    result["nodes"] = [
        {k: _text(n.get(k)) for k in ("id", "nodeType", "version", "status", "fqdn")}
        for n in nodes
        if isinstance(n, dict)
    ]
    result["version_source"] = "Fleet LCM Component.version / Node.version"
    return result


def list_components(target: str, limit: int = 50, offset: int = 0) -> dict:
    if type(limit) is not int or not 1 <= limit <= 100 or type(offset) is not int or offset < 0:
        raise ValueError("Use limit1..100 and a non-negative integer offset.")
    rows, total, pages = [], None, []
    start = offset // 100 + 1
    with connection(target) as client:
        for page in range(start, (offset + limit - 1) // 100 + 2):
            data = _json_request(
                client,
                "GET",
                "/fleet-lcm/v1/components",
                params={"pageNumber": page, "pageSize": 100, "includeAllComponents": True},
            )
            meta, items = data.get("pageMetadata"), data.get("components")
            if not isinstance(meta, dict) or not isinstance(items, list):
                raise ValueError("Fleet pagination metadata or component array is missing; coverage unknown.")
            count = meta.get("totalElements")
            if (
                type(count) is not int
                or count < 0
                or type(meta.get("pageNumber")) is not int
                or meta["pageNumber"] != page
                or type(meta.get("pageSize")) is not int
                or meta["pageSize"] != 100
                or type(meta.get("totalPages")) is not int
            ):
                raise ValueError("Fleet pagination metadata is inconsistent; coverage unknown.")
            if meta.get("totalPages") not in ({0, 1} if count == 0 else {math.ceil(count / 100)}):
                raise ValueError("Fleet page count is inconsistent; coverage unknown.")
            if total is not None and total != count:
                raise ValueError("Fleet inventory changed between pages; repeat the read for a new view.")
            total = count
            expected = max(0, min(100, count - (page - 1) * 100))
            if len(items) != expected:
                raise ValueError("Fleet returned a partial page; coverage unknown.")
            pages.append(page)
            for index, item in enumerate(items, (page - 1) * 100):
                if offset <= index < offset + limit:
                    rows.append(_component(item))
            if page * 100 >= count:
                break
    ids = [_component_identity(r["id"]) for r in rows]
    if any(not i for i in ids) or len(ids) != len(set(ids)):
        raise ValueError("Fleet component identities are missing or repeated; coverage unknown.")
    next_offset = offset + len(rows) if offset + len(rows) < total else None
    return {
        "items": rows,
        "returned": len(rows),
        "limit": limit,
        "offset": offset,
        "total": total,
        "truncated": next_offset is not None,
        "next_offset": next_offset,
        "target": target,
        "source": "GET /fleet-lcm/v1/components",
        "server_pages": pages,
        "consistency": "live_pages_no_snapshot",
        "hint": "Continue with next_offset; installed patch/BOM and host eligibility require separate evidence.",
    }


def get_component(target: str, component_id: str) -> dict:
    try:
        component_id = str(UUID(component_id))
    except (ValueError, TypeError, AttributeError):
        raise ValueError("component_id must be a UUID from list_fleet_lcm_components.") from None
    with connection(target) as client:
        row = _component(_json_request(client, "GET", f"/fleet-lcm/v1/components/{component_id}"))
    if _component_identity(row["id"]) != UUID(component_id):
        raise ValueError("Fleet returned a different component identity; check the service response.")
    return {"component": row, "target": target, "source": "GET /fleet-lcm/v1/components/{componentId}"}
