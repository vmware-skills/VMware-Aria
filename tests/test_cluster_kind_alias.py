"""Cluster is an exact alias; custom adapter kinds still pass through."""
import pytest
from vmware_aria.ops.resources import list_resources


class PagedClient:
    def __init__(self):
        self.params = []

    def get(self, path, params):
        assert path == "/resources"
        self.params.append(dict(params))
        page = params["page"]
        return {
            "resourceList": [{
                "identifier": f"cluster-{page}",
                "resourceKey": {"name": f"cluster-{page}", "resourceKindKey": "ClusterComputeResource"},
            }],
            "pageInfo": {"totalCount": 2},
        }


@pytest.mark.parametrize("kind,wire_kind", [
    ("Cluster", "ClusterComputeResource"),
    ("ClusterComputeResource", "ClusterComputeResource"),
    ("CustomCluster", "CustomCluster"),
    ("cluster", "cluster"),
])
def test_kind_alias_preserves_pagination_and_result_fields(kind, wire_kind, monkeypatch):
    monkeypatch.setattr("vmware_aria.ops.resources._RESOURCES_PAGE_SIZE", 1)
    client = PagedClient()
    result = list_resources(client, resource_kind=kind)
    canonical = list_resources(PagedClient(), resource_kind="ClusterComputeResource")
    assert result == canonical
    assert [p["page"] for p in client.params] == [0, 1]
    assert all(p["resourceKind"] == wire_kind for p in client.params)
