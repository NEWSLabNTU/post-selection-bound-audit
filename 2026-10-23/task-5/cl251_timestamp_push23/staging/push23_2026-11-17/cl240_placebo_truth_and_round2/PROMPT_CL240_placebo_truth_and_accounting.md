# CL240：安慰剂真值检验与账面核对（241；只读已有账本与标签表，一次 dev 真值读取）

执行方：Claude Code。审查方派发，2026-11-17。依据：用户 10:40 裁定。

## 目标

照 `T5\cl240_placebo_truth_and_round2\PLACEBO_TRUTH_SPEC_v1_0.md`（SHA-256 `dea61bbb8651bafcfbd70d1942a4f6f17f48302bc1ed96b3b47114dc02502cb7`，开工前核对）算出 PT-1 至 PT-5 与 AC 的全部量，写成报告。规格里的定义、随机流、聚合与读法不得改动；规格没有写到的实现细节由你决定并在报告里逐项列出。

## 已有的东西（都在 241，只读）

- 三颗正式种子的 dev 账本分片（每个窗口全部动作的 `traj`、`probs`；种子 1 见 REPORT_CL182，种子 2、3 见 REPORT_CL151、CL167 及 CL169）。
- 读真值的现成做法：`cl169_store.py` 的 `collect`——先 `check_split`，再用 `cl131.scoring.H5Truth` 取 `center_gt_trajs`、`center_gt_trajs_mask`。本任务与它的区别是需要真值坐标本身来算误差场 e。
- 三系统标签表 `/home/thsxw/cl131/cl183_seed1/table_real`（表头 851b774a…0149）与 CL231 的 `runs/own/`（动作文件、E-sel 分数、`report_P7.json`）。
- 登记的重抽实现 `stat_inference.py`（f102a34b…）。

## 先后顺序

1. 写代码，先在合成数据上测通（不读真值）：至少包括"e′ = e 时 H̄′ 与账本的 H̄ 逐窗相等""符号翻转两次回到原值""供体缩放后 mean|e′| = J(S0)"三项。
2. AC 部分不需要真值，可以先跑。AC 第 1 项与 `report_P7.json` 的 U 对不上（相对差 > 1e-9）就停下报告，不往下做。
3. 代码冻结（记 SHA）之后，才做 dev 真值读取：每颗种子一次，照现行规则走 `check_split`，在 `DEV_TRUTH_ACCESS_LOG.md` 追加条目（用途写"安慰剂真值检验，规格 dea61bbb…"）。如果现有的真值访问机制需要新的解锁文件或登记绑定才能放行，停下来报告需要什么，不要自己绕过或改动访问机制。
4. 误差场 e 与真值坐标只在 241 上参与计算，不取回本机，不写进任何输出文件；输出只含规格列出的聚合量和逐窗的标量（H′_w、W′_w、余弦、相关）。

## 约束

- 执行任何服务器操作前先 `nvidia-smi`；SSH 用密钥并加 `-o BatchMode=yes`，每次调用登记 ssh_log；VPN 断了用 `rasdial NEWSLAB442` 试一次。
- 只连 241。只在新建目录 `/home/thsxw/cl131/cl240_placebo/` 下写。不改、不删任何已有文件（账本、store、标签表、CL231 输出、checkpoint）。
- 用 CPU 即可（`nice -n 19`，线程数不超过 8）；不占 GPU。不碰任何进程，尤其是 WOMD 训练与其他用户的进程；不动 `nvidia-cuda-mps-server`；不用 `sudo`。
- 不读、不列出 confirmation 与封存集；不做新的前向；不训练任何模型；不重跑策略流程。
- 不使用多代理编排。遇到规格与现场对不上的地方（例如输出坐标系不是朝向对齐的），停下报告，不要猜。

## 回报

`T5\cl240_placebo_truth_and_round2\REPORT_CL240.md`：只给定义、数字与核对结果，不解读。先给一张摘要表（每颗种子与三颗平均：H̄、H̄′ 三种安慰剂、ρ_pl、H̄ − H̄′(供体) 及带、W̄′ ÷ W̄、PT-1 的合并 R² 与余弦均值、PT-4 三层的迁移比），再给各项的完整表与 AC 的五项。附代码、合成测试结果、访问日志条目、`SHA256SUMS_CL240.txt`。回复里给出报告的完整 SHA-256。
