# CL151：种子 2 的 dev 全量打分（把未来真值接到动作账本上；只跑打分与自检，不做任何探索）

## 0. 前提与范围

- 前提都已满足，先各核一遍：
  - 登记修订稿冻结版 `T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`；
  - 种子 2 的最低可用性门已通过（`T5\cl149_seed2_usability_gate\REPORT_CL149.md`，SHA `64de5d73…b639`）；
  - 不变量与 T3 补充测试已通过（CL135、CL143）。
- 本任务只做三件事：(1) 用已有的 `cl131.scoring` 对种子 2 的 dev 账本打分；(2) 核对它自带的 T6 与分解自检，并与 CL149 的 S0 结果对账；(3) 报告第 4 节白名单里的几个汇总数。
- **不做**：不写新的分析代码；不对 `actions.csv` 做任何筛选、排序、分组、画图或"看看哪些动作最好"；不运行 `cl131.predictor_quality`；不拟合或评估任何策略。冻结稿乙部的描述量由下一个任务按登记的定义计算。

## 1. 输入（先核 SHA；任何一项对不上就停）

- 账本：241 `/home/thsxw/cl131/formal_s20261007/ledger/`，`HEADER.json` SHA `26583fe3…192e`（checkpoint `e5faf007…`，`highest`，工具包 `914a27ae…`）。
- 输入缓存：`cache_v2`，`HEADER.json` SHA `b3beef9b…d002`。
- 真值：新 dev H5（SHA `ab698b23…34fa`），只读 ego 组的 `center_gt_trajs` 与 `center_gt_trajs_mask`。
- 评分函数目录：`cl100_f3_scorer`（`ego_scorer.py` `2c422b83…c7bb5`、`reference_predictors.py` `c742eae5…d9bb`；`cl131.scoring` 自己会核这两个 SHA）。
- 工具：CL135 所用的工具包 `914a27ae…`，不改任何文件。

## 2. 解锁

- 用途固定为 `scoring`：
  - `purpose`: `scoring`
  - `registration_sha256`: `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - `phrase`: `DEV-UNBLIND:scoring:9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - `registration_path`: 冻结稿在 241 上的副本（CL149 已复制；重算 SHA 必须一致）
- 不得为其他用途生成解锁文件。

## 3. 步骤

1. 开始前 `nvidia-smi` 并记录。只用 CPU，`nice -n 19`。不碰 GPU0 上的种子 3，不碰 243。
2. 运行 `python -m cl131.scoring --ledger <账本> --cache <cache_v2> --h5 <新 dev H5> --scorer-dir <cl100_f3_scorer> --out <新目录> --dev-unlock-json <解锁文件>`，一次。外包 `/usr/bin/time -v`。
   - 工具在任何窗口的 T6 残差或分解残差超过 1e-6 mm、或存储的 Top-1 与概率的 argmax 不符时会抛 `InvariantFailed`。**抛了就停下报告，不改容差、不跳过窗口、不重跑。**
3. 运行结束后，**先只看计数，不看汇总数**：
   - `windows.csv` 应有 2,915 行；其中 `scorable` 为假的行数应为 0。**不为 0 就停**，只报告个数与这些窗口的 ID，不读 `SUMMARY.json` 里的汇总。
   - `actions.csv` 的行数应为 1,688,922；逐窗行数应等于账本索引里的 `n_actions`。不符就停。
4. 对账（这一步是两条独立代码路径的互相核对）：对 CL149 的 795 个 matched 窗口，`windows.csv` 的 `J_S0_mm` 与 `T5\cl149_seed2_usability_gate\results\GATE_PER_WINDOW_S0.csv` 的 `model_top1_ade`、`minADE_S0_mm` 与 `model_min_ade6` 逐窗比较，报告最大绝对差（mm）。**大于 1e-6 mm 就停下报告，不解释、不修。**
5. 第 3、4 步都通过后，才读取并报告第 4 节的内容。
6. 把这次真值访问追加到 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`（第 2 条）：时间、用途、字段、窗口数、解锁所用的登记 SHA；并写明"首次查看种子 2 的 dev oracle 层汇总"及查看的内容清单。

## 4. 允许报告的内容（只有这些）

- 计数：窗口数、可评分窗口数、动作数；L_w = 0（零扩展）的窗口份额。
- 自检：全部窗口上 T6 残差的最大绝对值（mm）；第 4 步对账的最大差。
- `SUMMARY.json` 里的三个日等权汇总（窗口 → recording → vehicle-day），各附 vehicle-day 数、recording 数、窗口数：
  - S0 的 Top-1 ADE（`J_S0_mm`）；
  - S0 的 minADE@6（`minADE_S0_mm`）；
  - oracle headroom（`H_w_mm`；L_w = 0 的窗口记 0）。
- 再加两个由 `windows.csv` 直接数出来的数（不涉及任何选择）：H_w > 0 的窗口数；L_w ≥ 1 的窗口数。
- **除此之外不报告、不计算、不查看任何东西**，包括：按任何变量分层的 headroom、最好或最差的动作是哪些、删除收益的汇总、模态切换份额、任何分布或分位数。这些都属于下一个任务。
- 报告里不写对结果的解释或评价，只写数。

## 5. 文件

- `actions.csv` 留在 241（预计较大），本机只取回它的 SHA-256、字节数与行数。`windows.csv` 与 `SUMMARY.json` 取回本机。
- 交付到 `T5\cl151_seed2_dev_scoring\`：运行脚本、`time -v` 输出、`windows.csv`、`SUMMARY.json`、解锁文件、`REPORT_CL151.md`、`SHA256SUMS_CL151.txt`。

## 6. 约束

- 不 kill、不修改任何其他用户的进程；不用 `sudo`；不删除服务器上非本任务创建的文件；不向已存在的终端发送输入；SSH 用密钥并加 `-o BatchMode=yes`。
- 账本、缓存、H5、checkpoint、工具一律只读。不读、不列 confirmation 与 sealed。
- 结果出来后不重跑、不调任何参数。
- 本文没有覆盖的情况，停下来问，不要猜。

## 7. 回报

回报 `REPORT_CL151.md` 的 SHA-256 与第 4 节的各项。然后停下。
