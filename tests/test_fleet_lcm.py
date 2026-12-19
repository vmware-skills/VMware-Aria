"""Fixed contract transport, secrecy, completeness and role snapshot checks."""

import json
from contextlib import contextmanager
from uuid import UUID

import httpx
import pytest

from vmware_aria import fleet_lcm as f

ID = str(UUID(int=1))


@pytest.fixture
def wire(monkeypatch):
    calls = []
    replies = {}
    original = httpx.Client

    def handle(request):
        calls.append(request)
        path = request.url.path
        if path in replies and isinstance(replies[path], int):
            return httpx.Response(replies[path], json={"secret": "SERVER-PRIVATE"})
        if path.endswith("/acquire"):
            return httpx.Response(200, json={"token": "OPS-PRIVATE"})
        if path.endswith("/exchange"):
            return httpx.Response(200, json={"jwtToken": "JWT-PRIVATE"})
        if path.endswith("/release"):
            return httpx.Response(200, json={})
        value = replies.get(path, {"id": ID, "version": "9.1.2", "certificate": "PRIVATE"})
        return httpx.Response(
            value if isinstance(value, int) else 200,
            json={"token": "SERVER-PRIVATE"} if isinstance(value, int) else value,
        )

    monkeypatch.setattr(f.httpx, "Client", lambda **kw: original(**kw, transport=httpx.MockTransport(handle)))
    monkeypatch.setattr(
        f,
        "fleet_targets",
        lambda: {"lab-fleet": f.FleetTarget(host="fleet.test", username="user", operations_host="ops.test")},
    )
    monkeypatch.setenv("VMWARE_ARIA_LAB_FLEET_PASSWORD", "PASSWORD-PRIVATE")
    return calls, replies


def test_explicit_origins_exchange_and_projection(wire):
    calls, _ = wire
    out = f.get_component("lab-fleet", ID)
    assert [(x.url.host, x.url.path) for x in calls] == [
        ("ops.test", "/suite-api/api/auth/token/acquire"),
        ("ops.test", "/suite-api/api/auth/token/exchange"),
        ("fleet.test", "/fleet-lcm/v1/components/" + ID),
        ("ops.test", "/suite-api/api/auth/token/release"),
    ]
    assert json.loads(calls[1].content) == {"serviceKeys": ["fleet-lcm"]}
    assert calls[1].headers["authorization"] == "OpsToken OPS-PRIVATE"
    assert calls[2].headers["authorization"] == "Bearer JWT-PRIVATE"
    assert out["component"]["version"] == "9.1.2"
    assert "PRIVATE" not in json.dumps(out)


@pytest.mark.parametrize("status", [301, 401, 403, 500])
def test_denial_and_redirect_never_replayed_or_leaked(wire, status):
    calls, replies = wire
    replies["/fleet-lcm/v1/components/" + ID] = status
    with pytest.raises(ValueError) as e:
        f.get_component("lab-fleet", ID)
    assert str(status) in str(e.value) and "PRIVATE" not in str(e.value)
    assert len([c for c in calls if c.url.host == "fleet.test"]) == 1


def test_invalid_uuid_and_alias_do_not_authenticate(wire):
    calls, _ = wire
    with pytest.raises(ValueError):
        f.get_component("lab-fleet", "../credentials")
    with pytest.raises(OSError):
        f.get_component("missing", ID)
    assert calls == []


def test_expired_jwt_is_not_cached_between_calls(wire):
    calls, _ = wire
    f.get_component("lab-fleet", ID)
    f.get_component("lab-fleet", ID)
    assert sum(c.url.path.endswith("/exchange") for c in calls) == 2


@pytest.fixture
def pages(monkeypatch):
    calls = []

    @contextmanager
    def conn(target):
        yield object()

    monkeypatch.setattr(f, "connection", conn)

    def request(client, method, path, params):
        page = params["pageNumber"]
        calls.append(params)
        return {
            "components": [
                {"id": str(UUID(int=i + 1)), "version": "9.1.2"} for i in range((page - 1) * 100, min(page * 100, 125))
            ],
            "pageMetadata": {"pageNumber": page, "pageSize": 100, "totalElements": 125, "totalPages": 2},
        }

    monkeypatch.setattr(f, "_json_request", request)
    return calls, request


def test_offset_crosses_native_pages_completely(pages):
    calls, _ = pages
    out = f.list_components("lab-fleet", limit=50, offset=90)
    assert out["returned"] == 35 and out["next_offset"] is None and out["total"] == 125
    assert out["server_pages"] == [1, 2]
    assert all(c["includeAllComponents"] is True for c in calls)
    assert out["items"][0]["id"] == str(UUID(int=91))


@pytest.mark.parametrize("change", ["missing", "short", "changing", "duplicate"])
def test_incomplete_or_inconsistent_pages_fail(pages, monkeypatch, change):
    _, request = pages

    def bad(*a, **kw):
        d = request(*a, **kw)
        if change == "missing":
            d.pop("pageMetadata")
        if change == "short":
            d["components"].pop()
        if change == "changing" and kw["params"]["pageNumber"] == 2:
            d["pageMetadata"]["totalElements"] = 126
        if change == "duplicate":
            for item in d["components"]:
                item["id"] = ID
        return d

    monkeypatch.setattr(f, "_json_request", bad)
    with pytest.raises(ValueError):
        f.list_components("lab-fleet", 50, 90)


@pytest.mark.parametrize(
    "host", ["https://fleet.test", "user@fleet.test", "fleet.test/path", "fleet.test?query", "fleet.test\n"]
)
def test_origin_refuses_url_injection(host):
    with pytest.raises(OSError):
        f._origin(host, 443)


def test_config_and_policy_share_snapshot(tmp_path, monkeypatch):
    path = tmp_path / "config.yaml"
    path.write_text(
        "fleet_targets:\n  frozen-fleet:\n    host: fleet.test\n    operations_host: ops.test\n    username: user\n    environment: lab\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("VMWARE_ARIA_CONFIG", str(path))
    f.fleet_targets.cache_clear()
    try:
        from vmware_aria.policy_roles import _target_name
        from vmware_aria.policy_environment import _environment_for

        assert _target_name("frozen-fleet") == "frozen-fleet"
        assert _environment_for("frozen-fleet") == "lab"
        path.write_text("fleet_targets: {}", encoding="utf-8")
        assert f.fleet_targets()["frozen-fleet"].host == "fleet.test"
        assert _target_name("frozen-fleet") == "frozen-fleet"
    finally:
        f.fleet_targets.cache_clear()


@pytest.mark.parametrize("path", ["/suite-api/api/auth/token/acquire", "/suite-api/api/auth/token/exchange"])
def test_auth_denial_stops_without_fleet_call(wire, path):
    calls, replies = wire
    replies[path] = 403
    with pytest.raises(ValueError, match="403"):
        f.get_component("lab-fleet", ID)
    assert sum(c.url.path == path for c in calls) == 1
    assert all(c.url.host != "fleet.test" for c in calls)


def test_policy_denies_both_surfaces_before_transport(wire, tmp_path, monkeypatch):
    import importlib
    from vmware_policy.policy import PolicyEngine
    from typer.testing import CliRunner
    from vmware_aria.cli import app
    from vmware_aria.mcp_server.tools.fleet_lcm import get_fleet_lcm_component

    path = tmp_path / "rules.yaml"
    path.write_text(
        "deny:\n  - name: block-fleet\n    operations: ['get_fleet_lcm_component']\n    reason: blocked-in-test\n",
        encoding="utf-8",
    )
    engine = PolicyEngine(path)
    guard = importlib.import_module("vmware_policy.guard")
    monkeypatch.setattr(guard, "get_policy_engine", lambda: engine)
    from vmware_policy import PolicyDenied

    with pytest.raises(PolicyDenied, match="blocked-in-test"):
        get_fleet_lcm_component(target="lab-fleet", component_id=ID)
    cli = CliRunner().invoke(app, ["fleet-lcm", "get-component", ID, "--target", "lab-fleet"])
    assert cli.exit_code != 0
    assert wire[0] == []


@pytest.mark.parametrize(
    "text",
    [
        "fleet_targets: [bad]",
        "fleet_targets:\n  lab:\n    host: fleet.test\n    operations_host: ops.test\n    username: user\n    password: TEST-PRIVATE\n",
        "targets: {lab: {}}\nfleet_targets: {lab: {}}",
        'fleet_targets: {lab: {host: fleet.test, operations_host: ops.test, username: user, verify_ssl: "false"}}',
        "fleet_targets: [TEST-PRIVATE",
    ],
)
def test_bad_or_secret_config_fails_safely(tmp_path, monkeypatch, text):
    path = tmp_path / "bad.yaml"
    path.write_text(text, encoding="utf-8")
    monkeypatch.setenv("VMWARE_ARIA_CONFIG", str(path))
    f.fleet_targets.cache_clear()
    try:
        with pytest.raises(OSError) as error:
            f.fleet_targets()
        assert "TEST-PRIVATE" not in str(error.value)
    finally:
        f.fleet_targets.cache_clear()


@pytest.fixture
def operations_with_bad_fleet(tmp_path, monkeypatch):
    from vmware_aria.config import load_config
    from vmware_aria import policy_environment as pe, policy_roles as pr

    path = tmp_path / "cross-config.yaml"
    path.write_text(
        "targets:\n  prod:\n    host: ops.example.com\n    username: user\n    environment: production\ndefault_target: prod\nfleet_targets: [invalid]\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("VMWARE_ARIA_CONFIG", str(path))
    cfg = load_config(path)
    monkeypatch.setattr(pe, "_cached_config", lambda: cfg)
    monkeypatch.setattr(pr, "_connection_config", lambda: cfg)
    f.fleet_targets.cache_clear()
    try:
        yield pe, pr
    finally:
        f.fleet_targets.cache_clear()


def test_operations_environment_survives_invalid_fleet(operations_with_bad_fleet):
    pe, _ = operations_with_bad_fleet
    assert pe._environment_for("prod") == "production"
    assert pe._environment_for(None) == "production"


def test_operations_role_resolution_survives_invalid_fleet(operations_with_bad_fleet):
    _, pr = operations_with_bad_fleet
    assert pr._target_name("prod") == "prod"
    assert pr._target_name(None) == "prod"
    with pytest.raises(KeyError):
        pr._target_name("missing-fleet")
    with pytest.raises(OSError):
        f.fleet_targets()


def test_production_policy_still_denies_with_invalid_fleet(operations_with_bad_fleet, tmp_path, monkeypatch):
    import importlib
    from vmware_policy.policy import PolicyEngine, PolicyDenied

    guard_module = importlib.import_module("vmware_policy.guard")
    path = tmp_path / "rules.yaml"
    path.write_text(
        "deny:\n  - name: production-deny\n    operations: [list_resources]\n    environments: [production]\n    reason: production-blocked\n",
        encoding="utf-8",
    )
    engine = PolicyEngine(path)
    monkeypatch.setattr(guard_module, "get_policy_engine", lambda: engine)
    with pytest.raises(PolicyDenied, match="production-blocked"):
        guard_module.guard("aria", "list_resources", target="prod")


IDENTITY = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"


def test_uuid_identity_comparison_preserves_reported_case(wire):
    _, replies = wire
    replies["/fleet-lcm/v1/components/" + IDENTITY] = {"id": IDENTITY.upper(), "version": "9.1.2"}
    out = f.get_component("lab-fleet", IDENTITY)
    assert out["component"]["id"] == IDENTITY.upper()


def test_uuid_duplicate_case_is_one_identity(pages, monkeypatch):
    def duplicate(*args, **kwargs):
        return {
            "components": [{"id": IDENTITY}, {"id": IDENTITY.upper()}],
            "pageMetadata": {"pageNumber": 1, "pageSize": 100, "totalElements": 2, "totalPages": 1},
        }

    monkeypatch.setattr(f, "_json_request", duplicate)
    with pytest.raises(ValueError):
        f.list_components("lab-fleet", limit=2)


def test_non_uuid_component_identity_is_not_complete_inventory(pages, monkeypatch):
    def invalid(*args, **kwargs):
        return {
            "components": [{"id": "private-invalid-id"}],
            "pageMetadata": {"pageNumber": 1, "pageSize": 100, "totalElements": 1, "totalPages": 1},
        }

    monkeypatch.setattr(f, "_json_request", invalid)
    with pytest.raises(ValueError) as error:
        f.list_components("lab-fleet", limit=1)
    assert "private-invalid-id" not in str(error.value)


def test_uuid_identity_comparison_still_rejects_different_component(wire):
    _, replies = wire
    replies["/fleet-lcm/v1/components/" + IDENTITY] = {"id": ID, "version": "9.1.2"}
    with pytest.raises(ValueError):
        f.get_component("lab-fleet", IDENTITY)
