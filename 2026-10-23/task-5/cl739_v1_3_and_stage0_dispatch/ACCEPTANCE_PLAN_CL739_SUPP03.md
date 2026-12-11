# ACCEPTANCE_PLAN_CL739 补充 03（随 CL739 r2 补充 05，2f1dfa29…）

在运行前写定，摘要记于 `records/acceptance_plan_digest_r4.txt`（首行时刻由时钟记）。已有计划与输出不改。

- 代码：新目录 `v1_3_r2/code/`（由 `v1_3/code/` 复制；已交付的 `v1_3/` 与 `V1_3_PACKAGE_CL739_candidate.tar` 不改）。只改 `cl162/run_planted.py`（eccbdbde → 4284b00d：加 `grid_check`，在 `pre_checks` 开头调用）；新增 `inputs/FEASIBILITY_RECORD_MACHINE.md`（5edaea1e…，审查方文件的逐字节副本）与 `tests/test_cl739_supp05.py`（8717da3d…）。
- 运行：`python -B -m unittest -v tests.test_cl739_supp05 tests.test_cl739_r2.P03FamilyOne`（本机与 241 各一次）。

| # | 性质 | 测试 | 期望（来源） | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 18 | 派生入口在任何派生之前确认每个可替换窗口是 o 优先的完整 14 × L_w 网格，不是即停止、不派生、不建输出目录 | `P18GridCheck` 三项 | 夹具通过（检查的窗口数 = 可替换窗口数，组 rc 0）；拒绝信息以 `grid check` 开头，`--out` 不存在（补充 05 第 1 节） | 原夹具 | 一窗内交换 (o=1,i=0) 与 (o=2,i=0) 两行；删去一窗的一行 |
| 19 | 派生入口按 `FEASIBILITY_RECORD_MACHINE.md` 的格式解析：两项都判不可行，第二族组全部拒绝；第一族组照跑 | `P19FeasibilityRecord` 两项 | 解析结果 {G_direct: 不可行, P_del: 不可行}；两项策略的第二族组 `Refused`；第一族零档 rc 0（补充 05 第 2 节） | 审查方文件原样 | 某一行重复；某一行缺失：都拒绝 |
| 3 | `own` 与两个变体路径与 v1.2 逐字节相同（照跑） | `test_cl739_r2.P03FamilyOne` | 同原计划第 3 行 | 同原计划 | 同原计划 |

P05.gate：审查方接受为已知缺陷（补充 05 第 3 节），不改不重跑。
