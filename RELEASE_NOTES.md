## Unreleased

- Compare Fleet component UUID values across letter case while retaining reported spelling; reject malformed or semantically duplicate identities.
- Fleet组件UUID按值跨大小写判等，输出保留源字符串；拒绝无效或重复身份。

- Add explicit Fleet LCM component reads with isolated OpsToken exchange and checked paging; independent review/remote acceptance pending.
- 新增独立Fleet LCM组件读取、OpsToken交换及分页完整性检查；待独立评审和远程确认。

- Accept exact Cluster as an alias for ClusterComputeResource in shared resource listing; preserve custom kinds.
- 资源列表接受精确Cluster别名并映射官方ClusterComputeResource，其它自定义kind保持透传。

## Unreleased — retained alert and host-source scope

Clarify that Aria retained alert pagination does not establish full historical
or cancellation-event coverage. A missing host tool describes this run's
access gap; environment product deployment needs separate evidence.

中文：明确 Aria 保留告警的分页无法证明完整历史或取消事件覆盖；宿主缺少工具只描述
本次访问缺口，环境产品部署需另有证据。

## Unreleased

Exact inclusive metric windows now filter raw and summary points, report discarded neighbours, and can be selected through absolute MCP bounds.

中文：指标按精确包含端点的窗口过滤 raw/summary，报告剔除邻点数，MCP 可传绝对时间边界。

## v2.5.0 (2026-12-13)

Remove CLI confirmation bypass flags; require interactive confirmation for protected writes while retaining dry-run previews.

Validation details and remaining device/SDK limits are retained in the following entries. Local synthetic checks do not establish new live backend compatibility.

### Included change — CLI confirmation bypass removed

The six destructive CLI commands (`alert acknowledge`, `alert cancel`, `alert note-add`,
`maintenance start`, `maintenance end`, `report delete`) no longer accept `--yes`/`-y`.
Each asks at an interactive terminal; when stdin is not a TTY it prints a teaching error and
exits 2 without connecting or writing. `--dry-run`, where the command offers it, still runs
without a terminal and writes nothing. MCP `confirm` gates are unchanged. This reverses the
v1.9.1 decision that kept `--yes`; `yes |` no longer answers for a person because a pipe is
not a TTY.

中文：CLI 六个破坏性命令不再接受 `--yes`/`-y`；必须在交互终端确认，非 TTY 输入会输出教学性错误并以 exit 2 中止，不连接、不写入。`--dry-run` 仍可在非终端环境查看请求且不写入。MCP 的 `confirm` 确认门不变。这撤销了 v1.9.1 保留 `--yes` 的决定；管道不是 TTY，`yes |` 不再能替人作答。

## v2.4.8 (2026-11-19) — Compatible MCP result contracts

Use shared offset continuation calculations and offset-aware envelopes where applicable. Requires vmware-policy>=1.26.0. Tool names, arguments, defaults and confirmation checks are unchanged.

中文：复用公共续页计算，并在适用处使用带 offset 的分页 envelope。 依赖 vmware-policy>=1.26.0。工具名、参数、默认值和确认机制不变。

## v2.4.7 — VCF Operations patch-version guidance (2026-11-13)

- Clarify MCP startup instructions and canonical skill guidance so agents do not treat version examples or the bundled 9.1 API snapshot as an exact-release whitelist. VCF Operations 9.1.1.0 is recognized as part of the 9.x product family.
- Correct the setup prerequisite that mentioned only 8.x, and distinguish successful per-operation evidence from full live compatibility. Authentication/permission errors and individual missing/unindexed paths do not establish whole-product incompatibility.
- No endpoint, version floor, indexed-path allowlist, authorization or write behavior changed. This release does not claim full live-tool coverage on a 9.1.1.0 appliance.

## v2.4.6 (2026-11-11) — Preserve compatibility exports without redundant self-alias imports

Replace 65 redundant self-alias imports with private module bindings, preserving the exported objects and wildcard surface. Remove one duplicate import. No CLI/MCP behavior change.

Validation: focused before-fix reproductions and repository regression suites; synthetic API contracts do not establish a positive 9.1/PAIS/Horizon appliance result.

## v2.4.4 — Security documentation and Gemini extension packaging

Released 2026-11-09.

Clarify actual capability, credential, local-write and transport boundaries where applicable.
Pin documented setup/fallback tools and make credential examples owner-only before writing,
without overwriting existing files. Runtime permissions, TLS defaults and approval behavior are unchanged.
These edits do not establish a new ClawHub scan verdict.

Add the root Gemini CLI extension manifest and discovery metadata, using the existing canonical skill and exact MCP package version. No duplicate skill entrypoint is introduced.

Runtime infrastructure operations, permissions, TLS defaults and confirmation behavior are unchanged. No new vSphere/VCF 9.x or live product compatibility is claimed. ClawHub skill and bundle verdicts are checked separately after publication; documentation corrections are not a clean-scan claim.

## v2.4.5 (2026-11-10) — Bound write retries and split alert/resource modules

Restrict transient HTTP retries to GET reads even with an explicit retry budget; a lost write response must not trigger duplicate mutation, and the teaching error requests target inspection. Preserve bounded authentication recovery. Separate alert definitions/shapes, resource/metric/right-sizing projection and CLI callbacks with their existing audit and confirmation guards.

Validation: existing suites, complete CLI/MCP surface comparison, structural guard checks and security scanning; exact results are retained in the private release record. Live 9.1/Supervisor, PAIS, NSX and Horizon validation is not established by synthetic tests.

中文：本轮修复和重构范围见上述说明；保留既有 Policy、审计及确认门。合成测试不代表 9.1/Supervisor、PAIS、NSX 或 Horizon 正向真机验证。

## v2.4.3 — honor macOS proxy bypass for Aria targets (2026-11-08)

* Update public author/project contact metadata to `zhouwei008@gmail.com`.

* **Connection fix:** when macOS marks an Aria host as bypassed from its system HTTPS proxy, the HTTP client now uses a direct route for that host. It still honors CA bundle settings such as `SSL_CERT_FILE`; targets without a bypass keep their existing proxy route. Previously `httpx` picked up the proxy but missed the bypass, so token acquisition failed with a TLS connection close even though the appliance was healthy.
* **Live verification on Aria Operations 8.18.7:** `get_aria_health` returned `HEALTHY`; resource and metric-key discovery succeeded. For a powered-on VM, 24-hour `cpu|usage_average` had 56 five-minute points and p95 44.154666900634766. The summary p95 exactly matched an independent nearest-rank calculation from the raw points. A powered-off VM had no CPU points and correctly reported `no_data_in_window`, not zero.


## v2.4.2 — p95 in metric summaries; the `confirmed` alias is gone; error hints fit the error (2026-11-01)

* **Breaking for callers still sending `confirmed`:** the deprecated alias on `acknowledge_alert`, `cancel_alert`,
  `delete_alert_definition`, `delete_report`, `start_resource_maintenance` and `end_resource_maintenance` is removed. A call that passes it is refused
  as an unknown argument ("Extra inputs are not permitted") and changes nothing; pass `confirm=true`. A call without
  `confirm` previews, as before.
* **`get_resource_metrics(summary=true)` adds `p95`** per series (nearest rank), with `p95_unavailable` saying why
  when the window holds fewer than 20 numeric points ("widen the window or use a finer interval"). Issue #22.
  Live on 8.18.7: 288 five-minute points, `cpu|demandmhz` p95 50.2. A fresh lab call on 2026-11-01 was unavailable because the configured appliance did not accept a TCP 443 connection; this release does not claim a second live measurement.
* **Error hints fit the error.** A malformed id, a 400/404/409/422 the message already explains (including the
  9.0+-only fleet / findings / PromQL endpoints on 8.x) and a missing password env var now say "The error message
  says what to change; connectivity is not the problem" instead of sending the agent to `doctor`, which would
  report green. Login failures (401/403), 5xx, transport, TLS and unparseable responses keep the doctor hint.
  A TLS connection that ends early now points to service/proxy TLS logs instead of certificate trust or host/port checks.
* **`investigate_alert` on "Objects are not receiving data from adapter instance"**: `next_step` is now
  `list_resources(resource_kind=all, collection_status=NO_DATA_RECEIVING)` with the adapter kind to keep, which
  names the objects that stopped reporting, instead of "no vmware-monitor tool covers this kind".
* Setup guide: "Behind an MCP gateway" (identity per caller, read-only kept on the backends, tool-list size,
  timeouts, session expiry). AIops#45.

## v2.4.1 — a target-limited role can use this skill

* **Roles (HLD §18): the target resolver raised on every call.** It read a `name` field that this skill's target
  config does not have, so every call by a token whose role lists targets was refused as "cannot be resolved".
  Tokens with the built-in `admin` / `reader` roles, stdio and the CLI were not affected. Found on Log-Insight
  (same code in five skills); the new test calls the resolver on a real loaded config.

* Requires `mcp` ≥ 1.30, a security floor (GHSA-84m7-p3x7-pcfv).

## v2.4.0 — roles for network callers (HLD §18)

* Declares the role metadata vmware-policy ≥ 1.24.0 needs to apply **roles** to this server over HTTPS
  (HLD §18): how a missing target resolves, and that `get_api_path` escapes a role (it reads any indexed API path, account and credential listings included). With an older vmware-policy nothing changes. Once an operator runs
  `vmware-audit roles enable`, a token's role decides which tools and targets it may use here; a refused call is
  audited as `denied`. See vmware-policy's README, "Roles for network callers".
* A target-limited role is checked against the same config the connection uses: the copy the server's connection manager loaded on its first connection. Edit `config.yaml` and restart for both to see the change.
* README and setup guide: one endpoint for several people or roles.

## v2.3.0 — calls run side by side; read-only raw API escape hatch

**Calls no longer wait for each other** (HLD §16 D-13(2), via vmware-policy 1.22.0). When one server serves several
callers (`--transport https` / `http`), each call now holds its own connection to a target for as long as it runs,
up to `VMWARE_MCP_POOL_SIZE` (default 2) connections per target. Each connection is a login on Aria Operations with
its own token, so two calls never share or refresh one token. A call that finds every connection busy waits at most
300 s, then fails naming the target. The CLI and stdio keep one connection per target, as before.

**Two new read tools for questions no tool answers** (HLD §17 D-18; 44 → 46 tools, 36 read / 10 write):

* `search_api_operations(query, limit=20)` searches the suite-api operation index now shipped in the package
  (`vmware_aria/api_spec/`: vROps 8.6 and VCF Operations 9.1). It marks which operations are GET and which index
  documents each. It contacts no appliance.
* `get_api_path(path, params, target)` issues one `GET` through the target's existing client (token, retry, error
  messages). The path must match a GET operation in the index; other methods, unindexed paths, `..`, `//`, `?` or `#`
  in the path, URLs, percent-encoding and non-string params are refused before any request. A 9.x appliance is held to
  the 9.1 index; on 8.x, or when the version cannot be read, either index is accepted. Strings are sanitized; answers
  over 30,000 characters of JSON come back `truncated: true` with `original_size` — page with `pageSize`.
* CLI: `vmware-aria api search <words>` and `vmware-aria api get <path> [--param NAME=VALUE]`, audited under the same
  tool names.

The account's Aria roles still decide what can be read. Requires `vmware-policy>=1.22.0`.

## v2.2.0 — serve MCP over HTTPS

`vmware-aria mcp` can now serve the network as well as stdio (HLD §16, via vmware-policy 1.21.0):

```bash
vmware-audit token create alice          # once per caller; shown once
vmware-aria mcp --transport https --host 0.0.0.0 --port 8443 \
    --cert server.pem --key server-key.pem --public-name mcp.example.com
```

Connect a client and manage callers (Claude Code shown; any MCP client with streamable HTTP and custom headers works):

```bash
claude mcp add --transport http vmware-aria https://mcp.example.com:8443/mcp \
    --header "Authorization: Bearer $VMWARE_MCP_TOKEN"
vmware-audit token list                  # names only
vmware-audit token revoke alice          # refused from its next request, no restart
```

* Every request needs `Authorization: Bearer <token>`; the server will not start without a token, refuses Host or
  Origin values outside `--public-name`, and checks itself (unauthenticated requests must get 401) before it
  binds. `--transport http` binds loopback only, for a TLS-terminating reverse proxy.
* Audit rows record the caller as `token:<name>` and the surface as `mcp-https`. Calls naming different targets
  run in parallel; calls naming no target run one at a time.
* stdio remains the default; the `vmware-aria-mcp` console script and `python -m` are unchanged.
* Everyone who can reach the endpoint acts with this server's account; run one endpoint per privilege level.
* Requires `vmware-policy>=1.21.0` and `mcp>=1.28`.

## v2.1.0 — offer only read tools, plus chosen write tools

`vmware-aria mcp` can now offer a subset of this server's tools (HLD §17 D-16, via vmware-policy 1.20.0):

```bash
vmware-aria mcp --expose read --allow-write acknowledge_alert
```

* `--expose read` (or `VMWARE_ARIA_MCP_EXPOSE=read`) keeps only tools annotated `readOnlyHint: true`; `--allow-write a,b`
  (or `VMWARE_ARIA_MCP_ALLOW_WRITE`) keeps chosen write tools on top. The default is unchanged: every tool.
* A bad value, or a name that is not a write tool of this server, stops the server before it serves (exit 2).
  Flags and environment variables are not mixed; a blank flag counts as not given. Pre-2.0 names are accepted.
* This limits what clients are offered; it is not authorization. See "Limiting which tools are offered" in
  `references/setup-guide.md`, which also notes that an agent with a shell can bypass MCP, so the account itself
  must be least-privilege.
* Requires `vmware-policy>=1.20.0`.

## v2.0.1 — `get_resource_metrics` can return daily (or hourly) points

Reported in [VMware-AIops#45](https://github.com/vmware-skills/VMware-AIops/issues/45): pulling a month of CPU
utilisation was very expensive in tokens. The MCP tool and the CLI always asked Aria for one point per 5 minutes,
which is about 8,600 points per key for a month. The ops layer already accepted a coarser resolution; neither entry
point passed one on.

- **MCP `get_resource_metrics`** takes `interval_type` (`MINUTES`, `HOURS`, `DAYS`, `WEEKS`, `MONTHS`) and
  `interval_quantity` (≥ 1). Each point is `rollup_type` over that span, so `interval_type="DAYS"`,
  `interval_quantity=1`, `rollup_type="AVG"` gives daily averages, about 30 points per key for a month. Combine
  it with `summary=true` for one line per key. The defaults (`MINUTES`, `5`) keep the old behaviour.
- **CLI `vmware-aria resource metrics`** has `--interval-type`, `--interval-quantity` and `--rollup` (the MCP tool
  already had `rollup_type`; the CLI had no way to set it).
- The result has a new `interval` field: the resolution asked for (`type`, `quantity`, `rollup`) and `applied`,
  the resolution Aria echoes on each series (`intervalUnit` and `rollUpType`, which live 8.18.7 returns). An echo
  that is missing a field or unreadable counts as "not said" (`series_without_echo`), never as a difference;
  `applied` is `null` when no series gave a complete echo, and a `note` appears only when a complete echo differs
  from the request. Spelling differences (case, a quantifier sent as `"5"`) are normalised first.
- `interval_type`, `interval_quantity` and `rollup_type` are checked before connecting. Anything outside
  `MINUTES`/`HOURS`/`DAYS`/`WEEKS`/`MONTHS`, a quantity below 1, or a rollup outside
  `AVG`/`MAX`/`MIN`/`SUM`/`COUNT`/`LATEST` is refused with an error naming the valid values. Previously the MCP
  tool sent any `rollup_type` string to Aria (upper-cased) without checking it.
- With `rollup_type="AVG"`, the summary `max` over daily points is the highest daily average, not the peak. The
  tool description now says to use `MAX` for peaks.
- **Not yet verified against a live appliance through this tool:** DAYS with AVG, WEEKS and MONTHS. On a real
  Aria Operations 8.18.7, MINUTES/5 and HOURS/1 with AVG have been captured (Aria echoed what was asked), and
  DAYS/1 with MIN and MAX is used by the capacity tools. `applied` shows the resolution Aria reports for each
  series.

Not in this release: choosing which fields `get_resource` returns, and p95 in the summary.

## v2.0.0 — MCP tools renamed verb-first

**Breaking for MCP clients.** The VMware skill family now follows one tool-naming convention: the verb comes
first (`list_…`, `get_…`), with a domain word added where two skills would otherwise collide. In this skill the
other 40 tools already followed it; the four VCF Operations fleet/findings tools did not:

| Old MCP tool name | New MCP tool name |
|---|---|
| `findings_list` | `list_findings` |
| `fleet_certificate_list` | `list_fleet_certificates` |
| `fleet_domain_list` | `list_fleet_domains` |
| `fleet_password_account_list` | `list_fleet_password_accounts` |

Parameters, results, annotations and behaviour are unchanged; the tool count (44: 34 read, 10 write) is unchanged.
The CLI's audit records for `vmware-aria fleet …` now carry the new names.

`investigate_alert`'s `next_step` hand-off now names vmware-monitor's 2.0 tools: `investigate_vm`,
`investigate_host`, `investigate_datastore`, `get_cluster_health_summary`.

**CLI commands are unchanged.**

Deny rules in `~/.vmware/rules.yaml` written with old names keep working with vmware-policy ≥ 1.18.0 (it matches
both names); `vmware-audit policy` lists any rule that now matches more.

## v1.17.0 — the MCP instructions name the configured targets

`initialize` hands the client this server's `instructions`, and for a skill whose every tool takes a target that
text is the only place the client learns which targets exist. Until now this one shipped a static description that never named them. The model then
called tools with no target, got whatever the default was, and answered confidently about the wrong system —
measured in vmware-monitor on 2026-09-15, where a standalone ESXi host was the default, so "how many VMs does the
vCenter have" was answered from that host.

The instructions now carry, built from the loaded config on every server start:

* **`Configured targets:`** — each configured target with its host, and which one answers when none is named.
* **`Choosing a target:`** — how to pick one from what the user asked, and to ask rather than guess when the
  request does not say and the targets would answer differently.

**A config that cannot be read is said out loud, not dropped.** On a machine that has not run `init` yet — every
new install — this server now reports `Configured targets: could not be read (FileNotFoundError) — run `vmware-aria doctor`.` instead of falling silent. A client shown no listing cannot
tell "this skill has no targets worth naming" from "this skill could not read them", and only the first reading
produces a confident answer about a system nobody chose. Only the error's type is included; its text quotes the
config path.

No tool, parameter or result shape changed. A new family gate (`mcp_instructions_name_targets.py`, in
`family_smoke`) probes every server under an empty HOME, so the check runs in the state a new user is in rather
than the one the developer happens to be in.

## v1.16.0 — MCP writes preview their blast radius until `confirm=true` (HLD §7)

**Breaking for MCP callers:**

* `acknowledge_alert`, `cancel_alert`, `delete_alert_definition`, `delete_report`,
  `start_resource_maintenance` and `end_resource_maintenance` take `confirm: bool = False`. A call without
  `confirm=true` returns `{"action": "preview", "blast_radius": {...}, "hint": ...}` and changes nothing.
  The old preview shape (`preview: true`, `message`) is gone.
* **The preview now connects.** It reads the object to measure what would change; before, the preview
  answered without connecting. It still sends no write.
* **`end_resource_maintenance` no longer proceeds on an unknown state over MCP.** A resource whose state
  cannot be read, or whose adapter reports `UNKNOWN` / `NONE`, is refused (the change cannot be
  measured). The CLI keeps its old behaviour.
* **`start_resource_maintenance` refuses a resource already in maintenance** (starting again would
  replace that window, possibly someone else's) and one whose state is unknown.
* **`acknowledge_alert` refuses a cancelled alert**; `cancel_alert` on a cancelled alert returns
  `action: "noop"` and sends nothing.
* `confirmed` remains as a deprecated alias for one minor release, defaulting to null.
  `confirmed=true` still acts; an explicit `confirmed=false` holds even next to `confirm=true`. Any call
  that passes it gets a `deprecated` note. Undo descriptors now carry `confirm: true`.
* Acting responses are the existing ops results plus `blast_radius`.

**Blast radius (L1)**, from GETs this skill already makes (every path is in the suite-api index):

* alerts: alert id, definition id and name, criticality, status, control state, resource id, resource
  name (context only — an alert on a removed resource can still be cancelled), start time;
* alert definition: id, name, description, adapter and resource kind, criticality, state count;
* report: id, title (from its definition), status, definition id, completion time, owner;
* maintenance: resource id, name, kind, adapter states, in maintenance or not, mode, the requested window.

**Refusals (L3)** are teaching errors audited as failures: a blocker (above), or anything the radius
depends on that could not be read (the alert, its status, control state or resource id; the definition or
its name; the report, its status or definition id; the maintenance state). A 404 on an alert, definition or
report is reported as not found; on `start_`/`end_resource_maintenance` it reads as an unknown maintenance
state and the call is refused as unreadable.

* Requires `vmware-policy>=1.17.0`, which audits a `confirm=False` preview as `dry_run` and redacts long
  audit text in linear time.

## v1.15.0 — service state, VC_APP drill-down, readable alert ids and times

Found in a live session on Aria 8.18.7 (2026-09-15); each checked again on the lab after the fix.

* **`resource health` no longer calls a failing service healthy.** The vCenter appliance services `mem` and
  `system` scored HEALTH GREEN 100 while `SERVICE|STATUS` was orange and `SERVICE|AVAILABILITY` 0 — a badge only
  scores alerts attached to that object, and the alert sits on the parent. For SERVICE kinds the result now carries
  a `service` block (`status`, `availability`, `available`, `read_errors`, `note`); `available` is true only for 1,
  false only for 0, and null when unread.
* **Every alert's symptoms name the object they are on — for "vCenter app health is affected", the services that
  are down.** On 8.18.7 no contributing symptom carries a resource id or condition, for any alert. The id is on the
  symptom object itself (`/symptoms`, which ignores its id filter). `alert get` / `investigate_alert` symptoms now
  carry `resource_name`, `resource_kind`, `stat_key` and `condition` (live: `mem`, `system`,
  `SERVICE|AVAILABILITY`), with `resource_lookup` saying whether the read completed — a failed lookup is reported as
  unknown, never as "no resource".
  **Cost:** this applies to every alert on 8.18.7, not only vCenter app alerts. Each `alert get` /
  `investigate_alert` pages the appliance's whole symptom list — one request per 1,000 symptoms, stopping once all are
  found, capped at 20,000 symptoms (20 requests) — plus one batched `/resources` lookup. `alert acknowledge` /
  `alert cancel` read their before-state without it.
  The walk counts as complete only when every symptom is found or `pageInfo.totalCount` symptoms were read. A short
  page is not taken as the end, because a server may cap its page size. Without a total, unfound symptoms are
  `failed` (unknown), not `not_found`. A page that fails keeps what earlier pages found.
* **`resource metrics --summary`** (MCP `summary=true`): per metric n / min / max / avg / latest and the change
  points (live: `badge|health` 100 → 25). Raw points remain the default.
* **Alert ids are pasteable and times readable.** `alert list` never truncates ids (one block per alert on narrow
  terminals, a table with `Started (UTC)` on wide ones, `--json` for the envelope); `alert get` and list rows add
  the start, update and cancel times as `*_time_utc` (null when never cancelled).
* **Ids must be UUID-shaped.** `GREEN(100.0)` or two ids joined by a space used to reach Aria as an HTTP 400; alert
  and resource ids are now checked with a teaching error before any call. Ids are lowercased as Aria issues them:
  an uppercase id reached Aria fine but found nothing when used as a lookup key, so `resource health` reported "no
  availability point" for a service whose lowercase id read 0.

## v1.14.1 — CLI reads are audited

No CLI read wrote `~/.vmware/audit.db` — only MCP calls and CLI writes (`@guarded`) did. A live
`vmware-aria resource list` left the audit row count unchanged while the same read over MCP added a row.

Every CLI command that reaches Aria now passes the same `guard()` as its MCP twin and writes one
audit row under that tool's name (34 commands, `@audited`). Commands that reach nothing remote say so, with a reason (1, `@cli_local`).
A family gate now fails any CLI command that declares none of `@guarded` / `@audited` / `@cli_local`.

**Behaviour change:** a deny rule in `~/.vmware/rules.yaml` whose `operations` name a read tool now stops
that CLI command too, as it already stopped the MCP call.

Docs that said only MCP calls (or only CLI writes) reach `audit.db` are corrected.

Requires `vmware-policy>=1.15.0`.

## v1.14.0 — which objects stopped reporting, and whether a recommendation has settled

**`resource list` can say which objects stopped reporting.** With "Objects are not receiving data from adapter
instance" active on a live 8.18.7, the listing showed every object as `STARTED`. That column is Aria's lifecycle
state (a powered-off VM is `STARTED` too); the field that answers the question, `resourceStatus`, was dropped.
Rows now carry `aria_state` and `collection_status` (`DATA_RECEIVING`, `NO_DATA_RECEIVING`, …; `status` is kept and
equals `aria_state`). `list_resources` takes `collection_status` (CLI `--collection-status`) and `resource_kind="all"`
(CLI `--kind all`), because an adapter instance's objects span several kinds. A filter that matches nothing returns a
`note` naming the statuses that were seen, so a misspelt status is not read as "everything is reporting".

**Rightsizing says whether a recommendation has settled.** The memory recommendation for one VM read 9.0 GiB one day
and 12.3 GiB the next; read back by day, it had ranged from 8 GiB to 32 GiB, and the tool showed only the latest
point. Rows now carry `recommendation_range` (daily low and high of CPU, memory and disk over the last 7 days, with
`days_with_data` — the live appliance held 3) and `recommendation_stable`. A CPU or memory range wider than 5% of its
high is not settled: the row is not actionable and a caveat names the range. 5% sits between the 2.1% day-to-day
drift and the smallest genuine resize (7.4%) seen on the same appliance. The history costs two more bulk stats
queries per page, whatever the VM count; if that read fails, `history_note` says so and `actionable` is decided as
before.

**The anomaly column was right.** `System Attributes|total_alarms` had been suspected of being an alert count. The
live key catalogue names it "Total Anomalies"; the alert count is a separate key, `System Attributes|total_alert_count`,
and vcsa read 5 anomalies with no alerts. `anomaly list` now uses Aria's name and points at the other key.

## v1.13.0 — look things up, check Aria itself, and handle maintenance and alert notes

Eleven new MCP tools (33 → 44: 34 read, 10 write) and eleven new CLI commands.

**Resource catalog (3 read)** — look things up before querying them:

- `list_metric_keys` (CLI `resource keys [RESOURCE_ID] --kind --filter --limit --offset`): the keys a resource reports,
  joined with its kind's definition name and unit, or the keys a kind defines. Each row's `definition` is `found`,
  `found_by_instance`, `not_defined_for_kind` or `not_read` (definitions unreadable: name and unit unknown, not
  absent). A nonexistent resource id is a 404 error, not an empty list.
- `get_resource_properties` (CLI `resource properties <resource-id> --name`): current property values sorted by name.
- `get_resource_relationships` (CLI `resource relationships <resource-id> --type ALL|PARENT|CHILD`): related
  resources, each with `direction`. ANCESTOR and DESCENDANT are refused — Aria Operations 8.18.7 answers HTTP 400.

**Platform self-check (2 read)**:

- `get_aria_node_resources` (CLI `health node [--hours] [--json]`): Aria's own node memory, swap and heap per
  component, and watchdog restarts, from its self-monitoring objects — latest value plus window min/avg/max. Memory
  pressure is NORMAL / ELEVATED / HIGH / UNKNOWN (actual free below 20% / 10% of total); missing keys are listed, not
  zeroed. On 8.18.7 after a memory upgrade the node showed `mem|total` 15.61 GB (was 7.75), actual free 41%, pressure
  NORMAL, and 9 watchdog services with 0 restarts.
- `list_adapters` (CLI `health adapters [--kind] [--limit] [--offset] [--json]`): adapter instances with last
  collected and heartbeat age, interval, resource and metric counts, and `stale` (last collection older than
  max(3 × interval, 15 min)). On 8.18.7, 6 adapters, none stale.

**Maintenance and alert workflow (3 write, 3 read)**:

- `start_resource_maintenance` (write, risk medium; CLI `maintenance start <resource-id> [--duration MIN | --end EPOCH_MS]`):
  a timed window, or with neither option manual maintenance until ended. Returns the state before and after; undo is
  `end_resource_maintenance`, recorded only when the resource was known not to be in maintenance before.
- `end_resource_maintenance` (write, risk medium; CLI `maintenance end <resource-id>`): refuses a resource confirmed
  not in maintenance; an unknown state (unreadable, or an adapter reporting `UNKNOWN` / `NONE`) proceeds. Its undo is
  recorded only when the resource was known to be in maintenance.
- `list_maintenance_schedules` (CLI `maintenance schedules`).
- `list_alert_notes` (CLI `alert notes <alert-id>`).
- `add_alert_note` (write, risk low; CLI `alert note-add <alert-id> <text>`): does not change the alert's status.
- `get_alert_recommendations` (CLI `alert recommendations <alert-id>`): alert → the definition state matching the
  alert's severity (else the only state, else all states, noted) → prioritized recommendations; `status` is `found`,
  `partial`, `none_defined` or `unknown`. On 8.18.7 a CRITICAL vCenter-app alert returned 7.

The three writes are audited. On the CLI each asks once (`--yes` skips) and `--dry-run` prints the API call without
connecting. On MCP the two maintenance writes return a preview until `confirmed=True`; `add_alert_note` has no
confirmation gate, since a note changes neither the alert nor monitoring.

## v1.12.0 — say only what Aria Operations actually reported

Fixes from a run against a live Aria Operations 8.18.7, where several outputs were empty, unnamed
or misleading.

**Breaking: `get_resource_metrics` returns an object, not a bare dict of metrics.** On 8.18.7 a
key that is not collected and a key with no points in the window both came back as simply absent,
so an agent could not tell a wrong key from a quiet resource, and could report either as zero.
The ops function, the MCP tool and the CLI `resource metrics` (which prints it as-is) change shape:

```jsonc
// before
{"cpu|usage_average": [{"timestamp_ms": 1757700300000, "value": 3.2}]}

// after
{
  "resource_id": "<uuid>",
  "window_begin_ms": 1757700000000,
  "window_end_ms": 1757703600000,
  "metrics": {"cpu|usage_average": [{"timestamp_ms": 1757700300000, "value": 3.2}]},
  "missing": [{"metric_key": "mem|usage_avg", "reason": "not_collected_for_resource",
               "detail": "...", "similar_keys": ["mem|usage_average"]}],
  "stat_keys_on_resource": 170
}
```

`reason` is `not_collected_for_resource`, `no_data_in_window`, `resource_reports_no_stat_keys` or
`undetermined`. Code that read `result["<metric key>"]` must read `result["metrics"]["<metric key>"]`.

**Other externally visible changes since v1.11.0 — check these if you script against the output:**

1. **`get_aria_health` `healthy`** was `overall_status == "ONLINE"`; it is now `assessment == "HEALTHY"`, so an
   ONLINE node with a service in ERROR or in an unrecognised state reads `false`.
2. **`get_aria_health` `details`** is a composed sentence — node status, the assessment in words, `Not OK: …` and
   `services_error`, with the node's own details (truncated to 300 characters) inside it — not the node's raw `details`.
   On HTTP 503, `system_time_ms` now comes from the 503 body (it was `null`). The tool makes three GETs
   (`/deployment/node/status`, `/deployment/node/services/info`, `/versions/current`) instead of one.
3. **CLI `health status`** prints the assessment (HEALTHY / DEGRADED / DOWN / UNKNOWN) on its first line instead of
   ONLINE / OFFLINE, then `Node status` and `Version` lines and a per-service table (or `Services: not read (…)`);
   `Details` is always printed. Exit codes are unchanged.
4. **`doctor`**: the "Aria node type" / "Aria node info" rows are gone. New rows: "Aria version" (PASS, or WARN when it
   cannot be read) and "Aria platform" (PASS when HEALTHY, WARN when DEGRADED or UNKNOWN, FAIL when DOWN). WARN does
   not fail the run. Exit status: a node answering 503 with one service down now exits 0 (was 1); an unreadable version
   exits 0; every service in ERROR (DOWN) exits 1; an error after connecting is a FAIL on the platform row and exits 1.
5. **CLI `capacity rightsizing` table**: after `VM Name` (unchanged), the columns `Status` / `Rec. CPU` / `Rec. Mem` /
   `Rec. Disk` became `Power`, `Status`, `vCPU now→rec`, `Mem GiB now→rec`, `Disk GB`, `Act.`; a legend, per-VM
   caveats and, when set, `properties_note` print under the table.
6. **`get_top_consumers` `value`** is now the average of the window's points (last hour, 5-minute AVG rollup — what
   Aria ranks by) instead of the last point, which made a correct ranking look unsorted; the last point is the new
   `latest_value`. Items keep Aria's order, descending by `value`. Resources listed with no points are no longer rows;
   the new `excluded_no_data` (always present) counts them.
7. **A 2xx response whose body is not JSON** (a login page, an SSO redirect, a proxy) raises `NonJsonBodyError`
   (a subclass of `AriaApiError`) with a teaching message in every tool, instead of a raw JSON decode error; during
   token acquisition it raises `NotSuiteApiError`.

- **Alerts named no resource.** Every `list_alerts` row was a bare UUID. Rows now carry
  `resource_name` and `resource_kind` from one batched `/resources` lookup per page, and the result
  carries `resource_names_note` when some could not be resolved (`null` name = unknown).
- **Alert symptoms had no name or severity.** 8.18.7 symptom instances carry only ids, so all eight
  symptoms on four live alerts were blank. Each symptom now takes its name and severity from
  `/symptomdefinitions` (one batched lookup), with `definition_lookup` per symptom and
  `symptom_definitions_note` when some did not resolve.
- **Rightsizing numbers had no unit.** The CPU recommendation is MHz, not vCPUs; memory is KB; disk
  is GB (verified on 8.18.7). Rows now carry `recommended_units`, `current_vcpus`,
  `cpu_mhz_per_vcpu`, `recommended_vcpus`, `current_memory_kb`, `cpu_direction` and
  `memory_direction` (`oversized` / `undersized` / `right_sized` / `null`).
- **Rightsizing called drift a resize.** A +3 MB memory recommendation on an 8 GiB VM read as
  undersized. Memory within 1% (`MEMORY_DIRECTION_TOLERANCE`) is now `right_sized`, and a CPU
  recommendation at most 0.01 vCPU (1% of one core's MHz, `CPU_VCPU_ROUNDING_EPSILON`) above a whole number of cores
  rounds to that number — float noise; a real fraction above it still rounds up.
- **Rightsizing listed powered-off VMs and templates as if running.** Rows now carry `power_state`,
  `is_template`, `product_name`, `aria_verdict`, `actionable` (never true for a powered-off VM or a
  template) and `caveats` — including when `recommendedSize` disagrees with the engine's own
  `summary|oversized|*` / `summary|undersized|*` (seen live: 2 → 1 vCPU recommended while
  `summary|oversized|vcpus` was 0), and a reminder to check vendor minimum sizes before reducing,
  since appliances cannot be identified reliably from the API.
- **`health status` called a working platform OFFLINE.** The node reported OFFLINE (HTTP 503) with
  only `LOCATOR` not OK while data kept flowing. The health tool and CLI now add `assessment`
  (HEALTHY / DEGRADED / DOWN / UNKNOWN), `services`, `services_not_ok`, `services_unrecognized`,
  `services_error`, and `product_version`, `product_line`, `release_name`, `build_number`,
  `version_error`. That node now reads DEGRADED.
- **`doctor` could not show the version and sent you back to `doctor`.** It read a `nodeType` field
  NodeStatus does not have, and failed whenever the node was not fully ONLINE. It now has an
  "Aria version" row from `/versions/current` (e.g. "VMware Aria Operations 8.18.7 (8.x line, build
  25423534)"), the "Aria platform" row is WARN when degraded, and its error details no longer say
  "run 'vmware-aria doctor'".
- **9.0+ tools on 8.x said the version could not be read.** `product_version()` returned the whole
  release name, which the version check could not parse. It now returns the dotted version, so when
  the fleet tools, `findings_list` or `promql_query` get a 404 on 8.x they say the capability requires
  VCF Operations 9.0 or newer and name the version the appliance reports (e.g. 8.18.7).
- **`AriaApiError` gains `body` and `diagnosis`**: the parsed JSON error body (the health check reads
  the 503 body), and the message without the "run the doctor" step.
- **`get_top_consumers` ranked silence.** Resources with no data for the key are left out rather
  than ranked at zero; `excluded_no_data` counts them, and `hint` says when that shortened the list. When they took
  slots of a full `top_n`, the result is `truncated` and `hint` says to raise `top_n`.
- **Rightsizing survives a failed property read.** If `POST /resources/properties/latest/query` fails, rows still come
  back from stats with every property-derived field `null`, none actionable, one caveat per row starting "VM properties
  could not be read", and the new top-level `properties_note` naming the failure (HTTP status or no HTTP response);
  it is `null` when the read succeeded. `actionable` now requires the power state read as `Powered On` and the
  template flag read as false — unknown is not running.
- **Health says only what it observed.** An ONLINE node whose per-service breakdown was not read (including a reply with
  no service objects) stays HEALTHY, and `details` says no service was checked individually; UNKNOWN now also covers a
  service in a state other than OK or ERROR. An unreadable version or service list is reported in `version_error` /
  `services_error`, not raised; `release_name` and `product_name` are sanitized.
- **`doctor` warns on an unreadable version** (`Not read: …`) instead of failing, reports an error after connecting on
  the "Aria platform" row instead of a contradictory "Aria auth FAIL", and always disconnects.
- **`similar_keys` are safe to pass back.** Only keys that `sanitize()` leaves unchanged and at most 200 characters are
  offered (at most 10), and `detail` says how many were omitted; `metric_key` is sanitized. A stat-key list with rows in
  an unrecognised form gives `undetermined` ("N of M 'stat-key' rows in an unrecognised form"), never
  `not_collected_for_resource` or `resource_reports_no_stat_keys`.
- **Alert notes explain every unknown.** `resource_names_note` counts affected resources returned with no name in Aria
  Operations, and when the `/resources` lookup ignores its id filter, the requested ids it left out are reported as
  could not be retrieved (retry), not as deleted. `symptom_definitions_note` also counts symptoms with no definition
  id, whose missing name or severity could not be looked up.
- **Documented metric keys are checked.** A regression test fails if SKILL.md or the investigation protocol names a
  metric key Aria Operations 8.18.7 does not define (fixtures captured from its statkey definitions). The CLI
  reference's metric-key list now uses those definitions' names and units (`disk|usage_average` is disk throughput in
  KBps, `net|usage_average` KBps; `cpu|demandmhz` replaces `cpu|demand_average`, which 8.18.7 does not define for VMs).

## v1.11.0 — trust a private CA instead of turning verification off

The setup guide put `verify_ssl: false` and `curl -k` in copyable form, and told operators to
install their CA into the system trust store — which this client does not read (httpx uses the
certifi bundle and honours `SSL_CERT_FILE`, verified with a real handshake). The guide now leads
with `SSL_CERT_FILE`, keeps `verify_ssl: false` for isolated labs only, and the runtime TLS error
offers the CA first.

CLI commands are now authorised and audited under their MCP tool names, so one
deny rule scopes both surfaces. `@guarded` had defaulted to the Python function
name, so a rule denying `delete_report` refused the agent and let
`vmware-aria report delete` do the same delete. Audit rows for these commands
carry the new names from this release on:

| CLI command | was | now |
|---|---|---|
| `alert acknowledge` | `alert_acknowledge` | `acknowledge_alert` |
| `alert cancel` | `alert_cancel` | `cancel_alert` |
| `report generate` | `report_generate` | `generate_report` |
| `report delete` | `report_delete` | `delete_report` |

Rows written before this release keep the old names, so a query over `~/.vmware/audit.db` that
spans the upgrade needs both. **A deny rule written against an old CLI name no longer matches** —
rename it to the MCP tool name in the table, or the command it was meant to stop runs unchecked.

**Environment-scoped deny rules now apply to CLI writes.** The skill's environment resolver was
registered only when the MCP server was imported, which the CLI never does — so a
`freeze-production-writes` rule stopped the MCP tool and not the CLI command doing the same
thing. It now lives in `policy_environment.py`, imported by both surfaces. (With vmware-policy
1.13.1 the CLI's `--config` file is the one whose labels are judged.)

**OpenClaw could not show this skill to the model.** `metadata.openclaw.requires` listed
config *file paths* under `requires.config`, which OpenClaw reads as `openclaw.json` keys that
must be truthy — so the skill was "needs setup / not visible to the model" whatever was on disk
(verified on OpenClaw 2026.6.35). `requires.env` named an optional override and `requires.bins`
demanded a CLI that a plugin install (uvx) never has. `requires` is now `anyBins: [<cli>, "uvx"]`;
the variables are still declared, under `optional.env`.

**Install commands in the skill pin this release.** ClawHub reviews SKILL.md and references/,
not the package they install, so an unpinned `uv tool install` vouched for code nobody reviewed.
Every install command for this package in the skill now names this version.

**A config path written as `~/…` now resolves.** Every MCP example config and setup-guide snippet
sets `VMWARE_ARIA_CONFIG` to `~/.vmware-aria/config.yaml`, but MCP clients pass env values verbatim and the
path was used unexpanded, so copying the snippet gave "Config file not found" for a file that was
there. `~` is now expanded in the variable and in `--config`.

## v1.10.0 — a zero from the capacity engine is not a size

Rightsizing rebuilt against what the official documentation and both API lines
actually say, ahead of a customer engagement that leads with it.

**A published zero now reads as `reclaimable`.** KB 379521: after 8.17 the
engine publishes 0 continuously while it holds a VM reclaimable. This tool
passed that through in a field called `recommended_cpu` — telling a caller, or
an agent, to size the VM down to nothing. Zero now sets
`sizing_status: "reclaimable"` and the recommendation stays null.

**Absence stopped pretending to be "no data".** A VM needing no resize
publishes nothing, and so does one the analytics never scored; the appliance
does not distinguish them, so `sizing_status: "none_published"` says the
ambiguity out loud. The CLI renders the three states distinctly — a reclaimable
VM and an unscored one no longer print as the same empty pair.

**The third documented key.** Broadcom's Capacity Analytics list names
`OnlineCapacityAnalytics|{cpu,mem,diskspace}|recommendedSize`; this read two.
`recommended_diskspace` is now in the row.

**A 25-hour stats window.** The capacity engine publishes on its own cadence,
which no document commits to; behind the previous 1-hour window, any cadence
longer than an hour read every VM as none_published on an estate that has
recommendations. LATEST still returns one newest point per key.

**Both API lines are now asserted, not assumed.** The full VCF Operations
9.1.0.0 operation index (504 operations, from the official vcf-api-specs repo)
sits beside the 8.6 one, and a regression test requires every call this skill
makes to resolve in both — with the five 9.1-only calls (Fleet, Diagnostics,
PromQL) named in an explicit list, so a sixth cannot slip in and quietly 404 on
8.x estates.

Breaking for consumers of `list_rightsizing_recommendations`: rows carry two new
fields, and a raw 0 will no longer appear as a recommended size.

`scripts/probe_aria_rightsizing.py` (read-only, in the family repo) asks a live
appliance which of these keys it actually publishes and what they answer —
run it on each estate before quoting numbers from this tool.

## v1.9.1 — two prompts before an irreversible report delete

`report delete` — whose own tool description says "Irreversible" — asked once,
while the rest of the family asks twice for anything the MCP layer annotates
`destructiveHint=True`. `alert cancel` did the same. Both ask twice now.

**`--yes` still works, and skips both prompts.** Removing it was tried on a
consistency argument and reverted: `yes | vmware-aria report delete r-1`
satisfies any number of prompts, so the flag grants nothing a shell does not
already grant — this project's own docs say the prompts "defend the mistyped
command, not a determined caller". What removing it *would* have done is break
every script using a flag documented in three places. A declared `--yes` is also
more auditable than a pipe, which leaves nothing behind.

`alert acknowledge` is unchanged: it takes ownership, destroys nothing, and is
not annotated destructive.

## v1.9.0 — two report fields that were not what their names said

**`GET /reports` rows have no `name`.** The title is in `description`; the
endpoint that has both fields with different meanings is `/reportdefinitions`,
and its convention had been applied to the wrong endpoint. Every report ever
listed showed an empty Name. What made it hard to diagnose is the asymmetry: the
*server-side* name filter works, so a caller could successfully filter by a title
the tool had never shown them, which reads as "filtering is broken" rather than
"the column is empty".

**`get_report` needed its own rule, not the list's.** `GET /reports/{id}` also
has a null `name` and also has a `description` — holding the explanatory blurb,
not the title. Reusing the list's rule put a whole sentence in the name field and
made two functions disagree about the same report. The title now comes from the
report's definition, or is `null`; the blurb is reported as `description`, as
itself.

**`completion_time_ms` was a date string.** The appliance sends
`"Sun Aug 30 04:40:08 UTC 2026"` under a name promising epoch milliseconds.
`completion_time` now carries the raw value and `completion_time_ms` is populated
only when it really is a number — `null` means "not expressed as epoch ms", which
a caller can branch on. A guessed conversion could not be told from a real one.

**Version floors on the six calls that only exist on 9.x.** Their absence from
the vROps 8.6 operation index in `tests/eval/spec` is the evidence, not a
recollection. On an 8.x appliance they 404, and the generic remedy sent operators
after a UUID that was never wrong. The other 20 call sites are in the 8.6 index
and are deliberately left alone.

Also: `.env` permissions go through `vmware_policy.fsperms` rather than POSIX
mode bits.

## v1.8.15 — the test suite runs on a non-UTF-8 machine, and the guardrail tests with it


**The suite now runs on a cp936 machine.** Round 3 of the VCF 9 field testing ran
on Windows Server 2025 with locale cp936. Across the family four repos' suites --
1687 tests -- never executed at all, dying at collection reading our own UTF-8
sources, and 101 more failed the same way. Most of those were the tests that
verify the destructive-operation guardrails: the guardrails were fine, the tests
that check them could not open a file. On the UTF-8 CI every one of them was
green. A security test that cannot run is not a security test.

Every text read and write here names its encoding now, `tests/` included -- the
previous round fixed only the package, which is why this came back. A gate in
`family_smoke` scans both trees by AST, and the whole family's suites were re-run
under an ASCII locale to confirm: 15 of 15 green, from 1 of 15.

**`--help` no longer dies on a console that cannot encode it.** On any console
whose encoding cannot carry the characters in our own help text, `--help` exited
with a `UnicodeEncodeError` traceback -- unavailable exactly on the machines
where it is most needed. Four repos were affected; the handler is now relaxed in
all fifteen so a glyph degrades instead of killing the command.

**Its environment resolver no longer answers for other skills.**
`set_environment_resolver` wrote one process-global slot and twelve servers
registered into it at import time, so the last one won for all of them --
measured taking a `freeze-production-writes` rule from DENY to ALLOW on another
skill's production target. Registration is keyed by skill now (requires
vmware-policy 1.12.0).

**The `.env` permission check stopped being permanently red on Windows.** It was
POSIX-only, and `chmod 600` there exits 0 without changing any bits -- so
`doctor` printed a failure on every run with a remedy that could not clear it.
Three states now, via `vmware_policy.fsperms`: only a demonstrated exposure
fails, and "this platform cannot answer" says so and offers `icacls`.

**Unknown tool arguments are refused instead of dropped.** The schema declared
`additionalProperties: false` and the runtime accepted them anyway, so a filter
argument whose name a model guessed wrong returned the *unfiltered* result with
nothing to indicate anything had been discarded. Fixed in vmware-policy 1.12.0
and in force here.

Requires vmware-policy 1.12.0.

## v1.8.14 — ranking one page and calling it the estate

`list_anomalies` ranked one page instead of the estate. `limit` went down the
wire as the API's `pageSize` before the sort, so the true top anomaly was absent
at `limit=3`. It now enumerates and ranks before cutting, with a stated bound:
past 5000 objects the scan stops and says so rather than implying completeness.

The fleet reads returning zero were not a regression — `git log --all` shows
that fix never existed. They failed because `_extract_rows` was a list of
guessed container names, so an unguessed name was indistinguishable from an
empty fleet. Recognition is by shape now, with the names as a fast path.

Four error messages also ran past the 300-character cap that renders them, so
their remedies were cut before the agent could read them.

**The `vmware-policy` floor moves to >=1.11.0.** Policy 1.11.0 stops the engine
failing open: on a host whose locale is not UTF-8, reading `rules.yaml` raised a
decode error that was swallowed, and a `freeze-production-writes` rule came back
ALLOW. No new API is used here, so the floor could have stayed — it is raised
because leaving it low means a user resolving 1.10.0 keeps the permissive engine
and the fix never reaches them. One behaviour travels with it: on a host whose
rules file cannot be read, operations move from all-allowed to all-denied.
`VMWARE_POLICY_DISABLED=1` is checked above the rules, so the escape hatch does
not itself depend on them loading.

Also in this release: the suite no longer appends to the operator's real
`~/.vmware/audit.db`. It held over 30,000 rows dominated by tool names nobody
had invoked, including 1,400 entries for a destructive operation that never
happened — an audit trail carrying test fiction cannot answer the question it is
kept for.

## v1.8.13 — the schema an agent reads now carries the descriptions

Parameter descriptions reach the JSON schema for the first time. An MCP client
sees the schema, not the docstring, and this repo's coverage of `description`
and `additionalProperties` was 0% — while nearly every parameter was already
described in an `Args:` block no client ever receives.

Measured on a real VCF 9.1 estate, the gap produced a silent failure with no
error at any stage: a parameter name guessed wrong is discarded and the tool
returns the full unfiltered result; a value guessed wrong (`power_state=
"running"`) returns 0 rows where there were 11.

vmware-policy 1.10.0's `describe_tool_parameters` copies what is already
written, so the docstring is now load-bearing and the two cannot drift apart. It
removes the `Args:` block from the description once copied — both travel in
every `tools/list` response, so leaving it bills the same sentences twice
against the manifest's token budget. `additionalProperties` is closed: an open
schema is room for a model to invent arguments that are then silently
discarded, which is the other half of the same failure.

**The `vmware-policy` floor moves to >=1.10.0.** Older releases have no
`describe_tool_parameters`, and resolving one gives an ImportError at server
start rather than a missing feature.

The Chinese README also said 28 tools where there are 33, and 21 read where
there are 26.

## v1.8.12 — two empty results that read as "nothing is wrong", and a clamp that hid 2,283 alerts

Found against a real VCF Operations 9.1 deployment.

**`fleet_domain_list` reported 0 domains where there was 1.** The response model
is `VCFDomainSummaries` — an object with three sibling arrays
(`configuredDomains`, `notConfiguredDomains`, `removedDomains`) — and the code
looked for a single container the appliance never sends, so the one configured
domain fell through as an unrecognised shape. Rows now carry
`configuration_state`, so a removed domain does not read as a live one.

**`get_alert` returned empty symptoms for every alert** — 5 of 5 CRITICAL alerts
explained nothing, from the tool that exists to explain *why* an alert fired.
The symptoms are three levels deep under the same repeated key and the parser
unwrapped one. Fixing the nesting alone would still have produced blank rows:
the 9.1 leaf carries none of `severity`/`message`/`symptomDefinitionId` —
severity lives on `alertConditions[].severity`, the ids are the plural
`symptomDefinitionsIds`, and the triggering condition was not being read at all.

Both now distinguish "there are none" from "nothing matched the shapes I know",
and the note survives to the surface: `_UNRECOGNIZED_SHAPE_NOTE` existed
precisely to prevent a dangerous false all-clear, and the CLI was reading only
`["items"]` and throwing it away.

**The three list tools hard-clamped at 500 with no offset**, so 2,283 alerts
were unreachable under any combination of parameters — while the hint said
"Raise limit to see the rest", which cannot work against a ceiling. The clamp is
a page size now, with `next_offset` to walk it. `list_alerts` walks the
appliance's own `page`/`pageSize` rather than computing `page = offset //
pageSize`, because the appliance picks its own page size and the arithmetic
would land the window somewhere else silently; it also stops on a page adding no
unseen `alertId`, since this endpoint has a recorded habit of accepting
parameters and ignoring them.

**`verify_ssl: false` needed a package this skill never declared** — a clean
install died with `No module named 'urllib3'` against a self-signed target,
which is the VCF default. The guarded code was already inert: this client is
httpx, which never used urllib3.

**`doctor` reported PASS on a config file the tools never open.** With
`VMWARE_ARIA_CONFIG` set it inspected the default path and then passed that path
explicitly to `load_config`, suppressing the variable there too — internally
consistent about the wrong file, and green about it. Also: the Dockerfile could
not build the wheel it installs, and `server.json` never started the MCP server.

## v1.8.11 — two wrong numbers: the server's own version, and the advertised tool count

Both defects were invisible to the test suites and both were user-facing.

- **The MCP server reported the SDK's version as its own.** `FastMCP` accepts no
  `version` argument and leaves the lowlevel server's at `None`; with it `None`
  the SDK answers `initialize` with its OWN version. Every skill in the family
  therefore told its client it was mcp 1.29.1 — a number that exists for no
  package here, and one that would change with an SDK bump and no code change of
  ours. Verified end to end rather than by reading: unset the field and a probe
  server reports the installed SDK's version; set it and it reports ours.
- **server.json advertised a stale tool count.** That number is what MCP Registry
  publishes and what the plugin manifest and marketplace copy, so one stale
  integer was wrong in three public places. Corrected against the registered
  tools: 18 advertised, 33 real. README and SKILL.md were already right.

Also new: this repo is installable as a Claude Code plugin
(`/plugin install vmware-aria@vmware-skills`). The skill and its MCP server arrive in
one step; nothing is duplicated, the manifest points at the existing `skills/`
tree. family_smoke gained three gates — the server's reported version, the plugin
manifest's agreement with pyproject, and the advertised tool count against the
live registration.

## v1.8.10 (2026-08-06) — VCF Operations 9.1 fleet, diagnostics, and real-time PromQL (5 read tools, path-verified but not yet run on a live 9.1 appliance)

Five read-only tools for VCF Operations 9.1 (the VCF 9 rebrand of Aria Operations),
taking the skill from **28 → 33 MCP tools (26 read + 7 write)**. All five are
read-only — no rotation, no writes:

| Tool | CLI | What it reads |
|---|---|---|
| `fleet_certificate_list` | `vmware-aria fleet certificates` | certificate status/expiry across the VCF fleet |
| `fleet_password_account_list` | `vmware-aria fleet passwords` | managed password-account status (never rotates/sets) |
| `fleet_domain_list` | `vmware-aria fleet domains <integration-id>` | SDDC/workload domains behind one registered VCF integration |
| `findings_list` | `vmware-aria fleet findings` | operational diagnostic findings (NOT compliance — use vmware-harden) |
| `promql_query` | `vmware-aria fleet promql <expr>` | real-time (~2s) Prometheus instant query via the VODAP service |

### Honest status: paths VERIFIED, live 9.1 appliance NOT yet exercised

This is a beta surface. The endpoint **paths** are verified against the VCF
Operations 9.1 OpenAPI (`vcf-operations-openapi.json` / `realtime-metrics-openapi.json`,
9.1.0.0) and seeded into `tests/eval/spec/vcf91_fleet_operations.json`, where the
whole-tree phantom-endpoint scan (踩坑 #36) now enforces that every HTTP call the new
ops modules make resolves to a listed path. What that guard does **not** cover, and
what has **not** been confirmed on a live 9.1 appliance:

- **Response field names** are read defensively (`.get` / degrade-to-empty), so a
  field absent or renamed on a real appliance yields an empty value rather than a
  crash — but that also means the exact wire schema is unverified. Every summarizer
  tries several plausible container/field names.
- **`promql_query` reaches a sibling service whose base path `/data-query-service`
  is INFERRED** from the Swagger UI location, not a wire capture. It is marked
  `INFERRED` in the spec, and every PromQL result envelope carries
  `base_path_confirmed: False` to surface the caveat to the caller.
- PromQL is a **2-hop token exchange** — locate the `VCF_VODAP` integration service,
  then exchange the suite-api OpsToken for a service-scoped Bearer JWT — and requires
  the real-time metrics (VODAP) integration to be registered; if it is not, the tool
  returns an actionable teaching error, not historical data.

### Fable5-review fixes applied this release

- **Empty result is no longer read as a confident "none" (踩坑 形态 #1).** Because the
  9.1 response schemas are not pinned, a drifted shape returning no rows would let an
  agent report "no expiring certificates" or "no findings" — a dangerous false
  all-clear. Each fleet/findings tool now distinguishes a *recognised* empty container
  (genuine "none", no note) from an *unrecognised* non-empty shape it could not parse,
  and attaches an `note` marking the empty result as **unconfirmed** in the latter case.
- **PromQL `/integrations/services` in an unrecognised shape no longer claims "VODAP not
  registered — enable it"** — it may in fact be registered; the error now says the shape
  could not be determined and asks the operator to verify, instead of a misleading
  "enable it" instruction.
- **LOW-1**: a `VCF_VODAP` service registered but exposing no `serviceKeys` now raises an
  authored teaching error about integration health, instead of posting
  `{"serviceKeys": null}` and surfacing a generic HTTP 400 that teaches nothing.
- **LOW-2**: a 401/403 from the data-query service is re-worded to point at the exchanged
  VODAP Bearer token / integration health — **not** the suite-api
  `VMWARE_ARIA_<TARGET>_PASSWORD` env var, which the generic connection-layer 401 hint
  would wrongly name for this path.
- **Phantom-endpoint guard hardened (踩坑 #36 / #41).** `client.raw_request()` (the new
  absolute-URL helper the PromQL path uses to reach the sibling service with a Bearer
  header) bypasses the `(method, path)` AST scanner, so a new `raw_request` call site
  could ship an unverified URL with every scanner green. A regression now confines the
  name to `connection.py` (its definition) and `ops/promql.py` (the one gated call site),
  and asserts it actually *saw* both known sites so a broken glob can't pass while
  checking nothing.

The `test_mcp_parity.py` expected counts were bumped to 33/26/7 and the capability
grader's non-entity set now excludes the operator-supplied `integration_id`.

## v1.8.9 — moved to vmware-skills org + MCP Registry namespace io.github.vmware-skills/vmware-aria

Repo transferred from github.com/zw008 to github.com/vmware-skills (redirects preserve old links).
MCP Registry server renamed to `io.github.vmware-skills/*`; the old `io.github.zw008/*` entry is deprecated.
All in-repo links updated. No functional code change on this line beyond the org move.

## v1.8.8 — CLI writes now route through policy + audit, exactly like the MCP tools

Every state-changing CLI command is now wrapped by `@guarded`, the CLI counterpart
to the MCP `@vmware_tool` decorator: it runs the same vmware-policy `guard()`
authorization and writes the same `audit_call()` row to `~/.vmware/audit.db`. A
`delete`/`disable`/destructive command run through a shell is now authorized and
recorded exactly like the equivalent MCP tool — closing the gap where CLI writes
bypassed policy and landed only in the legacy per-skill log (HLD I-1/I-8).

- a policy `deny` rule now refuses the operation on the CLI with a teaching line
  naming the rule that fired, not a traceback
- the legacy per-skill audit log is still written this release (dual-write); it is
  removed at 2.0
- **requires vmware-policy >= 1.8.8** (the release that adds the shared `guarded` core)
- a regression test derives the write-command set from the MCP `[WRITE]` markers and
  asserts every one is `@guarded`, so a new write command cannot ship unguarded

Also carries the environment-field docstring correction (an optional label a `deny`
rule may scope to — there is no "warn now / refuse next major" gate).

## v1.8.7 (2026-07-21) — the skill-level read-only switch is removed; read/write authorization is the vCenter account's job (RBAC)

### Removed: `VMWARE_READ_ONLY` / `read_only:` — give the agent a read-only service account instead

The skill-level read-only switch is gone. It was enforced only on the MCP tool
registry, and any agent with a shell (every SKILL.md grants `allowed-tools: Bash`)
could reach the same change one CLI command away — so it withheld the *tool*, not
the *capability*. It was never a real boundary.

To run an agent read-only, give it a **read-only vCenter/NSX service account
(RBAC)**. Writes are then refused at the platform, un-bypassably, regardless of
surface or shell — the one place read/write control cannot be stepped around. A
config still carrying `read_only: true` is ignored, with a one-time warning that
names the replacement (no silent behavior change).

### Removed: approval tiers and the declared-environment gate (via vmware-policy)

The graduated-autonomy approval tiers (`confirm`/`dual`/`review`) and the "declare
an environment or be refused" baseline are removed — they only ever fired on the
rarest configuration while carrying the family's most complex machinery. Opt-in
`deny` rules and the maintenance window remain, and apply identically wherever a
tool runs.

### Added: offline / air-gapped install docs

The README now covers installing from source without editable mode (for older
`pip`) and building wheels to carry onto an air-gapped host — the modern PEP 517
layout has no `setup.py` by design, which is expected, not a missing file.

This release also carries the accumulated fixes staged since 1.8.5.

## v1.8.5 (2026-07-20) — the two fixes v1.8.4 announced now actually work

Four adversarial reviews of v1.8.4 found that both of its headline fixes were
incomplete in ways the release notes did not reflect. This release makes them
real. If you are on 1.8.4, this is the one to take.

### Fixed — a failure that was *returned* was still audited as a success

vmware-policy 1.8.4 added `report_tool_failure()` for tools that catch an
exception and return an error payload instead of raising. **No skill called it.**

Every string-returning tool therefore kept doing exactly what 1.8.4 said it had
stopped doing: writing `status=ok` to `~/.vmware/audit.db` for an operation that
failed, recording an undo token for a change that never happened, and telling the
circuit breaker the call succeeded so repeated failures never tripped it.

The surface this covered is not marginal:

| Skill | What was mis-audited |
|---|---|
| vmware-aiops | 25 of 49 tools, including **every undo-bearing write** — a failed `vm_power_on` left an undo token saying "power it back off" |
| vmware-avi | all 28 tools, including `vs_toggle` and `ako_restart` |
| vmware-storage | all 4 write tools |
| vmware-nsx | the 5 delete tools |

vmware-avi is worth calling out: before 1.8.4 its exceptions propagated and the
audit was correct. 1.8.4 caught them and returned a string, so **that release made
its audit trail worse than it had been.**

Skills whose tools already return dict payloads (vmware-monitor, vmware-vks,
vmware-aria, vmware-log-insight, vmware-harden, vmware-debug, vmware-pilot) were
already detected correctly. They gained a test proving it rather than a redundant
call.

### Fixed — narrowing `OSError` did not close the leak it was meant to close

1.8.4 narrowed the `_safe_error` passthrough because bare `OSError` let TLS and
DNS failures reach the agent with hostnames and certificate subjects in them.
That narrowing had no effect on the error it was written for:

```
ssl.SSLCertVerificationError → ssl.SSLError → OSError, ValueError
```

`ValueError` has been on every allowlist since long before 1.8.4, so a
certificate failure kept passing through — the commonest self-signed-certificate
failure in this family, carrying the hostname it was checked against. An
allowlist structurally cannot express "not this one".

Where `ssl.SSLError` can actually surface — the pyVmomi skills — it is now
reduced *ahead* of the allowlist. In the httpx skills TLS arrives wrapped as
`httpx.ConnectError`, and in vmware-avi as `requests.exceptions.SSLError`, so the
guard cannot fire there; in those skills the leak was the raw exception
interpolated into an already-allowlisted `*ApiError`, and that is now authored
text naming the config target and `verify_ssl` instead of the exception.

The missing-password error — this family's most common first-run failure, whose
entire remedy is the environment variable name it carries — keeps its message
through a narrow `ConfigError(OSError)` rather than the base class. Connection
failures are translated at the connection layer into an authored remedy that
names the target and the setting to change, with the raw detail left on
`__cause__` for the server log.

### Also fixed

- **vmware-vks**: the quickstart documented a password variable the code never
  reads — following `README.md` verbatim produced "Password not found". Five
  places, plus six references to a `doctor` command this CLI has never had, two
  descriptions promising fields the tools do not return, and eight teaching
  messages that `RuntimeError` was masking.
- **vmware-nsx**: an error cited `--route-advertisement`; the flag is `--advertise`.
- **vmware-pilot**: `get_workflow_status` told the model to call `approve` — a
  tool the read-only gate withholds — as the required next step; and a hint
  pointed at a filename that could never appear in that message.
- **vmware-aiops**: `vm_task_status` polling a *failed task* returned
  `{"state": "error", "error": ...}` from a successful read, which the new
  detection read as the call itself failing. The field is now `task_error`.
  **This is a breaking change for anything parsing that payload.**
- Several remedies that were still being cut by the 300-character cap the 1.8.4
  notes claimed to have addressed.

### Known and not fixed

`ConnectionError` remains one type from two sources in several skills — a
skill's own authored message and urllib3's `HTTPSConnectionPool(host=..., port=...)`
share it, and an allowlist cannot separate them. vmware-vks is converted; the
rest need their own domain type and are deferred rather than half-done.

## v1.8.4 (2026-07-20) — errors that teach, and tool descriptions a small model can route from

A capability eval was rolled out across the family and asked two open questions:
when a call fails, is the model told enough to fix it, and can it pick the right
tool from the description alone? Both answers were worse than anyone thought, and
in several places the reason was that the measurement was looking somewhere other
than where the model reads.

### Fixed — teaching messages were being discarded on the way to the agent

`_safe_error` reduces unrecognised exceptions to `"<Class>: operation failed."`
so raw API text, credentials in URLs and internal paths cannot reach an agent.
Its allowlist held only the builtin validation errors — so this skill's **own**
domain exceptions, the ones that exist precisely to carry a corrected next step,
had their messages replaced by their class names.

The effect was invisible from the CLI, which prints those messages in full.

The worst case was shared by nine skills: `config.py` raises exactly one
`OSError`, the missing-password error, whose entire remedy is the environment
variable name it names. An agent hitting an unconfigured target received
`OSError: operation failed.` and had nothing to act on. That is the family's most
common first-run failure, and it landed one release after the documented variable
names were corrected — so the message that would have unstuck the operator was
the one being thrown away.

The rule is now the property it always meant: **every exception this skill raises
on purpose passes through**, and only genuinely unplanned ones are reduced.
`RuntimeError` stays reduced — it is the generic catch-all and in several skills
carries raw upstream text.

### Fixed — error messages now carry the correction

Every message that reported a failure without saying how to recover was
rewritten: it names the offending value, gives an imperative remedy, and names
something concrete to act on — a tool that exists, a real CLI command, a config
file, an environment variable. Recovery becomes an instruction-following problem
rather than an inference one, which is what a weak model can still do.

Three classes of defect surfaced while doing it:

- **Remedies that were never delivered.** `_safe_error` truncates with no
  ellipsis, so a message longer than the cap loses its closing sentence
  silently. One message had been shipping at 396 characters against a 300-char
  cap — its remedy had never once reached an agent. Messages now lead with the
  remedy so a long interpolated value truncates the expendable detail instead.
- **Commands that do not exist.** One skill's error hints named a `doctor`
  subcommand it does not have.
- **Tools that do not exist.** A tool description pointed at two sibling-skill
  tools that had been renamed, and another named a tool that had moved to a
  different skill entirely.

### Improved — tool descriptions state when to use them and what to call next

The description is the API for a small model: an unstated routing rule is a
routing rule that does not exist, and a tool with no stated next hop is one the
model stops at. Descriptions now say when to prefer this tool over a sibling,
what shape comes back, the caveat that bites, and which tool to call after.

**Manifest size did not grow.** Descriptions load into every session, so the
routing clauses were paid for by cutting duplicated reference material —
repeated boilerplate, examples that restated the parameter list, and prose
copies of the pagination contract.

### Note

Every tool and CLI command named anywhere in this release was verified against
the live MCP registry and the live command tree, not against documentation.

## v1.8.3 (2026-07-20) — credentials resolve as a pair; documented env vars now exist

### Added — the per-target username can come from the environment

Adapted from [VMware-AIops#33](https://github.com/vmware-skills/VMware-AIops/pull/33) by
@wright-bench, with thanks. The password already resolved from an env var; the
username did not, so a deployment injecting credentials from a secret store
(systemd `EnvironmentFile`, container secrets, a vault sidecar) could externalise
only half of the pair — and a config-file username paired with an env password
from a different account logs in as nobody.

`<PASSWORD-KEY-PREFIX>_USERNAME` now overrides the `username:` in config.yaml,
using that skill's own password-key convention. Absent, config.yaml still wins;
nothing changes for anyone not setting it.

**Resolved on every access, like the password.** The contributed version read the
username once at load time while the password stayed a property, which
reintroduces exactly the split the override exists to prevent: a sidecar rotating
both halves mid-process moves the password and leaves the username behind. A test
pins that both halves resolve at the same moment.

### Fixed — documented credential variables that the code never read

Rolling the above across the family surfaced a separate defect: four skills
documented a password variable their own loader does not look up. An operator
following the documentation exactly — correct file, correct place, correct-looking
name — got "Password not found".

| Skill | Documented | Actually read |
|---|---|---|
| vmware-nsx | `VMWARE_NSX_<TARGET>_PASSWORD` for target `nsx-prod` → `VMWARE_NSX_PROD_PASSWORD` | `VMWARE_NSX_NSX_PROD_PASSWORD` |
| vmware-nsx-security | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_NSX_SECURITY_<TARGET>_PASSWORD` |
| vmware-aria | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_ARIA_<TARGET>_PASSWORD` |
| vmware-vks | `VMWARE_<TARGET>_PASSWORD` | `VMWARE_VKS_<TARGET>_PASSWORD` |
| vmware-avi | three different forms across three files | `<CONTROLLER>_PASSWORD` |

The prefixes genuinely differ per skill, so nothing could be fixed by
standardising a pattern — each repo's docs were corrected against its own code.
The code was left alone: changing a key would break every existing deployment.

`family_smoke.sh` now compares the credential variables named in each repo's docs
against the ones that repo's code builds, so the two cannot drift apart again.

## v1.8.2 (2026-07-20) — the MCP server moves into the package namespace

### Fixed — co-installing two skills broke all but the last one

Every skill shipped its MCP server as a **top-level `mcp_server` package**. Python
has one top-level namespace, so installing any two of them into one environment let
the second overwrite the first — silently, with no error and no warning.

    uv tool install vmware-aiops   ->  49 tools   (correct)
    uv pip  install vmware-aiops   ->  27 tools   (Monitor's read-only server)

vmware-aiops depends on vmware-monitor, so this was not an edge case: **every pip
install hit it**, and the operator got 27 read-only tools where 49 were expected,
with all 35 write tools missing. Docker images, shared MCP hosts and CI runners that
install more than one skill were affected the same way.

The server now lives at `vmware_<skill>/mcp_server/`, a name only this package can
claim. Introduced 2026-02-26; it survived 70 releases because every test ran against
a single package in its own repo, where the local directory shadows site-packages —
the conflict was invisible by construction.

**Migration.** Console scripts are unchanged: `vmware-<skill>` and
`vmware-<skill>-mcp` work exactly as before, as does `"command": "vmware-<skill>",
"args": ["mcp"]` in an MCP client config. Only a direct `python -m mcp_server`
breaks; use `python -m vmware_<skill>.mcp_server`.

### Added — `references/agent-guardrails.md` in every skill

The operating rules for local and small models (Llama 3.3 70B, Qwen, Mistral via
Goose / Ollama / OpenShift AI) existed in two skills. They now ship in all 13, each
with its own tool counts and failure modes, and are linked from every SKILL.md.

## v1.8.1 (2026-07-19) — read-only mode reaches the surfaces that teach it

v1.8.0 put read-only mode in the code and documented it in the README only.
Every other layer was empty, and each serves a different reader: SKILL.md is what
the agent loads, setup-guide is what an operator reads while configuring, `doctor`
is where they verify it took. The gap had two concrete costs.

An agent read SKILL.md, called a write tool the gate had withheld, and got nothing
back — with no way to learn that the absence was a deliberate lockdown rather than
a fault. It reads as a broken tool, so the model retries or hunts for a workaround.

An operator who set the switch had no way to confirm it. The only signal was a line
in the MCP server's start-up log.

### Added — the feature is now documented where each reader looks

- **SKILL.md** — a short section telling the agent that a missing write tool is a
  lockdown, not a fault: name the blocked operation, do not retry, do not route
  around it.
- **references/setup-guide.md** — the operator's view: how to enable it, the
  precedence chain, and how to verify.
- **references/capabilities.md** — which tools the gate withholds.

### Added — `doctor` reports the read-only state

`vmware-aria doctor` now shows whether read-only mode is on, **which** of the three
switches decided it, and the value as written. A typo'd value (`ture`) is called
out as a typo rather than reported as a confident ON — it resolves to on, which is
fail-closed but almost never what was meant.

The resolution runs through `vmware_policy.read_only_status()` rather than a local
copy of the precedence chain: a doctor that disagrees with the gate it reports on is
worse than no doctor. Requires `vmware-policy>=1.8.1`.

## v1.8.0 (2026-07-18) — read-only mode, working policy defaults, declared environments

Family release driven by [VMware-AIops#31](https://github.com/vmware-skills/VMware-AIops/issues/31),
where an operator running Llama 3.3 70B (Goose / OpenShift AI, on-prem H100) had to
hand-write 17 prompt guardrails to make tool calling reliable. A prompt is advisory — a
model can ignore it. Every guardrail that could move into the harness has.

### Added
- **Read-only mode.** Set `VMWARE_READ_ONLY=true` (or `VMWARE_<SKILL>_READ_ONLY`, or
  `read_only: true` in config.yaml) and every write tool is removed from the MCP registry
  at start-up. `list_tools()` never offers them, so the model cannot call what it cannot
  see. **Off by default** — nothing changes unless you turn it on. Fail-closed: if the
  mode is requested but cannot be guaranteed, the server refuses to start rather than
  running open.
- **`environment:` on each config target**, declaring which environment it is
  (production / staging / lab). Policy rules scope by this value.

### Added — list results now state whether they are complete

Every `[READ]` list tool returns the family envelope instead of a bare array:

    {"items": [...], "returned": 50, "limit": 50, "total": 213,
     "truncated": true, "hint": "Showing 50 of 213. Raise limit or narrow the query..."}

This closes the reported failure where long responses were summarised as "no data
returned": a bare list gives a model no way to tell a complete answer from page one, so
it guessed. `truncated: false` now positively states completeness — including when
`items` is empty, which means "checked, found none", not "the call failed".

- **10 tool(s) converted** across ops, MCP and CLI. Real totals come from suite-api's `pageInfo.totalCount`. Suppressed on purpose where
  it would mislead: with `name_filter` set, `totalCount` counts the *unfiltered*
  collection, so reporting it beside filtered rows would answer a question nobody asked.
  `list_anomalies` returns only flagged VMs, so it reports a total only when the scan
  stopped short — a short list is otherwise not evidence of completeness.

### Changed — migration, read this
- **Approval tiers now actually run.** They shipped in v1.6.0 but the engine only ever
  read `~/.vmware/rules.yaml`, and a fresh install has no such file — so every deny rule,
  maintenance window and approval tier had been inert on every install that never
  hand-authored one. A packaged baseline now loads when you have written no rules of your
  own. Writes at medium risk and above are stamped with their tier in the audit log;
  irreversible work and guest execution against a target declared `production` require a
  named approver via `VMWARE_AUDIT_APPROVED_BY`.
- **`environment:` will become required for writes.** Today a state-changing operation
  against a target that declares none still runs and logs a warning. **The next major
  release refuses it.** Declare it now and that upgrade is a no-op:

      targets:
        prod-vc01:
          host: vc01.corp.local
          environment: production

  Read-only operations are never affected, in this release or the next. Check what applies
  to your targets before upgrading: `vmware-audit policy --operation vm_delete --env <env>`.

### Fixed
- **Policy glob patterns with a leading wildcard silently matched nothing.** A rule written
  `operations: ["*_delete"]` parsed fine, read correctly, and never fired — only a trailing
  `*` was honoured. Now full glob matching, for operations and environments alike.
- Config-path overrides (`VMWARE_<SKILL>_CONFIG`) are honoured when reading `read_only`
  and `environment`, so a setting in a custom config file is no longer silently ignored.

### Notes
- Requires `vmware-policy>=1.8.0`; publish that package first.
- `vmware-audit policy` reports which rules are in force and where they came from —
  including the case where your rules file exists but failed to parse, which previously
  looked identical to "policy is working".

### Added
- **`investigate_alert`** (27 → 28 tools, 21 read / 7 write). Resolves an alert to
  its affected resource in one call: fetches the alert, reads `resourceId`, fetches
  that resource, confirms name and kind, and returns both UUIDs *explicitly
  labelled* plus a ready-to-use handoff naming the exact vmware-monitor tool and
  argument. Replaces the three prompt guardrails the reporter had to hand-write to
  stop a small model swapping the alert UUID for the resource UUID. An unresolvable
  resource degrades to a warning plus explicit nulls rather than losing the alert.
- `references/agent-guardrails.md` — operating this skill with a local/small model.

## v1.7.5 (2026-07-13) — internal dead-code cleanup + family version alignment

### Internal
- Removed an unused `CONFIG_DIR` import (cli) and unused `import os` (doctor).
  No behavior change; MCP tool surface unchanged (27).

## v1.7.4 (2026-07-13) — family version alignment

## v1.7.3 (2026-07-03) — family version alignment

## v1.7.2 (2026-07-02) — anomaly/rightsizing N+1 + complete pagination

### Fixed
- **Per-resource stats N+1.** `list_anomalies` and `list_rightsizing_recommendations`
  issued one `GET /resources/{id}/stats/latest` per VM (up to ~101 sequential
  round-trips). Both now use a single bulk `POST /resources/stats/query`.
- **Silent first-page truncation.** `get_top_consumers` ranked only a single page
  of candidates (so the true top consumer could be missed), and alert/symptom/
  report definition listings applied name filters after one capped page. These now
  paginate the candidate set. Output shape unchanged; the top-N HTTP-414 guard
  (100 ids) is retained with a clear warning to narrow the query.

## v1.7.1 (2026-07-02) — family version alignment

No code changes. Version bump to stay aligned with the v1.7.1 family release
(VMware-AIops + VMware-Monitor large-inventory scale fix — PropertyCollector
batching to stop per-object lazy SOAP round-trips, GitHub issue #31).

## v1.7.0 (2026-06-27) — guided onboarding + teaching auth errors

### Added
- **`vmware-aria init` — interactive first-run setup wizard.** Prompts for host /
  username / password and writes `config.yaml` + `.env` for you. The password is
  stored grep-safe (`b64:`, never plaintext on disk) and `.env` is locked to
  0600, then the connection is verified. Replaces the manual "mkdir + cp
  config.example.yaml + edit YAML + chmod 600" dance.
- `.env.example` added (was missing) documenting the per-target password var.

### Changed
- `doctor` now points to `vmware-aria init` when config/credentials are missing
  (previously suggested a command that did not exist), keeping the manual steps
  as a fallback.
- Authentication and TLS failures now print a teaching message naming the exact
  file and env var to fix (`~/.vmware-aria/.env` password var, `config.yaml`
  username) plus a `verify_ssl: false` hint for self-signed labs.

## v1.6.1 (2026-06-24)

### Added
- **`.env` passwords are auto-obfuscated to a grep-safe `b64:` form** on first
  load and decoded transparently at runtime — plaintext no longer sits in
  `~/.<skill>/.env` for a casual `grep` to find. Values are read/written through
  python-dotenv's own parser, so the stored secret never drifts from the
  configured one (handles quotes, inline comments, trailing whitespace, and a
  password that literally starts with `b64:`). **Obfuscation, not encryption** —
  for real at-rest secrecy, inject the password from a secret manager instead of
  storing `.env`. New regression suite (10 cases) covers dotenv parity, the
  `b64:`-prefixed edge case, idempotency, and 0600 preservation.

## v1.6.0 (2026-06-22) — family alignment + harness trust architecture

No skill code changes. Aligns to the v1.6.0 family release and automatically picks up the
vmware-policy 1.6.0 governance upgrades (token/runaway budget guard, audit accountability fields,
graduated-autonomy risk tiers) on next install.

## v1.5.39 (2026-06-22) — family version alignment

No code changes. Version bump to stay aligned with the v1.5.39 family release
(AIops snapshot-delete async + honest-timeout token-burn fix; Storage datastore-browse timeout fix).

## v1.5.38 (2026-06-12) — backlog finish: pagination bug fix, server split

### Fixed
- **Resource listing was capped at ~500 results.** `list_resources` now follows suite-api pagination
  (page/pageSize loop with totalCount termination), so large environments return all resources, not a
  truncated page. (#7)

### Changed
- Split the oversized MCP server into `mcp_server/tools/*` modules under the 800-line cap
  (behavior-preserving; 27 tools unchanged). (#9)

## v1.5.37 (2026-06-12) — backlog: liveness caching, error-hint completeness

### Fixed
- `is_alive()` is now cached with a short TTL instead of a full HTTP round-trip on every MCP tool call. (#8)
- MCP `_safe_error` passes `ConnectionError` through; the CLI now closes per-command `ConnectionManager`s
  (no token accumulation). (#10)

## v1.5.36 (2026-06-12) — error-translation completeness + parity tests

### Fixed
- **`AriaApiError` now passes through MCP `_safe_error`** — the v1.5.34 teaching hints
  (404 "list the parent collection first", 503 "platform booting") reach agents again.
- **Token acquisition errors are translated** — a wrong password / booting node at connect or
  mid-session refresh now yields a teaching AriaApiError instead of a raw httpx traceback.
- **Non-idempotent POSTs no longer auto-retry on 502/504** (`post()` defaults to `retries=0`);
  only idempotent `/query` reads opt into one retry — prevents duplicate report/alert-def creation.
- CLI catches AriaApiError → one teaching line + exit 1 (no rich traceback).

### Added
- MCP parity regression test (27 tools, 20 read / 7 write) and a spec-conformance AST fix that
  no longer skips the f-string auth endpoints.

## v1.5.35 (2026-06-10) — security hardening: safe errors, tighter audit-file perms

### Fixed
- **MCP tools route errors through `_safe_error()`** — full detail to the server log,
  a sanitized message to the agent (no raw response bodies / host:port leakage).
- **Audit** directory created 0700 and `audit.log` 0600 on creation.

This release aligns the whole family back to a single version (1.5.35); vmware-policy and vmware-pilot return to the shared number after sitting at 1.5.22.

## v1.5.34 (2026-06-09) — teaching errors instead of tracebacks for every API call

Generalizes the v1.5.33 health fix: the 503 crash was one instance of a
systemic problem — every by-id call (`resource get`, `alert get`, `report
get`, capacity/anomaly lookups, alert acknowledge/cancel/delete) raised a raw
`httpx` traceback when given a bad UUID (404) or when the server returned 5xx.

### Fixed
- **All API errors are now actionable**: the connection layer translates every
  non-2xx status and transport failure into an `AriaApiError` carrying the
  status, path, and a remediation hint (e.g. a 404 says "verify the id — list
  the parent collection first"). End users and agents see a clear line instead
  of an httpx stack trace.
- **Lightweight recovery**: transient gateway statuses (502/503/504) and
  transport/timeout errors are retried once before giving up; a 401/403 still
  triggers a single token re-acquisition. 4xx client errors are surfaced
  immediately (not retried). The token re-acquire retry is now covered by the
  same transport-error handling, so a connection drop during re-auth can no
  longer leak a raw error.
- **`is_alive()`**: a node returning 503 while booting is treated as "alive but
  not ready" (the client + token still work), so `connect()` no longer
  needlessly re-authenticates on every call during a cluster restart.
- **`health status`** reads the 503 with no retry back-off (the 503 *is* the
  OFFLINE answer), so it stays fast on an unhealthy platform.

### Tests
- New connection-layer regressions in `test_aria_specific.py`: 404→teaching
  error, 503 retried exactly once, 4xx not retried, transport-error-after-reauth
  wrapped, `is_alive` 503=alive / 401=dead. 82 tests pass; bandit 0 Medium+.

## v1.5.33 (2026-06-09) — health status survives a 503 from an offline node

### Fixed
- **Health**: `vmware-aria health status` no longer aborts with an httpx
  `HTTPStatusError` traceback when `GET /deployment/node/status` returns HTTP
  503. That 503 is the documented "node not ONLINE" signal (the suite-api
  gateway runs on the same node it reports on), so the health check now
  surfaces it as a structured `OFFLINE` result with a remediation hint
  ("platform is starting up … retry") instead of crashing — a health check
  must work precisely when the platform is unhealthy. External user report
  ([#6](https://github.com/vmware-skills/VMware-Aria/issues/6)). Non-503 errors still
  propagate.

### Tests
- `tests/eval/regression/test_aria_spec_shapes.py`: H12 pins the 503→OFFLINE
  shape and asserts non-503 statuses are re-raised.

## v1.5.32 (2026-06-08) — Second-pass spec audit: auth header, Alert model, capacity statKeys

Follow-up to v1.5.31: a full-detail review against official sources found the
response-field layer (untouched by v1.5.31's endpoint fixes) also contained
invented fields, plus an auth-header compatibility bug.

### Fixed
- **Auth**: `Authorization: vRealizeOpsToken <token>` — the previous `OpsToken`
  spelling is only documented in Aria-branded (8.16+) guides and 401s on 8.6.
- **Alerts**: criticality read from `alertLevel`, name from `alertDefinitionName`
  (the previously parsed `alertName`/`criticality`/`resourceName`/`info` fields
  don't exist in the Alert model); triggered symptoms now fetched from
  `GET /alerts/contributingsymptoms`; alert-definition severity derived from
  `states[].severity`; symptom filter param corrected to `resourceKind`.
- **Resources**: `badges[]` array parsing in list_resources/get_resource
  (`badge` singular never existed); Top-N values read from the nested
  `resourceStats[].stat` object; topn candidates capped at 100 (URL length).
- **Capacity**: remaining-capacity percentage exists only at group level
  (`OnlineCapacityAnalytics|capacityRemainingPercentage`); VM rightsizing keys
  have no `demand` segment; anomaly count metric is `System Attributes|total_alarms`.
- **Collector groups**: parse `collectorId` int array + enrich via `GET /collectors`
  (the previously parsed `collectors[]` objects don't exist on CollectorGroup).
- **Reports**: timestamps from `completionTime`; ReportDefinition `subject` is an
  array of strings (old object access raised AttributeError); list limit applied
  client-side (no pageSize param on GET /reports).
- **Robustness**: empty `resourceStatusStates` no longer raises IndexError;
  token release sends no body; create_alert_definition uses doc-verified
  `aggregation: ALL` + `symptomSetOperator: OR`.

### Safety
- MCP `delete_alert_definition` / `delete_report` gained `confirmed=False`
  preview gates (matching acknowledge/cancel).
- Safety test rewritten to assert the real three-layer guard architecture
  (ops audit / MCP confirmed / CLI typer.confirm).

### Tests & docs
- +23 shape regression tests (74 total green); README/SKILL/references synced.

## v1.5.31 (2026-06-08) — API layer rewritten against the official suite-api spec

An external user ran the MCP against a real Aria Operations instance and reported
that roughly half the API calls returned 404. They were right. Every claim was
verified against the official Broadcom/VMware suite-api specification (vROps 8.6
operation index + official sample payloads + VMware's own client code); 12 of
their 14 findings were confirmed, 2 were already spec-correct, and our own audit
found 6 more invented endpoints they hadn't hit yet. Sincere thanks to the reporter.

### Fixed — confirmed user findings (one line per reported bug)
1. `get_resource_metrics`: `statKey` now sent as an array of plain strings (was `[{key: ...}]` objects).
2. `get_resource_metrics`: response parsing now traverses `values[].stat-list.stat[]` (was reading non-existent top-level fields, so results were always empty).
3. `get_resource_metrics`: request field renamed `intervalQuantity` → `intervalQuantifier` per StatQuery model.
4. `get_top_consumers`: now uses real `GET /api/resources/stats/topn` (was POSTing to invented `/resources/query/topn`); resolves resource IDs by kind first since the endpoint has no resourceKind param.
5. `list_alerts`: filtering now goes through `POST /api/alerts/query` (AlertQuery: `activeOnly`, `alertCriticality`, `resource-query`) — `status`/`criticality` were never valid GET params and were silently ignored.
6. `acknowledge_alert`: now `POST /api/alerts?action=takeownership` with `{uuids:[...]}` — the spec has no acknowledge action; takeownership (control state ASSIGNED) is the semantic equivalent and is documented as such.
7. `cancel_alert`: now `POST /api/alerts?action=cancel` with `{uuids:[...]}` (was DELETE `/alerts/{id}`, which doesn't exist).
8. `set_alert_definition_state`: now PUT `/api/alertdefinitions/{id}/enable|disable` (was POST).
10. `generate_report`: correct flat creation body `{id, resourceId, reportDefinitionId, subject:[]}` (was invented `{"reportDefinition":{"id"}}` nesting); a root `resource_id` is now required with a teaching error when missing.
11. `list_reports`: `reportDefinitionId` is not a valid GET param — definition filtering is now client-side.
13. `get_aria_health`: reads the real NodeStatus `status` field, returns ONLINE/OFFLINE + healthy bool (was reporting `clusterVipAddress` — an IP address — as the status; the `services[]` array it also "parsed" doesn't exist).
14. Token handling: `validity` in the acquire response is an epoch-ms expiry timestamp with 6-hour sliding validity — the old code treated it as a duration, scheduling refresh ~56 years out, so sessions idle past 6h died with 401. README's "30 minutes" claim fixed too.

### Not changed — user findings that were already spec-correct
9. `create_alert_definition` keeps the `base-symptom-set` wire key — the Broadcom portal's model page names the property "symptoms", but the live server JSON uses `base-symptom-set` (verified against VMware's own build-tools client and official sample payloads). The invalid `relation: "ANY"` value WAS fixed (→ `SELF`, with `aggregation`/`symptomSetOperator` expressing any-of semantics).
12. `get_report` download URLs keep the `format` param — it is documented (PDF/CSV, default PDF); literals upper-cased to match the doc.

### Fixed — additional invented endpoints found during the audit (would also 404)
- `get_resource_health` / `get_resource_riskbadge`: `/resources/{id}/badge/health|risk` don't exist — badges now read from the `badges[]` array on `GET /resources/{id}`.
- `get_capacity_overview` / `get_remaining_capacity` / `get_time_remaining`: `/resources/{id}/recommendations|remainingcapacity|timeremaining` don't exist — reimplemented on the real `OnlineCapacityAnalytics|*` metrics via `GET /resources/{id}/stats/latest`.
- `list_rightsizing_recommendations`: `/recommendations/rightsizing` doesn't exist (`/api/recommendations` is alert-recommendation text CRUD) — reimplemented on `OnlineCapacityAnalytics|{cpu,mem}|demand|recommendedSize` metrics.
- `list_anomalies`: `/anomalies` and `/resources/{id}/anomalies` don't exist (the UI's anomalous-metrics view is not in the public API) — reimplemented on the `System Attributes|anomaly` metric (per-resource anomaly counts).

### Tests
- New `tests/eval/regression/test_aria_spec_conformance.py`: AST-scans every API call in the codebase and asserts it exists in the official vROps 8.6 operation index (315 operations, stored at `tests/eval/spec/vrops86_operations.json`). Invented endpoints now fail CI instead of 404-ing in production.
- New `tests/eval/regression/test_aria_specific.py`: 13 per-bug regression tests pinning correct request/response shapes with a mocked client.

### Known limitation
- Return shapes of the reimplemented capacity/anomaly/health tools changed (they previously parsed fields that never existed). Capacity analytics metrics need the product's analytics cycle to warm up; values are None until then.

## v1.5.30 (2026-06-07) — Tool description quality (Glama TDQS)

### Improved
- Rewrote MCP tool descriptions flagged by Glama's Tool Description Quality Score review:
  per-parameter semantics (format, defaults, valid values), return-field documentation,
  sibling-tool routing guidance, and behavioral transparency (side effects, audit logging,
  async semantics). Corrected descriptions that overstated or misstated actual behavior.
- No functional changes; descriptions only.

## v1.5.29 (2026-05-29) — Family Version Alignment

No Aria-specific changes since v1.5.28. Bumped for family-wide v1.5.29 alignment.

## v1.5.28 (2026-05-20)

**Fix `subclass() arg 1 must be a class` in goose/old mcp environments** —
v1.5.25–1.5.27 replaced `X | None` with `Optional[X]` but kept
`from __future__ import annotations` at the top of `mcp_server/server.py`.
Under mcp 1.10–1.13 (which Goose and some sandboxes pin), `Tool.from_function`
calls `issubclass(param.annotation, Context)` without resolving forward refs,
so string annotations crash the entire server load. Removed
`from __future__ import annotations` from `mcp_server/server.py` so annotations
are real classes; verified all tools load under mcp 1.10 and 1.14.

Traceback location: `mcp/server/fastmcp/tools/base.py:67`. CLAUDE.md 踩坑 #33
updated. family_smoke.sh Check 4b now installs `mcp==1.10.0` to catch this
regression class.

## v1.5.27 (2026-05-20)

**Loosen Python requirement: now supports Python >= 3.10** — v1.5.25/26 fixed
the PEP 604 root cause in MCP tool signatures (Optional[X] instead of X | None),
but kept `requires-python = ">=3.11"` and a 3.11 hard guard in `mcp_cmd`. Both
relaxed to 3.10 so users on Python 3.10 (e.g. Goose default sandbox, Ubuntu
22.04 system python) can install and run directly without a Python upgrade.

- `pyproject.toml`: `requires-python = ">=3.10"` (was `>=3.11`; VMware-VKS
  was `>=3.12`, now also `>=3.10` for family alignment).
- `<pkg>/cli.py` `mcp_cmd()`: version guard now triggers on `< (3, 10)`.
- Behavior on Python 3.10 matches 3.11/3.12 — the Optional[X] fix from v1.5.25
  is what actually enables this; this release just stops blocking installs.

---

## v1.5.26

**Family-wide MCP server fix — Python 3.10 compatibility (踩坑 #33)** — `vmware-aria mcp`
crashed at decorator time on Python 3.10 with `subclass() arg 1 must be a class`.
Root cause: `mcp_server/server.py` used PEP 604 `X | None` in tool signatures
plus `from __future__ import annotations`; on Python 3.10 + older mcp/pydantic
combos, `typing.get_type_hints()` evaluates `"str | None"` to a
`types.UnionType` instance, which FastMCP/Pydantic then feeds to `issubclass()`.
Reported by a goose user (qwen3.6:27, Python 3.10).

- `mcp_server/server.py`: all `X | None` → `Optional[X]`; ops layer untouched.
- `<pkg>/cli.py` `mcp_cmd()`: hard guard — exits with installation fix command
  if Python < 3.11 (defense in depth, our actual lower bound).
- `pyproject.toml`: `mcp[cli]>=1.10,<2.0` (was `>=1.0`) so uv doesn't pick
  an ancient version that has the same issubclass bug.

**Tooling — family smoke gains MCP schema-build check** — `scripts/family_smoke.sh`
new Check 4b runs `asyncio.run(mcp.list_tools())` per skill, forcing FastMCP to
build Pydantic models for every declared tool. Supports both module-level `mcp`
and `build_server()` factory patterns.

**Docs — CLAUDE.md gains 踩坑 #33 (PEP 604 / Python 3.10) and #34 (CLI/MCP exposure parity).**

---

## v1.5.24 (2026-05-19)

**Family version alignment** — no code changes in this skill. Bumped together
with VMware-AIops and VMware-VKS, which received a pyVmomi 8.x `ManagedObject`
setattr fix (踩坑 #32). `family_smoke.sh` now enforces the no-setattr rule
across all 9 skills.

## v1.5.23 (2026-05-19)

**VCF 9.0 / 9.1 ("VCF Operations") compatibility declared.**

- **docs:** README and `references/capabilities.md` now note that in VCF 9.0+, "VMware Aria Operations" has been rebranded to **VCF Operations**. The suite-api REST endpoints (`/suite-api/api/auth/token/acquire`, `/resources`, `/alerts`, etc.) are unchanged — this skill continues to work against VCF Operations 9.x without code changes.
- **docs:** Added `Official Broadcom References` pointer to [VCF Operations API docs](https://developer.broadcom.com/xapis) and the [VCF Python SDK](https://developer.broadcom.com/sdks).
- **chore:** `.trae/` and `skills-lock.json` added to `.gitignore` (local IDE/tool artifacts).
- **align:** Family v1.5.23 — all 9 skills tracking VCF 9.0 / 9.1 compatibility declaration.

## v1.5.22 (2026-05-08)

**Family alignment** — no source changes in this skill.

- **align:** Tracks v1.5.22 family bump driven by Smithery onboarding for vmware-avi / vmware-harden / vmware-pilot.

## v1.5.21 (2026-05-08)

**Family alignment** — no source changes in this skill.

- **deps:** Bumped `python-multipart` 0.0.26 → 0.0.27 (transitive, fixes GHSA HIGH DoS via unbounded multipart headers).
- **align:** Tracks v1.5.21 family bump driven by vmware-monitor folder_path feature (community PR #11).

## v1.5.20 (2026-05-08)

**Fix:** Added `<!-- mcp-name: io.github.zw008/vmware-aria -->` marker to README.md so MCP Registry ownership validation passes. Without this marker the registry refused publish (HTTP 400, "PyPI package ownership validation failed"), leaving this skill missing from the official registry from v1.3.0 through v1.5.19.

- **registry:** First-time publish of `vmware-aria` to registry.modelcontextprotocol.io.
- **align:** Family bumped 1.5.19 → 1.5.20 in lockstep.

## v1.5.19 (2026-05-06)

**Family alignment** — no source changes in this skill.

- **build:** Bumped `requires-python` from `>=3.10` to `>=3.11` (regression eval uses `tomllib`).
- **smoke:** Family `scripts/family_smoke.sh` adds Check 3b — recursive `--help` on every subcommand to surface broken lazy imports (yjs review 2026-05-06; 踩坑 #27).
- **align:** Tracks v1.5.19 fixes in vmware-nsx (CRITICAL CLI imports), vmware-vks (ApiClient leak), vmware-harden (Twin indexes + LEFT JOIN), vmware-policy (approval gate + singleton lock).

## v1.5.18 (2026-05-02)

**Family alignment + tooling normalization** — no source changes in this skill.

- **dev:** Added `[dependency-groups] dev` block (PEP 735) so `uv sync --group dev` works. Canonical set: `pytest>=8.0,<10.0`, `pytest-cov`, `ruff`.
- **test:** New `tests/eval/regression/test_release_blockers.py` (5 evals) catches the v1.5.x release blockers — missing `mcp_server` in wheel, AST-detected unimported runtime names, Typer app load failure, module import errors. Run via `pytest tests/eval/regression/`.
- **align:** Family version bump to v1.5.18.

## v1.5.17 (2026-05-01)

**Family alignment** — no source changes in this skill.

This release tracks vmware-pilot v1.5.17 (new `investigate_alert` template + `review_workflow` MCP tool + `parallel_group` step type) and vmware-policy v1.5.17 (L5 pattern matcher integrated into `@vmware_tool`). Both work with the existing skill MCP surface unchanged.

- **align:** Family version bump to v1.5.17.

## v1.5.16 (2026-04-30)

**Enterprise Harness Engineering alignment** — adapted from the Linkloud × addxai framework articles ([part 1](https://mp.weixin.qq.com/s/hz4W7ILHJ1yz_pG0Z1xP-A), [part 2](https://mp.weixin.qq.com/s/F3qYbyB3S8oIqx-Y4BrWNQ)).

- **docs:** New `references/investigation-protocol.md` — causal-chain root cause analysis protocol with 4 completeness criteria, shared with monitor/aiops. Aria is the primary L1/L2 metrics data source.
- **docs:** Added Broadcom/VMware brand disclaimer to `references/setup-guide.md` Security Notes (clears Snyk E005 brand-misuse flag on next clawhub Rescan).
- **docs:** "Automation Level Reference" section in `references/capabilities.md` — clarifies that aria is heavily L1/L2 (21 read / 6 write).
- **docs:** Common Workflows enriched with contention-vs-consumption judgment and investigation-protocol cross-reference.
- **align:** Family version bump to v1.5.16.

## v1.5.15 (2026-04-29)

**UX improvements from real user feedback**

- **feat:** New top-level CLI subcommand `vmware-aria mcp` starts the MCP server. Single command after `uv tool install vmware-aria` — no more `uvx --from`, no PyPI re-resolve, no TLS-proxy issues.
- **feat:** Default `verify_ssl: true` on new targets (already True in code). Aria Operations with default self-signed certs requires explicit `verify_ssl: false` in `config.yaml`.
- **docs:** README, SKILL.md, setup-guide.md, and `examples/mcp-configs/*.json` switched to `command: "vmware-aria"`, `args: ["mcp"]`. uvx form moved to fallback with TLS-proxy troubleshooting note.
- **compat:** Legacy `vmware-aria-mcp` console script kept — existing user configs continue to work.

## v1.5.14 (2026-04-21)

- Align with VMware skill family v1.5.14 (code review follow-up fixes by @yjs-2026)

## v1.5.13 (2026-04-21)

- Align with VMware skill family v1.5.13 (code review bug fixes)

## v1.5.12 (2026-04-17)

- Align with VMware skill family v1.5.12 (security & bug fixes from code review by @yjs-2026)

## v1.5.11 (2026-04-17)

- Align with VMware skill family v1.5.11 (AVI 22.x fixes from @timwangbc)

## v1.5.10 (2026-04-16)

- Security: bump python-multipart 0.0.22→0.0.26 (DoS via large multipart preamble/epilogue)
- Align with VMware skill family v1.5.10

## v1.5.8 (2026-04-15)

- Fix: MCP destructive tools `acknowledge_alert` and `cancel_alert` bypassed confirmation gates in MCP mode (CLI used interactive `double_confirm` which cannot run via stdio). Added `confirmed: bool = False` parameter with preview-by-default response; callers must pass `confirmed=True` to actually execute.
- Fix: SSL warning suppression scope — replaced `warnings.filterwarnings()` with class-targeted `urllib3.disable_warnings(InsecureRequestWarning)`.
- Align with VMware skill family v1.5.8

## v1.5.7 (2026-04-15)

- Align with VMware skill family v1.5.7 (Pilot `__from_step_N__` fix + VKS SSL/timeout fix)

## v1.5.6 (2026-04-15)

- Align with VMware skill family v1.5.6 (AVI bugfixes + packaging hotfix)

## v1.5.5 (2026-04-15)

- Align with VMware skill family v1.5.5

## v1.5.4 (2026-04-14)

- Security: bump pytest 9.0.2→9.0.3 (CVE-2025-71176, insecure tmpdir handling)

## v1.5.0 (2026-04-12)

### Anthropic Best Practices Integration

- **[READ]/[WRITE] tool prefixes**: All MCP tool descriptions now start with [READ] or [WRITE] to clearly indicate operation type
- **Read/write split counts**: SKILL.md MCP Tools section header shows exact read vs write tool counts
- **Negative routing**: Description frontmatter includes "Do NOT use when..." clause to prevent misrouting
- **Broadcom author attestation**: README.md, README-CN.md, and pyproject.toml include VMware by Broadcom author identity (zhouwei008@gmail.com) to resolve Snyk E005 brand warnings

### Aria-specific

- **Documentation fix**: capabilities.md corrected — create_alert_definition is supported (was incorrectly listed as "Not supported, UI required")

## v1.4.9 (2026-04-11)

- Fix: require explicit VMware/vSphere context in skill routing triggers (prevent false triggers on generic "clone", "deploy", "alarms" etc.)
- Fix: clarify vmware-policy compatibility field (Python transitive dep, not a required standalone binary)

## v1.4.8 (2026-04-09)

- Security: bump cryptography 46.0.6→46.0.7 (CVE-2026-39892, buffer overflow)
- Security: bump urllib3 2.3.0→2.6.3 (multiple CVEs) [VMware-VKS]
- Security: bump requests 2.32.5→2.33.0 (medium CVE) [VMware-VKS]

## v1.4.7 (2026-04-08)

- Fix: align openclaw metadata with actual runtime requirements
- Fix: standardize audit log path to ~/.vmware/audit.db across all docs
- Fix: update credential env var docs to correct VMWARE_<TARGET>_PASSWORD convention
- Fix: declare .env config and vmware-policy optional dependency in metadata

# Release Notes

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- Released 2.5.0: removed --yes/-y confirmation bypasses from six protected CLI write commands.
- Non-TTY execution refuses protected writes; interactive confirmation and existing dry-run previews remain.
- Source, installed-package and family checks passed. This does not add new Aria API capabilities or backend compatibility claims.

### 中文

- 发布 2.5.0：移除六条受保护 CLI 写命令的 --yes/-y 确认旁路。
- 无终端交互时拒绝受保护写操作，保留交互确认与已有 dry-run 预览。
- 源码、安装包和家族检查通过；本次不新增 Aria API 能力，也不扩大后端兼容性声明。
<!-- weekly-highlights:2026-12-07:end -->

## v1.4.5 — 2026-04-03

- **Security**: bump pygments 2.19.2 → 2.20.0 (fix ReDoS CVE in GUID matching regex)
- **Infrastructure**: add uv.lock for reproducible builds and Dependabot security tracking


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.4.0 — 2026-03-29

### Architecture: Unified Audit & Policy

- **vmware-policy integration**: All MCP tools now wrapped with `@vmware_tool` decorator
- **Unified audit logging**: Operations logged to `~/.vmware/audit.db` (SQLite WAL), replacing per-skill JSON Lines logs
- **Policy enforcement**: `check_allowed()` with rules.yaml, maintenance windows, risk-level gating
- **Sanitize consolidation**: Replaced local `_sanitize()` with shared `vmware_policy.sanitize()`
- **Risk classification**: Each tool tagged with risk_level (low/medium/high) for confirmation gating
- **Agent detection**: Audit logs identify calling agent (Claude/Codex/local)
- **New family members**: vmware-policy (audit/policy infrastructure) + vmware-pilot (workflow orchestration)


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.3.1 (2026-03-27)

### Documentation

- Updated README.md and README-CN.md companion skills table: expanded to full 6-skill family with tool counts and install commands, added vmware-nsx-security entry


## v1.4.6 — 2026-04-06

- fix: remove suspicious content from SKILL.md for ClawHub clean scan

---

## v1.3.0 (2026-03-27)

Initial release of `vmware-aria` — VMware Aria Operations AI monitoring skill.

### Features

**Resource Monitoring (5 tools)**
- `list_resources` — List VMs, hosts, clusters, datastores by resource kind with health badge
- `get_resource` — Full resource details including health, risk, and efficiency badge scores
- `get_resource_metrics` — Time-series metric stats with configurable window and rollup type
- `get_resource_health` — Health badge score (0–100) with color and description
- `get_top_consumers` — Rank VMs or hosts by CPU, memory, disk, or network usage

**Alert Management (5 tools)**
- `list_alerts` — Active or all alerts with criticality and resource scope filtering
- `get_alert` — Full alert details: symptom list, recommendations, timeline
- `acknowledge_alert` — Mark alert as acknowledged (write, audit-logged)
- `cancel_alert` — Dismiss an active alert (write, audit-logged)
- `list_alert_definitions` — Browse alert definition templates

**Capacity Planning (4 tools)**
- `get_capacity_overview` — Cluster capacity recommendations
- `get_remaining_capacity` — Remaining CPU, memory, disk headroom
- `get_time_remaining` — Days until capacity dimensions are exhausted
- `list_rightsizing_recommendations` — Over/under-provisioned VM recommendations

**Anomaly Detection (2 tools)**
- `list_anomalies` — ML-detected metric anomalies, per-resource or global
- `get_resource_riskbadge` — Risk score with contributing causes

**Platform Health (2 tools)**
- `get_aria_health` — All Aria internal service states
- `list_collector_groups` — Remote collector agent status

### Authentication
- OpsToken authentication: `POST /suite-api/api/auth/token/acquire`
- Auto-refresh: token refreshed 60s before 30-minute expiry
- Supports LOCAL, LDAP, and AD authentication sources

### Security
- Passwords loaded from env vars / `.env` file only
- All API text sanitized (control chars stripped, 500-char max)
- Write operations (acknowledge/cancel) audit-logged to `~/.vmware-aria/audit.log`

### CLI
- Full CLI with 5 command groups: `resource`, `alert`, `capacity`, `anomaly`, `health`
- `vmware-aria doctor` — pre-flight diagnostics for config, network, auth, MCP import
- Rich table output for list commands, JSON output for detail commands

### Compatibility
- Python 3.10+
- Aria Operations 8.x (vRealize Operations 8.x)
- Suite API v2 (`/suite-api/api/`)
