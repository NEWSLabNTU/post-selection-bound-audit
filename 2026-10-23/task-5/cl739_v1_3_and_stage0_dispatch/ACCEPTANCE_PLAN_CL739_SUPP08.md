# ACCEPTANCE_PLAN_CL739 补充 08（CL739 r2 补充 08 r2，49dc3ab5…）

运行前写定，摘要记于 `records/acceptance_plan_digest_r6.txt`。依据：补充 08 r2 第 1、2 节；07 草稿 v0.17（f33459d6…）第 3 节第 1、7、9 项；`driver_planted.py` 第 377–398 行（r3，c2 对照）。

- 代码：新树 `v1_3_r4/code/`（由 r3 复制）。改 `cl162/run_planted.py`（b330a086 → 90c965f6：07 阶段移到 `DONE.json`、`MANIFEST.json` 与计时文件写完之后，`section3_phase` 函数；解锁新键 `addendum07_sha256` 与包内副本 `inputs/addendum07_bound.md` 核对；`--s07-timeout-s`，默认 3600 s；`--test-inject s07:…` 只对合成表）；改 `cl162/supp07.py`（95452607 → 2e7905a7：去掉 07 摘要常数；丢掉个数的分母；第 7 项尺度全 0 写 undefined）；新增 `inputs/addendum07_bound.md`（ece1c6bb…，**测试值**，冻结时换成冻结版 07 的确切字节）与 `tests/test_cl739_supp08.py`（e1a76899…）。驱动不改。
- 运行：`python -B -m unittest -v tests.test_cl739_supp08 tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne`（本机与 241）。

| # | 性质 | 测试 | 期望与来源 | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 1a | 05 的全部输出（含 `DONE.json`、`MANIFEST.json`）与 r2 逐字节相同，且先于 07 阶段写出；07 状态记录（读数文件本身，最后以原子改名写出）能判完成 / 失败 / 缺失 | `P27Order` 两项 | 两项策略：r2 的每个文件在 r4 里逐字节相同，r4 只多读数文件；标准错误里 `done` 在 `section 3 start` 之前，`DONE.json`、`MANIFEST.json` 的 mtime 不晚于读数文件；读数 `status` = complete（补充 08 第 1 节第 1 条；07 v0.17 第 3 节第 9 项） | 正常运行 | 把 `DONE.json` 的 mtime 改到读数之后、或标准错误次序颠倒：检查判为不合 |
| 1b | 07 阶段以任何方式结束都不使驱动记工程失败、重跑或停链，也不改 05 输出 | `P28Injections` | 载入失败、计算失败、写出失败、写到一半、超时（限 2 s）五种：rc 0，05 输出与正常运行逐字节相同，读数 `status` = failed、`failed_stage` 分别为 load / compute / write / write / timeout；内存不足（标准错误写“out of memory”后进程被杀）：读数文件缺失，05 输出相同；六种情形下驱动 `finish` 都判 `complete`、不停链、只有一次尝试（`driver_planted.py:383–398`） | 六种注入 | 同一份 oom 输出去掉 `DONE.json`：驱动停链（`Stop('oom')`） |
| 1c | 驱动下 07 阶段中途 SIGKILL：组记完成、不重跑、不停链 | `P29KillUnderDriver` | `Driver.run_groups` 跑 P_del 恒等组并注入 `s07:sleep`；`DONE.json` 已写、07 阶段开始后杀进程：`STATUS.outcome` = complete，尝试 1 次，无 `Stop`，进度行 `END … complete`，读数文件缺失 | 一次杀进程 | （同一判定：若驱动重跑或停链，检查为假） |
| 2 | 丢掉的个数相对全体计：分母是评估窗口的全部相邻窗口对、全部录制、全部车日，由代码读出 | `P30Denominators` | `recordings_total` = 录制数、`vehicle_days_total` = 车日数、`adjacent_pairs_all` = 全部相邻对；丢掉 = 全体 − 保留（07 v0.17 第 3 节第 1 项） | 夹具 | r3 的分母（只数有合格相邻窗口对的录制）少数的个数恰为没有合格相邻对的录制数（> 0） |
| 3 | 07 摘要来自解锁（真实表）或包内副本（合成表，写明测试值）；解锁缺这一项或不符时在读任何标签之前拒绝 | `P31Addendum07` 两项（另含继承的 P01 五项，用带新键的解锁） | 缺：`Refused('unlock lacks addendum07_sha256')`，数组已删也同样拒绝、不建输出目录；不符：`Refused`；相符：rc 0，读数记录解锁值、`binding` 以 “CL739 unlock” 开头；合成表：`binding` 写明测试值（补充 08 第 1 节第 3 条） | 相符 | 缺、不符 |
| 4 | 第 7 项尺度处处为 0 时写 undefined、不报数 | `P32ZeroScale` | 三个系统与三系统平均都是 `undefined`（07 v0.17 第 3 节第 7 项） | 全零表 | — |
| 5 | 补充 07 的 P20–P26 与 P03 照旧 | `tests.test_cl739_supp07`、`tests.test_cl739_r2.P03FamilyOne` | 同 `ACCEPTANCE_PLAN_CL739_SUPP07.md` | 同 | 同 |

- 说明：`tests/test_cl739_r2.py` 的 P11（解锁逐字段）与 P01 用的是没有 `addendum07_sha256` 的解锁，r4 下会被拒绝——这是新格式的预期，不在本补充要跑的范围；新格式的逐项拒绝由 P31 检。
