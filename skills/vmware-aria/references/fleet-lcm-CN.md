# Fleet LCM组件读取（未发布候选）

工具为list_fleet_lcm_components/get_fleet_lcm_component，CLI为`vmware-aria fleet-lcm list-components/get-component`，target必填。Fleet是独立服务，已有suite-api监控/证书/域工具保留其接口。

[英文正本](fleet-lcm.md)列完整YAML和远程验收步骤。配置放`~/.vmware-aria/config.yaml`的fleet_targets：host为Fleet端，operations_host为Operations认证端，username/port/operations_port/TLS/auth_source/environment均显式声明。别名须与targets不同；密码用既有.env的VMWARE_ARIA_<别名大写下划线>_PASSWORD，用户名可用同前缀_USERNAME覆盖。每次调用同时重读凭据；端点/环境配置由角色检查和transport共享进程快照，修改后重启。

每次调用单独acquire OpsToken→以serviceKeys=[fleet-lcm]交换→向配置的Fleet发送JWT Bearer，最后尝试释放OpsToken。JWT寿命未声明。响应中的服务地址不会被跟随；拒绝重定向，TLS默认校验；认证/权限错误不重放、不回退Basic/VSP。Policy/角色/环境/审计均绑定Fleet别名，最小平台读取角色仍待核实。

返回精简组件/节点和明确version来源；列表支持limit1..100/offset，单次最多读取两个原生页，以pageNumber从1、pageSize100、includeAllComponents=true请求。缺失/短页/不一致元数据、跨页总数改变、选中身份重复均返回coverage unknown。next_offset继续遍历；实时分页没有快照一致性保证。证书/配置原文不返回。补丁/BOM、缓解、宿主资格和Back-in-Time各需独立证据。

来源固定官方9.1.2.0 tag/c96bf07e；Operations规范自报9.1.2.0，Fleet自报9.1.0.0。KB463081提供9.1的OpsToken交换示例；浮动Basic/Bearer说明、KB462376 VSP token/pageNumber0与固定规范的差异保留。计划/发行接口security=[]/401未决项不在本候选实现。

离线验证覆盖端点/认证头/秘密投影、401/403和重定向停止、非法ID、分页缺口和角色/环境快照。9.1.2远程尚未验收；认证改动待独立review与远程确认后合并。远程需记录准确build和账号角色，核多页计数/详情、空集及边界、读取权限拒绝、TLS/issuer错误、JWT有效期以及响应/日志/审计秘密检查，失败/未知分开记录。

组件详情判等和列表去重按UUID值比较，输出保留源字符串大小写。UUID字段无效或同一UUID以不同大小写重复时，覆盖范围保持unknown。

CLI Policy拒绝以友好错误及退出1返回，保留一条denied审计，连接函数体不执行。
