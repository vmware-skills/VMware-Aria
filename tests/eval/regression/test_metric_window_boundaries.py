from unittest.mock import MagicMock

import pytest

from vmware_aria.ops.resources import get_resource_metrics

RID = 'ba13f0b7-19b5-4f30-b321-bc3a791d3497'
START, END = 1797391194000, 1797394794000


@pytest.mark.parametrize('summary', [False, True])
def test_only_inclusive_window_points_contribute(summary):
    client = MagicMock()
    client.post.return_value = {'values': [{'stat-list': {'stat': [{
        'statKey': {'key': 'disk|usage_average'},
        'timestamps': [START-1, START, END, END+5999],
        'data': [639.07, 39.2, 50.933334, 56.27],
    }]}}]}
    result = get_resource_metrics(client, RID, ['disk|usage_average'], START, END, summary=summary)
    if summary:
        stats = result['summary']['disk|usage_average']
        assert stats['n'] == 2 and stats['max'] == 50.933334
        assert stats['min'] == 39.2
    else:
        assert [p['timestamp_ms'] for p in result['metrics']['disk|usage_average']] == [START, END]
    assert result['excluded_outside_window'] == {'disk|usage_average': 2}


def test_outside_only_series_is_missing_in_window():
    client = MagicMock()
    client.post.return_value = {'values': [{'stat-list': {'stat': [{
        'statKey': {'key': 'cpu|usage_average'}, 'timestamps': [END+1], 'data': [99],
    }]}}]}
    client.get.return_value = {'stat-key': [{'key': 'cpu|usage_average'}]}
    result = get_resource_metrics(client, RID, ['cpu|usage_average'], START, END)
    assert result['metrics'] == {}
    assert result['missing'][0]['reason'] == 'no_data_in_window'


def test_mcp_absolute_window_reaches_query(monkeypatch):
    from vmware_aria.mcp_server import server
    from vmware_aria.mcp_server.tools.resources import get_resource_metrics as tool

    client = MagicMock()
    client.post.return_value = {'values': []}
    client.get.return_value = {'stat-key': []}
    monkeypatch.setattr(server, '_get_connection', lambda target=None: client)
    result = tool(RID, ['cpu|usage_average'], begin_time_ms=START, end_time_ms=END)
    assert result['window_begin_ms'] == START and result['window_end_ms'] == END
    body = client.post.call_args.kwargs['json_data']
    assert body['begin'] == START and body['end'] == END
