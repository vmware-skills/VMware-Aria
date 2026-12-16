from unittest.mock import MagicMock

import pytest

from vmware_aria.ops.alerts import list_alerts


def client_with_alerts(count=1):
    client = MagicMock()
    client.post.return_value = {
        "alerts": [
            {
                "alertId": str(i),
                "alertDefinitionName": "retained alert",
                "startTimeUTC": 1797200000000,
                "updateTimeUTC": 1797200000000,
            }
            for i in range(count)
        ],
        "pageInfo": {"totalCount": count},
    }
    return client


@pytest.mark.parametrize("active_only", [True, False])
@pytest.mark.parametrize("count", [0, 1])
def test_complete_returned_collection_never_asserts_complete_history(active_only, count):
    result = list_alerts(client_with_alerts(count), active_only=active_only)
    assert result["total"] == count and result["returned"] == count
    assert result["next_offset"] is None
    coverage = result["coverage"]
    assert coverage["collection_scope"] == "retained_alert_records"
    assert coverage["active_only"] is active_only
    assert coverage["historical_completeness"] == "unknown"
    assert coverage["cancellation_event_completeness"] == "unknown"
    assert coverage["retention_window"] is None and coverage["time_filter"] is None


def test_paging_still_refers_to_same_returned_collection():
    client = client_with_alerts(3)
    first = list_alerts(client, active_only=False, limit=1)
    second = list_alerts(client, active_only=False, limit=1, offset=first["next_offset"])
    assert first["items"][0]["id"] == "0" and second["items"][0]["id"] == "1"
    assert first["total"] == second["total"] == 3
    assert first["next_offset"] == 1 and second["next_offset"] == 2
    assert first["coverage"] == second["coverage"]
    assert "activeOnly" not in client.post.call_args.kwargs["json_data"]
