# D0/V0 与 A 输入全量提取设计草案 v5（090 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / LOCAL_REPAIR_PENDING_CLAUDE_REVIEW`。

本稿保留 v4（`FULL_EXTRACTION_DESIGN_DRAFT_POST089_V4_20261031.md`，SHA-256 `010c22308848f61b145527017f24752839cdb7487a6284f5eb598c818915f5ce`）的资源公式、四城市候选、阈值、读取白名单、标定顺序和另一主线隔离规则。这里只替换 v4 第 2、3、5、7 节的工程绑定方式，以落实 Claude 复审 090；复审回复 SHA-256 为 `005c3e6969e7b4c190329b753f000e9b366c7bfc2cff332629f248be85998c11`。

本稿不包含服务器命令或可执行请求，不授权 stat、地图复查、提取、loader、真实/mini 数据读取、安装、GPU、模型或科学分析。

## 1. 冻结角色表成为所有入口的前置门禁

通用 stat v3 和地图复查 v4 的请求必须同时 pin 冻结 `parents.csv` 的绝对路径与 SHA-256。两者先完整读取并核对该 CSV，再接触任何请求中的 DB 身份：

- stat：每个父日志的 `role/archive/city/db_shards` 必须与冻结行完全一致，只接受 D0/V0/A，拒绝 B 和表外父日志；
- 地图复查：冻结角色必须是 D0，且 archive、城市到 nuPlan location 的固定映射、分片数必须一致；A、V0、B 和表外父日志均拒绝；
- 这些核对失败时不调用 SQLite，不读取 ego timeline；原有地图阈值、50 个样本、负对照和 SQL/GPKG 白名单不变。

两个工具新增共同的 `formal_frozen_parents_v1.py` 严格 CSV 读取器。将来部署必须把这个依赖与工具一同 pin、复审和上传；当前没有上传授权。

## 2. 父级回执 pin 证据文件而非自述 SHA

父级回执 v2 的 spec 改为 pin stat report 和 map report 的路径及 SHA，而不是只保存两个 SHA 字符串。回执逐项验证：

1. supervisor v4 回执只按文件 SHA 验证完整字节，再解析 JSON；不要求 canonical，因为真实 writer 固定使用 `sort_keys=True, indent=2`；
2. stat report 必须是 v3、读取范围标志为 metadata-only，并唯一包含当前父日志；分片 size 总和必须等于 `shard_bytes`；
3. map report 必须是 v4、`aligned_by_precommitted_rule=true`；其城市必须与 stat 父日志相同；
4. stat 中同 location/version 的地图 size 与 map report 的地图 size 都必须等于 `map_bytes`；
5. 两份报告绑定的 `parents.csv` SHA 必须等于提取 control 中的冻结 parents SHA。

回执仍不打开数值数组；manifest 的内容 SHA 留给 loader 复核。exclusions 额外记录 inode、device、size、mtime 和 SHA，供可恢复 finalizer 使用。

## 3. 账本、显式重跑和 SHA 链

账本 v2 每个父日志保存 `attempt_history` 与至多一个 `active_attempt`：

- 第一次仍为 `NOT_STARTED → RUNNING → ENGINEERING_ACCEPTED/FAILED_PRESERVED`；
- `FAILED_PRESERVED → RUNNING` 只在新 transition pin 一份 canonical 用户批准记录时允许；批准记录必须绑定上一 attempt、新 attempt、parent/role、request SHA、policy SHA、用户决定引用和时间；
- 新 attempt ID 不得复用；失败 attempt 和失败记录原样留在 history，不覆盖；ENGINEERING_ACCEPTED 仍不可重跑；
- 每个新账本文件同时记录前一文件的绝对路径和 `previous_ledger_sha256`。任何 transition/finalizer 都从当前文件逐级验证到 revision 0：SHA、连续 revision、冻结绑定和父日志集合均不得改变。

## 4. 全角色 finalizer 与仅标定聚合分离

finalizer v2 自行读取 request pin 的 `parents.csv`：

- `FULL_ROLE_LOADER_AUTHORIZATION`：ledger 父日志集合必须精确等于冻结 CSV 中该角色的全部父日志，才允许生成 loader v6 所需的 summary/manifests 和数值硬链接；
- `CALIBRATION_PARTIAL_PLANNING_ONLY`：必须是严格子集，只生成父级回执清单、标定报告和 finalization receipt；不生成 summary、inputs/targets manifest、数值链接，因此结构上不能通过 loader 的完成门禁；
- 两种模式都要求所有 ledger 项为 ENGINEERING_ACCEPTED，并验证完整账本 SHA 链。

失败 pending 保留时，源文件可能已有多个硬链接。新 request 产生新的唯一 pending 名；finalizer 不再以 `st_nlink==1` 拒绝源。数值源用 receipt/manifest 绑定的 SHA provenance 加 inode/device/size/mtime 核对且不打开数组；exclusions 以 inode/device/size/mtime 加实际 SHA 重算核对。旧 pending 不删除、不覆盖，新 request 可独立重来。

## 5. 测试与后续门槛

本地合成测试必须覆盖冻结表负向角色、archive、城市、分片数、表外父日志；真实 indent=2 supervisor 格式；stat/map 证据错配；全角色完整性；标定子集无 loader 产物；审批 pin 的失败重跑与历史保留；前序 ledger SHA 被篡改；保留旧 pending 后以新 request 成功重来。

首个 D0 已回读的 `supervisor_receipt.json` 只作为 JSON 格式回归，不读取数组。所有本地测试和本稿仍须 Claude cross-family 复审；复审 PASS 之前，不生成或执行任何服务器请求。
