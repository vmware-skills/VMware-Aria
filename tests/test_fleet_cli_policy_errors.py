import os
import sqlite3
import subprocess
import sys
import json
import pytest


@pytest.mark.parametrize(
    "command,tool",
    [
        (["list-components", "--limit", "1", "--offset", "0"], "list_fleet_lcm_components"),
        (["get-component", "12345678-1234-1234-1234-123456789abc"], "get_fleet_lcm_component"),
    ],
)
def test_fleet_policy_denial_is_friendly_and_audited(tmp_path, command, tool):
    config = tmp_path / "config.yaml"
    config.write_text(
        "fleet_targets:\n  policy:\n    host: fleet.example.invalid\n    operations_host: operations.example.invalid\n    username: fixture\n    environment: test-denied\n",
        encoding="utf-8",
    )
    governance = tmp_path / "governance"
    governance.mkdir()
    (governance / "rules.yaml").write_text(
        "deny:\n  - name: test-policy\n    operations: [list_fleet_lcm_components, get_fleet_lcm_component]\n    environments: [test-denied]\n    reason: Acceptance read denied before connection\n",
        encoding="utf-8",
    )
    marker = tmp_path / "connection"
    code = (
        "from pathlib import Path\nimport vmware_aria.fleet_lcm as fleet\ndef unexpected(*a,**k):\n Path("
        + repr(str(marker))
        + ").write_text('called'); raise AssertionError('unexpected connection')\nfleet.connection=unexpected\nfrom vmware_aria.cli import app\napp()"
    )
    env = {k: v for k, v in os.environ.items() if not k.startswith(("VMWARE_", "OPS_"))}
    env.update(VMWARE_ARIA_CONFIG=str(config), OPS_HOME=str(governance), PYTHONIOENCODING="utf-8")
    r = subprocess.run(
        [sys.executable, "-c", code, "fleet-lcm", *command, "--target", "policy"],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert r.returncode == 1
    assert "Denied by policy:" in r.stdout
    assert "test-policy" in r.stdout
    assert "Traceback" not in r.stdout + r.stderr
    assert not marker.exists()
    with sqlite3.connect(governance / "audit.db") as db:
        rows = db.execute("select tool,status,surface,result from audit_log").fetchall()
    assert len(rows) == 1
    assert rows[0][:3] == (tool, "denied", "cli")
    assert json.loads(rows[0][3])["rule"] == "test-policy"
