"""The CLI has no confirmation bypass; a non-terminal cannot answer.

The six confirm-gated commands used to accept ``--yes``/``-y`` and proceed
without asking. That option is gone: a write that needs a human answer now
always asks, and refuses (exit 2) when stdin is not a TTY instead of reading
EOF as permission. These tests pin the three externally visible edges:

* ``--yes`` and ``-y`` are unknown options (exit 2) and nothing is called.
* Without a terminal the command stops before connecting or writing.
* At a terminal the prompt still runs and accepting it performs the write.
* ``--dry-run``, which writes nothing, still works without a terminal.

The prompt itself is Click's, so the tests drive it through ``CliRunner``
input and patch the TTY check that a test harness cannot provide. The real
TTY check is also exercised directly here, because every command-flow test
above replaces it.
"""

from __future__ import annotations

import io
import sys
from unittest.mock import MagicMock, patch

import pytest
from typer.testing import CliRunner

from vmware_aria._cli_confirm import stdin_is_tty

AID = "a0000000-0000-4000-8000-00000000000a"
RID = "d0000000-0000-4000-8000-000000000001"
RPT = "r-1"

#: command id, CLI arguments, ops function to observe, its answer, prompt answers
COMMANDS = [
    pytest.param(
        "acknowledge", ["alert", "acknowledge", AID],
        "vmware_aria.ops.alerts.acknowledge_alert",
        {"alert_id": AID}, "y\n", id="alert-acknowledge",
    ),
    pytest.param(
        "cancel", ["alert", "cancel", AID],
        "vmware_aria.ops.alerts.cancel_alert",
        {"alert_id": AID}, "y\ny\n", id="alert-cancel",
    ),
    pytest.param(
        "note-add", ["alert", "note-add", AID, "taking this: rebooting esx-03"],
        "vmware_aria.ops.alert_notes.add_alert_note",
        {"alert_id": AID, "created": {"id": "n-1"}, "confirmation_note": None},
        "y\n", id="alert-note-add",
    ),
    pytest.param(
        "maintenance-start",
        ["maintenance", "start", RID, "--duration", "60"],
        "vmware_aria.ops.maintenance.start_resource_maintenance",
        {"resource_id": RID, "confirmed": True}, "y\n", id="maintenance-start",
    ),
    pytest.param(
        "maintenance-end", ["maintenance", "end", RID],
        "vmware_aria.ops.maintenance.end_resource_maintenance",
        {"resource_id": RID, "confirmed": True}, "y\n", id="maintenance-end",
    ),
    pytest.param(
        "report-delete", ["report", "delete", RPT],
        "vmware_aria.ops.reports.delete_report",
        {"report_id": RPT}, "y\ny\n", id="report-delete",
    ),
]


def _run(args: list[str], *, input_text: str | None, tty: bool, op_target: str, op_answer: dict):
    from vmware_aria import cli

    connect = MagicMock(return_value=(MagicMock(), MagicMock(default_target="home-aria")))
    with patch.object(cli, "_get_connection", connect), \
         patch.object(cli, "_audit", MagicMock()), \
         patch(op_target) as op, \
         patch("vmware_aria._cli_confirm.stdin_is_tty", return_value=tty):
        op.return_value = op_answer
        result = CliRunner().invoke(cli.app, args, input=input_text)
    return result, op, connect


@pytest.mark.parametrize("flag", ["--yes", "-y"])
@pytest.mark.parametrize("command,args,op_target,op_answer,answers", COMMANDS)
def test_the_confirmation_bypass_flags_are_unknown(
    command: str, args: list[str], op_target: str, op_answer: dict, answers: str, flag: str
) -> None:
    result, op, connect = _run(
        [*args, flag], input_text=None, tty=False, op_target=op_target, op_answer=op_answer
    )
    assert result.exit_code == 2, result.output
    assert "No such option" in result.output
    assert flag in result.output
    op.assert_not_called()
    connect.assert_not_called()


@pytest.mark.parametrize("command,args,op_target,op_answer,answers", COMMANDS)
def test_without_a_terminal_the_command_stops_before_writing(
    command: str, args: list[str], op_target: str, op_answer: dict, answers: str
) -> None:
    result, op, connect = _run(
        args, input_text=None, tty=False, op_target=op_target, op_answer=op_answer
    )
    assert result.exit_code == 2, result.output
    # Rich wraps the message to the terminal width; compare on one line.
    message = " ".join(result.output.split())
    assert "interactive terminal" in message
    assert "will not assume yes" in message
    op.assert_not_called()
    connect.assert_not_called()


@pytest.mark.parametrize("command,args,op_target,op_answer,answers", COMMANDS)
def test_at_a_terminal_the_prompt_runs_and_confirmation_writes(
    command: str, args: list[str], op_target: str, op_answer: dict, answers: str
) -> None:
    result, op, _ = _run(
        args, input_text=answers, tty=True, op_target=op_target, op_answer=op_answer
    )
    assert result.exit_code == 0, result.output
    op.assert_called_once()


@pytest.mark.parametrize(
    "args,op_target,op_answer",
    [
        (["maintenance", "start", RID, "--duration", "60", "--dry-run"],
         "vmware_aria.ops.maintenance.start_resource_maintenance", {"resource_id": RID}),
        (["maintenance", "end", RID, "--dry-run"],
         "vmware_aria.ops.maintenance.end_resource_maintenance", {"resource_id": RID}),
        (["alert", "note-add", AID, "note", "--dry-run"],
         "vmware_aria.ops.alert_notes.add_alert_note", {"alert_id": AID}),
    ],
)
def test_dry_run_still_works_without_a_terminal(args: list[str], op_target: str, op_answer: dict) -> None:
    result, op, connect = _run(
        args, input_text=None, tty=False, op_target=op_target, op_answer=op_answer
    )
    assert result.exit_code == 0, result.output
    assert "DRY-RUN" in result.output
    op.assert_not_called()
    connect.assert_not_called()


def test_stdin_none_is_not_a_terminal(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "stdin", None)
    assert stdin_is_tty() is False


def test_string_io_is_not_a_terminal(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "stdin", io.StringIO())
    assert stdin_is_tty() is False


@pytest.mark.parametrize(
    "exc",
    [ValueError("bad stdin"), AttributeError("no isatty"), OSError("closed")],
    ids=["value-error", "attribute-error", "os-error"],
)
def test_isatty_errors_fail_closed(monkeypatch: pytest.MonkeyPatch, exc: Exception) -> None:
    class RaisingStdin:
        def isatty(self) -> bool:
            raise exc

    monkeypatch.setattr(sys, "stdin", RaisingStdin())
    assert stdin_is_tty() is False


class _TtyStdin:
    def isatty(self) -> bool:
        return True


def test_a_terminal_stdin_is_true(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "stdin", _TtyStdin())
    assert stdin_is_tty() is True
