# Resource payload observation: Aria 2.5.0

On 2026-12-16, fixed published packages vmware-aria 2.5.0, vmware-policy 1.26.0,
MCP 1.30.0 and tiktoken 0.12.0 were used for 29 read-only MCP calls (one local
operation-index lookup and 28 resource reads) against the configured Aria target.
One VM, host and cluster were compared during 05:49:15–05:49:18 UTC.

| Sample | Compact detail bytes/tokens | Raw detail bytes/tokens | All properties bytes/rows | summary\| properties bytes/rows |
| --- | ---: | ---: | ---: | ---: |
| VirtualMachine | 691 / 259 | 4,381 / 1,292 | 4,926 / 58 | 2,203 / 25 |
| HostSystem | 729 / 266 | 4,346 / 1,309 | 7,358 / 81 | 799 / 8 |
| ClusterComputeResource | 559 / 214 | 3,665 / 1,167 | 2,920 / 31 | 767 / 8 |

Bytes are the UTF-8 MCP text content, including its JSON formatting; tokens use
cl100k_base. These counts exclude host conversation framing. Compact detail is
`get_resource`; raw detail is indexed `get_api_path` for the same resource.
Compact detail's id/name/kind matched the raw body's identifier/resourceKey for
all three samples. It projects a fixed field set; omitted raw fields remain
available from the indexed raw read.

`get_resource_properties(limit=500)` completed each unfiltered baseline. Applying
`name_filter="summary|"` returned exactly the matching baseline rows. Pages of
10 reconstructed all 25 VM / 8 host / 8 cluster summary properties. Parent
relationships paged one row at a time reconstructed 2 / 2 / 1 rows against their
complete baselines. There were nine passed comparisons. VM properties and VM/host
parent relationships finished with `truncated=true` and `next_offset=null`;
completion follows next_offset, not the truncated flag alone.

The [anonymous JSON measurements](examples/payload-observation-2.5.0.json) retain
tool names, redacted parameters, sizes, per-field byte distribution, page counts
and comparisons. Resource IDs, names, addresses and raw values are omitted.
For each sample, obtain an ID with list_resources(resource_kind=..., limit=1),
then compare the two detail tools, unfiltered/filtered properties and paged parent
relationships on that same ID. Use the published versions above and the configured
target. The measurement script is retained in the private task evidence.

Issue #30's reported oversized detail was not reproduced. The missing trigger is
the original current-version tool call, its target/filters/limit/offset, offending
response size/fields and facts the user needed. This small sample does not cover
all resources, appliance versions or response sizes. No runtime payload change
was made. Filtering projects fewer facts; pagination preserves the selected rows,
and fetching every page may increase total bytes. The issue remains open.

[中文](payload-observation-2.5.0-CN.md)
