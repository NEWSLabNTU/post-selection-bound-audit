# run03 角色冻结审阅包

状态：**REVIEW_INDEX_ONLY / NOT_FROZEN / NO_EXECUTION_AUTHORIZATION**。整理：2026-10-28T22:25:54.6292441+08:00。

这是按用户要求，用本项目已有清单、登记哈希和审计文档形成的**审阅索引包**。原清单和账本留在原处，不复制、不重读CSV内容、不重新哈希CSV或排除账本，也不改原allocation。包中附完整SHA及来源区分；**不是本轮内容/哈希一致性复验，也不是角色冻结验收**。本轮仅对项目文档计算哈希，没有访问原项目、fixture、数据库或服务器。

## 1. 供审阅的冻结对象

角色冻结对象仅为父日志和vehicle-day的角色及相应排除依据；不包括正式位姿有效记录，不包括模型/统计/G1最终签署，不开放B。

- [父日志清单 parents.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv)
- [vehicle-day清单 vehicle_days.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/vehicle_days.csv)
- [新版排除账本 history_exposure_20261028_183320.json](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure_20261028_183320.json)
- [原run03 allocation.json](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/allocation.json)，含当前roles、A1派生关系及原始登记哈希；下文单列其遗留字段。
- [A1用户决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_183320.json)：整天移出13个vehicle-day、46个父日志，其他角色不变；此前决定不是冻结授权。

| 角色 | 父日志 | vehicle-day | 暂定窗口（仅背景） |
| --- | ---: | ---: | ---: |
| D0 | 174 | 41 | 60,565 |
| V0 | 133 | 36 | 78,141 |
| A | 45 | 14 | 17,245 |
| B | 91 | 26 | 36,565 |

计数转录自allocation.roles，非本轮CSV重算。活动四角色合计443父日志、117个vehicle-day。B为91，未触发少于80的test后备。窗口来自lidar时间戳代理，须在未来获批正式提取时按真实位姿/有效性规则重建；records附件不作为本次正式窗口冻结对象。

## 2. 已登记的清单和账本SHA-256

以下SHA来自既有allocation登记，**本轮未重新核验对应文件字节**；后续实际冻结前，若需当前字节一致性核对，须在相应新授权下完成，不能把本包当已完成该步骤。

| 文件 | 已登记 SHA-256 | 用途 |
| --- | --- | --- |
| [parents.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv) | `ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca` | 拟冻结的角色清单／排除依据 |
| [vehicle_days.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/vehicle_days.csv) | `5432185a9f8563fa32a5d5cd77978df319327a890e29655830041312ca49a0ef` | 拟冻结的角色清单／排除依据 |
| [records_D0.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/records_D0.csv) | `191d3f60247b4cd1f7efbdebbeea5c6b155e769947a22d53138bb32520015b23` | 仅暂定记录附件，不纳入本次角色冻结对象 |
| [records_V0.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/records_V0.csv) | `d93a79eb15d2f1ad5781d58d8eb3adffd8ae6e1e158cd063b7d902e733c547f8` | 仅暂定记录附件，不纳入本次角色冻结对象 |
| [records_A.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/records_A.csv) | `3faf6aac9c3eb3c321b90936098a13192e081aca2c654ab589c5adef1dce23a5` | 仅暂定记录附件，不纳入本次角色冻结对象 |
| [records_B.csv](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/records_B.csv) | `75dacd3da46ab6a5042776672284ea772cbfe557ab3111ff12429b7188fd4104` | 仅暂定记录附件，不纳入本次角色冻结对象 |
| [history_exposure_20261028_183320.json](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/history_exposure_20261028_183320.json) | `14e3a7bdcc9f5ccbe8dc696818dbfab1d8b96d4d410033bed479882d0d1748f1` | 拟冻结的角色清单／排除依据 |

当前排除账本SHA取自 `derived_from.history_exposure_sha256`，不是旧 `inputs.history_exposure_sha256`。其他证据文档及其全部完整SHA见 [PACKAGE_MANIFEST.json](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/role_freeze_package_run03_20261028_222158/PACKAGE_MANIFEST.json) 和 [SOURCE_HASHES.sha256](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/role_freeze_package_run03_20261028_222158/SOURCE_HASHES.sha256)。它们逐项区分“已有登记值”与“本轮文档哈希”。

## 3. 审计局限：作为用户审阅内容保留

### A6：已决定披露，当前不追查

已核实的捕获事实：**fixture没有出现任何B父日志的日志名；结构性指标上下文中的日志正好是100个已排除panel父日志。** 不将这写成“99个编号归属已证明”或“B历史结果未观察已证明”。99个未映射编号仍对全部606候选父日志产生该U；B91个保持E1+U，不删标记、不改分级。

用户已选择方案6.2第三种做法，**现在不追查；未来冻结评审或论文审稿需要更强证据时，可凭用户新决定重启最小读取草案**。见 [A6决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/AMENDMENT_DECISION_20261028_214412_A6_disclosure.json)。接受A6不自动消除其他缺口或批准冻结。

### A7：范围偏离已披露，现在不修复

run02读过内嵌.git内容，与事前范围不符；run01 H1已有清单也记录25项、4,408,032 B，H1b清单未发现该类条目。用户接受披露、现在不修复，未来重跑再做v3；这不追溯改变原偏离性质。原始输出不改，不因角色包准备启动修复或重跑。

证据：[run02范围偏离](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/SCOPE_DEVIATION_H1_NESTED_GIT_20261028_204814.json)；[run01补充披露](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/RUN01_NESTED_GIT_DISCLOSURE_20261028_212000.json)。

### 解析和覆盖缺口

主根8个解析失败/未检查结果文件、R2各1个；每根两类清单相同，不能重复加总成18个不同文件。主根包括内嵌.git的index/idx/pack及5个TensorBoard事件文件，R2为1个事件文件；完整文件名见 [报告第6节](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/AUDIT_REPORT_20261028_214412_A6_decided.md:98)。另有主根51、R2 7项外部路径未覆盖，本轮不追读。

这些按run02合同只报告、不作为相应读取步门槛，但整体审计仍为**不完整**。工具某些audit_complete=true不等于合同整体完整；不能由包内哈希抹去未解析/未覆盖范围。

旧资产继续排除确认性用途，实际新codec/统计仍须D0训练、V0选择/核验；继承设计与另一台机器来源证据不足的局限保留。H2c-0经用户决定修订的原FAIL、方法偏离和实际读盘量亦见完整审计报告；不是本轮重新读取。

## 4. 原allocation的旧字段：不作为当前验收

原文保持不变，避免改写历史。以下字段与当前roles/derived_from处于不同历史阶段，必须随包披露：

| 字段 | 本包采用方式 |
| --- | --- |
| `registered_expected_vs_actual.actual_parents / shares_of_reservoir` | 保留旧run02的195/63/98及旧比例；本包当前计数只引用roles字段174/133/45/91 |
| `checks.B_parents` | 仍为98；roles.B.parents为91。91≥80可由已记录数字判断，但本轮没有重跑门槛检查 |
| `city_plan` | 保留初始94个储备池vehicle-day目标；当前roles的D0/A/B天数合计81 |
| `history_caveat.allocated_*` | 保留旧run02分入的20个mini父日志（含B两条）；这些所涉天已按A1移出，不能当run03当前角色清单 |
| `inputs.history_exposure_sha256` | 旧输入账本05bc6c68…；当前排除依据应为derived_from的14e3a7bd… |
| `generator / guards / checks.records_unique / coverage` | 是历史生成/检查声明，不是本轮重验；保留原文，不倒填新的PASS |

当前角色概述以 `roles` 和 `derived_from` 为依据；原CSV仍以登记哈希定位。**这份解释不是重新证明互斥、唯一性或文件未变化。** 是否需要把遗留描述整理成独立的当前绑定记录，应在真正冻结前明确；本轮不修原JSON、不重新分配、不重跑校验。

## 5. 与A8、资源规则及本次审阅的边界

- [A8草案](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/g1/A8_DECISION_DRAFT_20261028_221102.md)的文档复审046为PASS（同家族provisional），仍等用户最终决定；它不是本角色包的冻结验收。
- 新资源规则只记录：共享单卡；总GPU小时无上限；每任务时限、每批批准、每次服务器操作批准均保留；标定后确认全网格天数。1,024 MiB空闲阈值仍待确认，地址/用户名/数据路径待用户提供。原私钥只本机连接时使用，不写入本包或任何记录。
- 本包供你审阅角色对象、账本、局限及已有哈希；**本轮不征作已签署的角色冻结记录**。没有把任何preregistration项设为FROZEN，没有创建freeze_record，没有开放B，没有运行校验器或实验。

## 6. 包内文件

- README.md：本说明和局限汇总。
- PACKAGE_MANIFEST.json：所有引用文件完整SHA、来源、核验边界、角色状态。
- SOURCE_HASHES.sha256：引用文件SHA的机器可读索引；其中CSV/账本为转录值，不是本轮核验结果。
- PACKAGE_FILES.sha256：本轮新建包文件的哈希；该索引不自哈希，避免自引用。
