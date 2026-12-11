

## 第 39 条（CL254：训练集偏差表与位移分布，三颗种子各一次 dev 真值读取）

- 用途：**训练集偏差表与位移分布，规格 `a3828752`**（`SPEC_CL254_v1_1.md` `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`；派发 `PROMPT_CL254_v1_1.md` `fd7ce72c…c828`；审查方补充 01、补充 02）。代码在读取前冻结（`T5\cl254_training_split_bias\CODE_FREEZE_CL254.md`；`cl254_dev.py` `9459086a…`、`cl254_core.py` `e1457b22…`、`config_real.json` `5ded0a4c…`、tar `95d04754…`）。
- 读取路径：`cl254_dev.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240–CL248 所用的评分解锁文件（用途 `scoring`）：`formal_s20261006/cl182/unlock_scoring.json`、`cl151_scoring/unlock_scoring.json`、`formal_s20261008/cl167/unlock_scoring.json`。没有新建解锁文件或登记绑定。没有打开标签表。
- 同一进程还读：三颗种子的账本（只取 S0 行，不做前向）、缓存 `cache_v2`（无标签的历史量）、`a3_783.csv`、CL244 的逐窗输出（`gain|C-med|P10`，逐位核对）、从 243 传来的训练集偏差表 `TR_TABLES.json`（`562e0370…`，只含每层 30 × 2 个中位数、切点与层内条数）。
- 读取对象：新 dev H5 ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`。e、u 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量与 dev 拟合的 P10 偏差表（每层中位数与切点）。
- 先于本条：241 `cl254_trainbias/v2/dry` 的空跑（2026-11-18 02:37–03:21，替身真值，不构造 H5Truth、不调用 `check_split`）；`cl254_pack.py` 取 200 条 dev 记录的无标签输入与账本 S0 输出（不含任何未来字段）。
- 本条编号：任务书写的是"下一个编号（上一条是 37）"；并行会话已为 CL253 追加第 38 条，故编为第 39 条。
- 时间与查看：见下方补记。
