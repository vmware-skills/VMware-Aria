"""RESOURCE tools (5, read-only).

list_resources, get_resource, get_resource_metrics, get_resource_health,
get_top_consumers.

Each tool registers on the shared ``mcp`` instance and resolves the
connection/error helpers through ``vmware_aria.mcp_server.server`` at call time, so the
single patch surface ``server._get_connection`` / ``server._safe_error``
(re-exported from ``_shared``) governs every tool exactly as the former
monolithic ``server.py`` did.
"""

from typing import Optional

from vmware_policy import vmware_tool

from vmware_aria.mcp_server._shared import mcp


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def list_resources(
    resource_kind: str = "VirtualMachine",
    limit: int = 100,
    name_filter: Optional[str] = None,
    collection_status: Optional[str] = None,
    target: Optional[str] = None,
) -> dict:
    """[READ] List resources in Aria Operations filtered by kind. Start here: this turns a name or kind into the UUID other resource tools need. Then call get_resource for detail on one row.

    Each row carries aria_state (Aria's lifecycle state — STARTED even for a
    powered-off VM, so not a power state) and collection_status (whether data
    is arriving: DATA_RECEIVING, NO_DATA_RECEIVING, ...; null when Aria did not
    report one). `status` is kept for existing callers and equals aria_state.

    Returns a paginated envelope: items, returned, limit, total (null
    when the API reports no size, or when name_filter / collection_status
    filtered the rows), truncated, hint, and note when a collection_status
    filter matched nothing (it names the statuses seen). Check truncated
    before calling this the complete set.

    Args:
        resource_kind: e.g. VirtualMachine, HostSystem,
            ClusterComputeResource, Datastore, Datacenter — or "all" for every
            kind (an adapter instance's objects span several kinds).
        limit: Maximum number of results. Default 100. Paginated
            automatically, so a larger limit spans more than one page.
        name_filter: Substring filter on resource name (case-insensitive).
        collection_status: Keep only rows with this collection_status,
            case-insensitive. NO_DATA_RECEIVING lists the objects an "Objects
            are not receiving data from adapter instance" alert is about.
        target: Aria target name from config; default when omitted.
    """
    from vmware_aria.mcp_server import server

    try:
        from vmware_aria.ops.resources import list_resources as _list

        kind = None if resource_kind.strip().lower() == "all" else resource_kind
        return _list(
            server._get_connection(target),
            resource_kind=kind,
            limit=limit,
            name_filter=name_filter,
            collection_status=collection_status,
        )
    except Exception as e:
        return {"error": server._safe_error(e, "list_resources"), "hint": server._hint_for(e)}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def get_resource(resource_id: str, target: Optional[str] = None) -> dict:
    """[READ] Returns one resource object: id, name, kind, adapter kind, identifiers, status states, and the health/risk/efficiency badges (each a color plus 0-100 score, null when Aria has not scored that badge). Use this after list_resources to inspect a single UUID in depth — it does not accept a name, so use list_resources to discover UUIDs by kind or name. For just the badge scores use get_resource_health; for time-series metrics use get_resource_metrics.

    Args:
        resource_id: The resource UUID (from list_resources).
        target: Aria target name from config; default when omitted.
    """
    from vmware_aria.mcp_server import server

    try:
        from vmware_aria.ops.resources import get_resource as _get

        return _get(server._get_connection(target), resource_id)
    except Exception as e:
        return {"error": server._safe_error(e, "get_resource"), "hint": server._hint_for(e)}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def get_resource_metrics(
    resource_id: str,
    metric_keys: list[str],
    hours: int = 1,
    rollup_type: str = "AVG",
    interval_type: str = "MINUTES",
    interval_quantity: int = 5,
    summary: bool = False,
    target: Optional[str] = None,
    begin_time_ms: Optional[int] = None,
    end_time_ms: Optional[int] = None,
) -> dict:
    """[READ] Fetch time-series metric statistics for a resource.

    Returns mode ("raw" or "summary"), then metrics (raw: metric key -> list
    of {timestamp_ms, value} points, only keys with points) or summary
    (summary=True: per key n, min, max, avg, p95, latest, first/latest timestamps,
    change_count and change_points — {timestamp_ms, from, to} where the value
    changed, at most 50, most recent kept), and missing (one entry per requested
    key with no points: not_collected_for_resource with similar_keys to try,
    no_data_in_window, resource_reports_no_stat_keys, or undetermined).
    Raw and summary include only points within returned inclusive window bounds;
    excluded_outside_window counts discarded neighbouring points per key. For a
    historical investigation pass absolute begin_time_ms/end_time_ms.
    Never report a missing key as zero. Prefer summary=True for windows over a
    few hours. Over days or weeks, set interval_type="DAYS" (or "HOURS"): the
    default is one point per 5 minutes, about 8,600 per key for a month. Each
    point is rollup_type over its span, so with AVG the summary max is the
    highest daily average, not the peak: use rollup_type="MAX" for peaks.
    p95 is likewise over the returned points (with DAYS it is the p95 of daily
    values) and null, with p95_unavailable, below 20 points.
    interval in the result gives the resolution requested and, in applied, the
    one Aria reports it used. For a single current score use
    get_resource_health instead.

    Args:
        resource_id: The resource UUID.
        metric_keys: Metric keys to fetch, e.g. ["cpu|usage_average",
            "mem|usage_average", "disk|usage_average", "net|usage_average"].
        hours: Number of hours of history to retrieve. Default 1.
        rollup_type: Aggregation type: AVG, MAX, MIN, SUM, COUNT, LATEST. Default AVG.
        interval_type: Span each point covers: MINUTES, HOURS, DAYS, WEEKS or
            MONTHS. Default MINUTES. Each point is rollup_type over the span,
            so DAYS with AVG gives daily averages.
        interval_quantity: Number of interval_type units per point, at least 1.
            Default 5 (with MINUTES: Aria's 5-minute collection).
        summary: Return per-metric summaries instead of every point. Default False.
        target: Aria target name from config; default when omitted.
        begin_time_ms: Inclusive epoch-ms start; overrides hours for a frozen window.
        end_time_ms: Inclusive epoch-ms end; defaults to now. Preserve returned bounds.
    """
    from vmware_aria.mcp_server import server

    try:
        import time as _time

        from vmware_aria.ops.resources import get_resource_metrics as _get_metrics
        from vmware_aria.ops.resources import normalize_interval

        try:
            interval_type, interval_quantity, rollup_type = normalize_interval(
                interval_type, interval_quantity, rollup_type
            )
        except ValueError as e:
            return {"error": server._safe_error(e, "get_resource_metrics")}
        client = server._get_connection(target)
        end_ms = end_time_ms if end_time_ms is not None else int(_time.time() * 1000)
        begin_ms = begin_time_ms if begin_time_ms is not None else end_ms - (hours * 3_600_000)
        if begin_ms > end_ms:
            return {"error": "begin_time_ms must be <= end_time_ms"}
        return _get_metrics(
            client, resource_id, metric_keys, begin_time_ms=begin_ms, end_time_ms=end_ms,
            rollup_type=rollup_type, interval_type=interval_type,
            interval_quantity=interval_quantity, summary=summary,
        )
    except Exception as e:
        return {"error": server._safe_error(e, "get_resource_metrics"), "hint": server._hint_for(e)}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def get_resource_health(resource_id: str, target: Optional[str] = None) -> dict:
    """[READ] Get the health, risk, and efficiency badge scores for a resource.

    Returns the three scores and their colors, from the resource's badges[]
    array. Scores are 0–100 (higher = healthier for HEALTH). Use this when the
    scores are all you need; use get_resource for the whole object, or
    list_alerts(resource_id=...) for what drove a low score. A score is null
    (or -1) when Aria has not computed that badge — that does not mean healthy.

    Badges score the alerts attached to the object, not a service's own state:
    a down service can show HEALTH GREEN 100. For a service object (kind
    containing SERVICE, e.g. VCENTER_APPLIANCE_HEALTH_SERVICES) the result also
    carries service: status (SERVICE|STATUS, e.g. green/orange), availability
    (latest SERVICE|AVAILABILITY), available (true for 1, false for 0, null
    when unknown) and read_errors. Read available, not the badge. service is
    null for other kinds. name and kind are included.

    Args:
        resource_id: The resource UUID.
        target: Aria target name from config; default when omitted.
    """
    from vmware_aria.mcp_server import server

    try:
        from vmware_aria.ops.resources import get_resource_health as _get_health

        return _get_health(server._get_connection(target), resource_id)
    except Exception as e:
        return {"error": server._safe_error(e, "get_resource_health"), "hint": server._hint_for(e)}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
@vmware_tool(risk_level="low")
def get_top_consumers(
    metric_key: str = "cpu|usage_average",
    resource_kind: str = "VirtualMachine",
    top_n: int = 10,
    target: Optional[str] = None,
) -> dict:
    """[READ] Query resources with highest consumption of a given metric. Then call get_resource_metrics on a returned id for its history.

    Returns a paginated envelope: items, returned, limit, total (null
    when the API reports no size), truncated, hint. Check truncated
    before calling this the complete set. Resources with no data for the key
    are left out, not ranked at zero; excluded_no_data counts the ones the
    ranking API listed with no points, and hint says how many were left out
    when that shortened the list. Each item's value is the average over the
    last hour (the number Aria ranks by) and latest_value the most recent
    point; items are descending by value.

    Args:
        metric_key: Metric to rank by, e.g. cpu|usage_average,
            mem|usage_average, disk|usage_average.
        resource_kind: Resource kind to scope the query. Default VirtualMachine.
        top_n: Number of top consumers to return (max 50). Default 10.
        target: Aria target name from config; default when omitted.
    """
    from vmware_aria.mcp_server import server

    try:
        from vmware_aria.ops.resources import get_top_consumers as _get_top

        return _get_top(server._get_connection(target), metric_key=metric_key, resource_kind=resource_kind, top_n=top_n)
    except Exception as e:
        return {"error": server._safe_error(e, "get_top_consumers"), "hint": server._hint_for(e)}
