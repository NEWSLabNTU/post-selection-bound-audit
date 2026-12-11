# CL149：种子 2 的最低可用性门（dev 第一次接触未来真值；只算门，不看任何动作收益）

## 0. 这一步是什么，不是什么

- 登记修订稿已冻结：`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（先核对）。
- 冻结稿规定的顺序（丁部、A0）：解锁后**先算最低可用性门**（V1.2 §3.3，development matched），通过了才进入 headroom 的各量。
- 现有的 `cl131.scoring` 一次运行会同时算出 S0 损失和 headroom，所以**本任务不许运行 `cl131.scoring`，也不许运行 `cl131.predictor_quality`**。本任务只用账本里的 **S0 这一行**输出。
- 本任务结束时只有一个结论：门通过 / 未通过 / 不可计算。然后停下，等用户裁定。全量打分是下一个任务，另有派发文本。

## 1. 门的定义（都已登记，不得改动）

- 依据：V1.2 §3.3 第 3 条；`T5\plan_2026-10-31_first_training\RULINGS_2026-11-02_1410_decision_pack_v1.md` 第 2 项；`…\RULINGS_2026-11-03_2337_F3_bootstrap.md`。
- 实现：`T5\cl100_f3_scorer\ego_scorer.py`（SHA `2c422b83…c7bb5`）的 `score(eval_list, h5_records, authority_windows, model_outputs)`，连同 `reference_predictors.py`（SHA `c742eae5…d9bb`）和它绑定的资格模块（`ELIG_SHA` `0de57301…7945`，用 `load_eligibility` 载入）。**直接调用，不改写、不复制其中的公式。**
- 内容：在 development matched 上，模型与两个参照都可比较的共同子集里，
  - Top-1 ADE（ego，+0.1–3.0 s，mm）对常速度参照；
  - minADE@6 对 K=6 参照；
  - 两项都做配对 vehicle-day 自助（不分层，10,000 次，PCG64 种子 20261021，百分位法），**日均差的均值 < 0 且双侧 95% 区间的上界 < 0 才通过**；任何一项不可计算即不通过。
- 评分资格：30 个评分时刻全部有效。不满足时 `score` 会抛 `ScoringStopped`，这按数据或映射异常处理：**停下报告，不把它当普通排除**。
- 共同子集只由参照是否可用决定。不得因为模型报错、输出异常或表现差而删窗口。

## 2. 输入（全部先核 SHA 或与已有记录对账；任何一项对不上就停）

- 模型输出：CL135 的账本（241，`/home/thsxw/cl131/formal_s20261007/ledger/`，`HEADER.json` SHA `26583fe3…192e`，checkpoint `e5faf007…`，`highest`）。每个窗口只读动作类型为 S0 的那一行的轨迹与模态概率。
- 输入缓存：`cache_v2`（`HEADER.json` SHA `b3beef9b…d002`）。ego 的历史 xy 与历史有效位从缓存的 S0 输入里取（目标槽位），取法须与 `T5\cl101_eval_entry\FIELD_MAP_REPORT.md` 的字段映射一致；不一致就停。
- 真值：新 dev H5（SHA `ab698b23…34fa`）里 ego 组的 `center_gt_trajs` 与 `center_gt_trajs_mask`，**只读这两个字段**。
- development matched 的名单：`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\development_v2_matched_recordings.csv`（SHA `fcbe0c2d…3c3d`，40 条 recording，每个 vehicle-day 一条）。评估名单 = 已登记的 dev 评估窗口名单中 recording 属于这 40 条的全部窗口；`vehicle_id` 与 `date` 取自登记名单的来源，不从文件名临时拆。
- 资格判定所需的 51 帧场景与时间戳：241 上 `dev_cl133` 的 dev 场景。
- 以上任何一项需要的文件或字段，如果你找不到带登记 SHA 的来源，**停下来问，不要猜，也不要自己造一个等价物**。

## 3. 解锁

- 真值读取必须经过 `cl131.common.check_split('dev', purpose, unlock)`，在打开 H5 之前调用（可以用 `scoring.H5Truth(split, h5, cache, purpose, unlock)` 这个类，它只读那两个真值字段）。
- 本任务的 `purpose` 固定为 `minimum_usability_gate`。解锁内容：
  - `purpose`: `minimum_usability_gate`
  - `registration_sha256`: `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - `phrase`: `DEV-UNBLIND:minimum_usability_gate:9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - `registration_path`: 冻结稿在 241 上的副本（复制过去后重算 SHA，必须一致）
- 不得为 `scoring`、`predictor_quality` 或其他用途生成解锁文件。

## 4. 两个阶段

**阶段 A1（不读真值）**
1. 写一个入口脚本（新文件，不改任何已有工具），把第 2 节的输入组装成 `score` 需要的四个映射。
2. 做下面 4 项测试，只用合成数据，不加别的：
   - (1) 入口在合成输入上的结果，与直接手工调用 `score` 的结果逐项相同；
   - (2) 没有解锁、`purpose` 不符、登记 SHA 不符这三种情况，都在打开 H5 之前抛 `BlindRefused`；
   - (3) 账本分片里非 S0 的行被填成 NaN 时，入口的结果不变（证明它只读 S0 行）；
   - (4) recording 不在 matched 名单里的窗口被排除并计数。
3. 在真实 dev 上做一次**不读真值的预演**：只组装名单、覆盖、模型输出、历史与资格判定，报告并核对：
   - matched 名单 40 条 recording、40 个 vehicle-day；
   - 评估名单的窗口数；其中 H5 有记录的个数（覆盖缺口应为 0，不为 0 就停）；
   - 两个参照可用与不可用的窗口数及原因计数（只取决于历史，不涉及真值）；
   - 资格判定全部通过（有不通过的就停）。
4. A1 的各项核对都通过，才进入 A2；否则停下报告。

**阶段 A2（读真值，算门）**
5. 按第 3 节解锁，调用 `score`，得到 `minimum_usability_gate`。
6. 把这次真值访问记入 `DEV_TRUTH_ACCESS_LOG.md`：时间、用途、读了哪些字段、多少个窗口、解锁所用的登记 SHA。

## 5. 允许输出的内容（只有这些）

- 覆盖：名单窗口数、有记录数、缺口。
- 共同子集：窗口数、vehicle-day 数；被排除的窗口数、原因计数、涉及的 recording 与 vehicle-day。
- 两项比较各自的：vehicle-day 数、日均差的均值（mm）、区间上界（mm）、是否可计算、是否通过；以及门的总结论。
- 共同子集上的日等权均值：模型 Top-1 ADE、常速度 ADE、模型 minADE@6、K=6 的 minADE@6（mm）；全部已评分窗口上的模型 Top-1 ADE、minADE@6、FDE。
- **不得计算、打印或保存任何动作的损失或收益**（删除、替换、D、H、W 等），不得读取账本里 S0 以外的行来算损失。逐窗结果文件只含 `score` 返回的 S0 各量。

## 6. 约束

- 只在 241 上用 CPU；不需要 GPU。开始前仍先 `nvidia-smi` 并记录；**不碰 GPU0 上的种子 3，不碰 243 上的种子 1**。读账本与 H5 用 `nice -n 19`。
- 不 kill、不修改任何其他用户的进程；不用 `sudo`；不删除服务器上非本任务创建的文件；不向已存在的终端发送输入；SSH 用密钥并加 `-o BatchMode=yes`。
- 账本、缓存、H5、checkpoint 和已有工具一律只读。新文件放在 241 的 `/home/thsxw/cl131/` 下的新目录和本机 `T5\cl149_seed2_usability_gate\`。
- 不读、不列 confirmation 与 sealed。
- 门的结果出来后，**不重跑、不换子集、不换参照、不调任何参数**。未通过或不可计算时，如实报告并停，不排查"怎样才能通过"。
- 本文没有覆盖的情况，停下来问，不要猜。

## 7. 交付

`T5\cl149_seed2_usability_gate\` 下：入口脚本与测试、A1 预演的核对记录、门的结果 JSON、逐窗 S0 结果、`DEV_TRUTH_ACCESS_LOG.md`、`REPORT_CL149.md`、`SHA256SUMS_CL149.txt`。回报报告的 SHA-256、A1 的核对数字、第 5 节允许输出的各项，以及门的结论。然后停下，不做任何后续步骤。
