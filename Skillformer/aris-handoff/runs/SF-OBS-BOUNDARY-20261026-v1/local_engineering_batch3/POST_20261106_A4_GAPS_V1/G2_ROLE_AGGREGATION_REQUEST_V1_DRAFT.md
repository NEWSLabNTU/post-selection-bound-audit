# G2 D0/V0 角色根汇总请求草案

**DRAFT。D0、V0 各为一个独立的第 3 级动作。** 目标为本线工作根下 `a4_roles_d0_20261106_v1/D0` 与 `a4_roles_v0_20261106_v1/V0`。每次仅用一条获批的 A4 runner 命令，在该动作独有的根内落地固定 SHA 的 ledger/回执/控制/模块元数据，再调用原 `formal_extraction_finalizer_v2.py`。根必须不存在，失败现场保留。只在同一文件系统创建硬链接，源文件的 inode、设备、size、mtime 与回执核对。finalizer 只读取批准的 D0/V0 父 manifest 和排除元数据，数组只核文件身份与硬链接。输入的 `parents.csv` 是现有共享角色控制，保持原 SHA。

| 角色 | 预期父日志 / 条数 | JSON 请求 | 计划 | 单独批准模板 |
|---|---:|---|---|---|
| D0 | 174 / 60,830 | [请求](AGGREGATE_DRAFT_V1/D0/FINALIZER_REQUEST_V2_DRAFT.json) | [plan](AGGREGATE_DRAFT_V1/D0/AGGREGATE_PLAN_V1_DRAFT.json) | [批准模板](AGGREGATE_DRAFT_V1/D0/AGGREGATE_APPROVAL_TEMPLATE_V1.json) |
| V0 | 133 / 78,437 | [请求](AGGREGATE_DRAFT_V1/V0/FINALIZER_REQUEST_V2_DRAFT.json) | [plan](AGGREGATE_DRAFT_V1/V0/AGGREGATE_PLAN_V1_DRAFT.json) | [批准模板](AGGREGATE_DRAFT_V1/V0/AGGREGATE_APPROVAL_TEMPLATE_V1.json) |

原账本 D0 rev348、V0 rev270 的前驱和回执路径为 Windows 绝对路径。直接上传原账本会被 Linux finalizer 拒绝。投影保留完整连续链，重写 predecessor/terminal/retry 元数据引用为对应的 Linux `metadata/` 路径，逐版本重新计算 SHA。历史 ledger、回执和原 SHA 留存，投影索引逐文件列出对应关系。证据文件本身按原字节携带。每包另含固定 SHA 的原 finalizer 及三个依赖、父日志 CSV、scope、finalizer request。scope SHA 和本地准备时的 policy SHA 用作 aggregate provenance。真实动作的授权来自另外的精确 plan/审批/门禁，写入范围只覆盖这两个待独立批准的目录。索引见 [D0](AGGREGATE_DRAFT_V1/D0/PROJECTION_INDEX_AND_STORAGE_V1.json) 与 [V0](AGGREGATE_DRAFT_V1/V0/PROJECTION_INDEX_AND_STORAGE_V1.json)。

| 角色 | 源数组字节 | 新硬链接目录项（含排除元数据） | 预计新 inode | 元数据逻辑字节 | 预计新增磁盘块字节 |
|---|---:|---:|---:|---:|---:|
| D0 | 10,414,938,992 | 2,958 | 892 | 28,636,735 | 33,509,376 |
| V0 | 13,429,314,280 | 2,261 | 695 | 17,655,024 | 21,422,080 |

硬链接复用既有数组和排除文件 inode，额外占用主要来自元数据、目录和日志。表按 4 KiB 块、目录项及 finalizer 附件估算，具体分配由服务器文件系统决定。两个 XZ 本地包分别为 477,600 和 371,016 B。用合成限额渲染的 SSH stdin 分别为 712,143 和 557,691 B。包在内存有界解压，落地文件逐项回读 SHA。实际动作秒数和回传上限待用户逐项定。源设备身份由 finalizer 核对，真实空间和 inode 余量需在获批范围内另行确认。

## 汇总验收与回填

runner 每个角色回传 inputs、targets、finalization receipt、summary 四个 JSON。两份 manifest 按原始字节比对预计清单并重算 SHA，receipt 和 summary 必须引用同一 SHA、完整父日志覆盖、角色和记录数。close 后重新验收本地回传字节，record-result 的 `role_store` 保留每个角色的精确根和 inputs/targets SHA。D0 和 V0 分别 PASS 后才可形成一组最终四 SHA。

1. 将这组四 SHA 填入 G1 两阶段 plan 的 `data_scope`。第二阶段沿用第一阶段原字节承诺，禁止混用候选和已汇总清单。
2. A4 `training_request.json` 的 `data_artifacts` 指向相同的角色根和四 SHA，保留完整父日志列表。A4 gate 核对已登记 PASS 的角色存储，worker 再以 plan SHA 和文件校验锁定这组绑定。
3. 正式 S6 请求绑定同一四 SHA、同一生产训练模块和 native 源码。以 A4 provenance 的 `data_sha256` 逐项复核。正式 S6 与 codec-1 复用仍须按原程序批准。

当前两份 plan 和批准模板均为本地草案。用户批准时须绑定各自最新 plan、此请求的确切字节、Claude 回复、时钟、VPN、hold、K 互斥和共存证据。若预计与实际清单字节有差异，先登记实际失败，保留现场交用户。
