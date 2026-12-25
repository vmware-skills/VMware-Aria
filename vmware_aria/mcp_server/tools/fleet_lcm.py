"""Read-only Fleet LCM service boundary; credentials stay inside the transport."""

from vmware_policy import vmware_tool
from vmware_aria.mcp_server._shared import mcp, _safe_error
from vmware_aria import fleet_lcm


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def list_fleet_lcm_components(target: str, limit: int = 50, offset: int = 0) -> dict:
    """[READ] List component versions from an explicit Fleet LCM target alias.

    Use for management-component inventory, separate from suite-api monitoring.
    Returns items/total/next_offset, explicit version sources and native pages.
    Continue at next_offset; limits1..100. Missing or inconsistent native paging
    fails with coverage unknown. Live pages have no snapshot consistency.
    Requires fleet_targets configuration and an account with platform read access;
    exact minimum RBAC and9.1.2 runtime remain unverified. No patch/host eligibility verdict.
    """
    try:
        return fleet_lcm.list_components(target, limit, offset)
    except Exception as exc:
        return {
            "error": _safe_error(exc, "list_fleet_lcm_components"),
            "hint": "Check Fleet target, schema and role; authentication denials are not retried.",
        }


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def get_fleet_lcm_component(target: str, component_id: str) -> dict:
    """[READ] Read one Fleet component's reported version and nodes.

    Supply an explicit fleet_targets alias and UUID from list_fleet_lcm_components.
    Returns a sanitized component projection and source; certificate/configuration
    payloads are omitted. Requires Fleet component read access; minimum role and
    runtime compatibility await platform validation. A version is not patch attestation.
    """
    try:
        return fleet_lcm.get_component(target, component_id)
    except Exception as exc:
        return {
            "error": _safe_error(exc, "get_fleet_lcm_component"),
            "hint": "Check Fleet alias, component UUID and assigned role.",
        }
