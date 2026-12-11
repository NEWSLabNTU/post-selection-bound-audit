# CL178：ego 与非 ego 的基线 ADE（登记 B6），种子 2 与种子 3，双卡并行

执行方：做过 CL165–CL167 的 Claude Code 会话。审查方派发，2026-11-14；用户同日 14:48 同意，14:50 说明 241 两张卡完全空闲、可以双卡一起跑。

性质：已登记的描述量。定义见冻结的登记修订稿 `T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`（SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`）B6 节与乙部通用规定。本文不改任何定义。

## 目标

对种子 2（20261007）与种子 3（20261008）分别，在新 dev H5 上、S0 输入、matmul 精度 `highest`：
1. ego 记录（2,915 条）：Top-1 ADE 与 minADE@6（3 秒），三级聚合（窗口 → recording → vehicle-day，日等权）。
2. 非 ego 的 VEHICLE 目标记录（30,763 条）：同样两个指标，先在 recording 内对记录平均，再日等权。
3. 两类的差（非 ego − ego），点值。
种子 1 到齐后用同一代码补跑，不在本任务内。

## 输入

- 新 dev H5：241 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`（SHA `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`，33,678 条记录，其中 ego 2,915 条；CL133）。开工先核对 SHA 与记录数，并确认非 ego 记录恰为 30,763 条、全部是 VEHICLE 目标；不符就停。
- checkpoint：种子 2 用 CL149/CL151 绑定的那一个；种子 3 用 `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381`。先核对 SHA。
- 模型加载与前向：沿用 `cl131` 已有的模型适配与打分代码（与 CL165、CL166 相同的调用方式），不改前向。
- recording 与 vehicle-day：取自登记的 `development_v2_full_recordings.csv`（`vehicle_day` 列）与 H5 的 provenance，不从文件名猜。
- 真值：非 ego 记录的未来真值是一次新的 dev 真值访问。照既有路径：`check_split`，用途 `scoring`，登记 SHA 如上，只读 `center_gt_trajs` 与 `center_gt_trajs_mask`；在 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加一条，写明用途是 B6。

## GPU（用户 14:50：两张卡都空闲）

- 开工前 `nvidia-smi`。两张卡都空闲时，种子 2 在一张卡、种子 3 在另一张卡并行跑。
- 若开工时某张卡已有他人进程：按 11-14 00:35 的共卡规则（优先空卡，否则空闲显存 ≥ 8 GiB；不为了放得下改批大小或参数；显存不足即停，不重试）；放不下就两颗种子在同一张卡上顺序跑。
- 报告每颗种子用了哪张卡、开工时卡上有哪些其他进程。这不是测时间的任务。
- 不要 kill 或修改任何其他用户进程，尤其不要动 `nvidia-cuda-mps-server`；不用 `sudo`；不删已有文件；不往 `/home` 复制大型数据。

## 对账

- ego 记录：本次算出的每个 ego 窗口的 S0 Top-1 ADE 与 minADE@6，与该种子已有打分输出（窗口表的 `S0_top1`、`S0_min`）逐窗口比较。最大差 ≤ 1e-5 m（T5 的同输入容差）即通过；超出就停下报告（说明两条输入路径不一致，不要自行调整）。
- 同一颗种子跑两次，结果文件逐字节相同（或在报告中说明哪些字段是时间戳）。

## 报告

- 每颗种子：ego 与非 ego 各自的两个指标的日等权均值；按通用规定，若 B6 的量属于"窗口级标量的日等权均值"这一类就附名义重抽带（与 CL152 的做法相同），否则只报点值——你按冻结稿原文判断，写明判断依据；记录数、recording 数、vehicle-day 数。
- 两颗种子的算术平均（点值）。
- 非 ego 记录在各 recording 的条数分布（最小值、中位数、最大值）。
- 只给定义、数字与核对结果；不写解释。

## 停止条件

- H5、checkpoint、登记稿的 SHA 对不上；记录数不符。
- ego 对账超出容差。
- 显存不足。

## 交付

`T5\cl178_b6_ego_vs_nonego\REPORT_CL178.md`、代码、逐记录结果 CSV（留在 241，报告给 SHA；取回汇总表）、`SHA256SUMS_CL178.txt`。回复里给出报告的 SHA、对账结果、各用了哪张卡。
