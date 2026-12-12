"""Aria's irreversible CLI commands ask twice, and no flag skips that.

`delete_report`'s own tool description says "Irreversible" and the command asked
once, while the rest of the family asks twice for anything annotated
``destructiveHint=True``. That gap is what these tests close.

There is no ``--yes``: the family decision is that a destructive CLI write is
confirmed at a terminal, and a caller without one gets a refusal instead of an
assumed yes (exit 2). The prompts still defend the mistyped command; the TTY
requirement is what keeps a pipe from answering for a person.
"""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from typer.testing import CliRunner

from vmware_aria import cli


def _invoke(args: list[str], answers: str):
    with patch.object(cli, "_get_connection", return_value=(MagicMock(), MagicMock())), \
         patch.object(cli, "_audit", MagicMock()), \
         patch("vmware_aria._cli_confirm.stdin_is_tty", return_value=True), \
         patch("vmware_aria.ops.reports.delete_report") as del_report, \
         patch("vmware_aria.ops.alerts.cancel_alert") as cancel:
        del_report.return_value = {"report_id": "r-1"}
        cancel.return_value = {"alert_id": "a-1"}
        result = CliRunner().invoke(cli.app, args, input=answers)
    return result, del_report, cancel


def test_report_delete_needs_both_answers() -> None:
    result, del_report, _ = _invoke(["report", "delete", "r-1"], "y\ny\n")
    assert result.exit_code == 0, result.output
    del_report.assert_called_once()


def test_report_delete_stops_at_the_second_prompt() -> None:
    """The guard is the abort. A prompt that prints and proceeds is decoration."""
    result, del_report, _ = _invoke(["report", "delete", "r-1"], "y\nn\n")
    assert result.exit_code != 0
    del_report.assert_not_called()


def test_alert_cancel_needs_both_answers() -> None:
    result, _, cancel = _invoke(["alert", "cancel", "a-1"], "y\ny\n")
    assert result.exit_code == 0, result.output
    cancel.assert_called_once()


def test_alert_cancel_stops_at_the_second_prompt() -> None:
    result, _, cancel = _invoke(["alert", "cancel", "a-1"], "y\nn\n")
    assert result.exit_code != 0
    cancel.assert_not_called()


def test_the_bypass_flag_is_unknown_and_writes_nothing() -> None:
    """``--yes`` is no longer an option; Click refuses it before the body runs."""
    result, del_report, _ = _invoke(["report", "delete", "r-1", "--yes"], "")
    assert result.exit_code == 2, result.output
    assert "No such option" in result.output
    del_report.assert_not_called()

    result, _, cancel = _invoke(["alert", "cancel", "a-1", "--yes"], "")
    assert result.exit_code == 2, result.output
    assert "No such option" in result.output
    cancel.assert_not_called()
