# Aria 2.5.0 资源响应测量

2026-12-16 使用固定发布包 vmware-aria 2.5.0、vmware-policy 1.26.0、MCP 1.30.0、
tiktoken 0.12.0，在配置内 Aria 完成 29 次只读 MCP 调用：1 次本地索引查询、28 次
资源读取。各取一个 VM、主机、集群；同对象比较窗口为 UTC 05:49:15–05:49:18。

| 样本 | 精简详情字节/token | 原始详情字节/token | 全属性字节/行 | summary\| 属性字节/行 |
| --- | ---: | ---: | ---: | ---: |
| VirtualMachine | 691 / 259 | 4,381 / 1,292 | 4,926 / 58 | 2,203 / 25 |
| HostSystem | 729 / 266 | 4,346 / 1,309 | 7,358 / 81 | 799 / 8 |
| ClusterComputeResource | 559 / 214 | 3,665 / 1,167 | 2,920 / 31 | 767 / 8 |

字节是 MCP 文本内容的 UTF-8 大小，包含 JSON 排版；token 使用 cl100k_base，未包含
宿主对话封装。精简详情 get_resource 的 id/name/kind 与同 ID 原始 get_api_path 的
identifier/resourceKey 一致。精简详情投影固定字段，其他原始字段需用索引内原始读取。

limit=500 的全属性基线均完整。summary| 筛选结果逐行等于全属性中的匹配行；每页10行
重建 VM/主机/集群的25/8/8条属性。父关系每页1行重建2/2/1条，均等于完整基线。
共9项对比通过。VM属性及VM/主机父关系末页仍为truncated=true、next_offset=null；
应按next_offset判断结束。

[匿名JSON测量](examples/payload-observation-2.5.0.json)包含工具、脱敏参数、字节和字段
分布、页数与对比结果，不保存资源ID、名称、地址或原始值。复跑时先以list_resources
按上述kind取一个ID，再对同ID调用精简/原始详情、全量/筛选属性及分页父关系；版本和
配置范围同上。测量脚本保存在私有任务证据中。

本轮未复现Issue #30的大详情问题。仍缺原报告的当前版本具体工具调用、target/筛选/
limit/offset、超大响应的大小和主导字段，以及用户所需事实。样本覆盖范围见英文说明；
本轮无运行时代码修改。筛选减少投影事实；分页保留选定行，但取完所有页可能增加总字节。
Issue保持开放。

[English](payload-observation-2.5.0.md)
