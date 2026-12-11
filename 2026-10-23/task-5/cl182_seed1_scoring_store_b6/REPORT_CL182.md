# REPORT CL182：种子 1 的 dev 打分、登记的描述量、逐动作存储、事后分析的重复与 B6

- 派发 `PROMPT_CL182_seed1_scoring_store_b6_v5.md`，本机实测 SHA `a17b9dea…`（CL221 §0 已核）。由 CL221 无人值守链执行（`PROMPT_CL221_seed1_unattended_chain.md` `a817b9d2…`，补充 01 `9b26e358…`），2026-11-16，+08:00。前提 CL181 交付（`REPORT_CL181.md` `9c0f4f72…`），门通过；CL221 §3.1 交接条件由 `check_3_1.py` 全部核为真（代替"审查方核对之后"的人工交接）。
- 依据（先核 SHA）：CL167 派发 `3c4a3319…`、补充 01 `464f639b…`、`REPORT_CL167.md` `206ef91b…`；CL169 派发 `9fcfe0e0…`、`REPORT_CL169.md` `6237b372…`；补充说明 7 `8f00ad6a…`；`cl178_b6.py` `ad152d17…`（`SHA256SUMS_CL178.txt`）。
- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：#204–#243（其中多数是后台等待脚本的只读状态查询），rc 都为 0。VPN 在本任务期间没有断开。
- 241 只写 `/home/thsxw/cl131/formal_s20261006/cl182/`（新建子目录）；本机只写 `T5\cl182_seed1_scoring_store_b6\`，外加 `DEV_TRUTH_ACCESS_LOG.md` 第 20–25 条与 ssh_log 自动记录。
- **没有触发任何停止条件。** 单位 mm；份额、比值无单位。

## 真值读取一览（每次单独记一条，见访问记录）

| 访问记录 | 步骤 | 时间（241 时钟） | 读取范围 |
|---|---|---|---|
| 第 20 条 | §1 打分 `cl131.scoring` | 05:26:50 – 05:34:55 | ego 2,915 窗 |
| 第 21 条 | §1 描述量 `cl167_wrap.py` → `cl152_desc.py run` | 05:41:16 – 05:59:22 | ego 2,915 窗 |
| 第 22 条 | §2 逐动作存储 `cl169_store.py` | 06:03:40 – 06:11:52 | ego 2,915 窗 |
| 第 23 条 | §3 B6 run1 | 06:01:09 – 06:09:29 | 33,678 条记录 |
| 第 24 条 | §3 B6 run2 | 06:09:29 – 06:18:20 | 33,678 条记录 |
| 第 25 条 | §2b 包装测试与种子 1 事后分析（不读真值，记作查看） | 05:44 – 06:16 | — |

- 全部只读 `center_gt_trajs`、`center_gt_trajs_mask`；用途都是 `scoring`，登记 SHA `9bc95cf8…`，解锁文件 `formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`，`registration_path` 指向 CL181 复制到 `formal_s20261006/gate/` 的冻结稿副本，重算一致）。
- §2 不能与 §1 共用读取：`cl131.scoring` 是单独进程，不输出逐模态 ADE；按 CL169 另读一次（派发 §2 允许）。

## 1. 打分与登记的描述量（照 CL167）

### 1.0 部署与测试

- 部署包为 CL167 的 `deploy_cl167.tar`（`a16e56aa…`），原样解到 `formal_s20261006/cl182/`；解包后 `cl152_desc.py` `072fa085…`、`tests/test_cl152_desc.py` `79d0bdb8…`、`stat_inference.py` `f102a34b…`、城市表 `8998cbaa…`、783 名单 `b40aafc4…`、`ego_scorer.py` `2c422b83…`、`reference_predictors.py` `c742eae5…`、`cl167_wrap.py` `cb7b0d38…`，都与登记一致。
- `cl152_desc.py` 自带 19 项测试在本次部署上重跑：**19/19 通过**（`results/desc_fetch/tests.log`）。
- `cl167_wrap.py` 不改，只读入种子 1 的取值（见 1.3）。CL167 补充 01 的两项包装测试是为新写包装脚本规定的，CL167 已通过，包装脚本未改，本次没有重跑（CL182 §1 只要求包装脚本替换种子 1 的取值）。
- 输入核对（ssh_log #204）：种子 1 账本 `HEADER.json` `7feb17bc…`，头部含 checkpoint `84e51bcd…`；cache_v2 `HEADER.json` `b3beef9b…`；新 dev H5 全文 `ab698b23…34fa`；冻结稿副本 `9bc95cf8…`；`tools_sha256` `914a27ae…`。
- 只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）；启动前 `nvidia-smi`：两张卡各 2 个他人进程（本账号 WOMD 训练约 10 GiB 与 waynecheng191 的进程约 2.7 GiB），本步骤没有用 GPU。

### 1.1 打分的验收（`cl131.scoring`，参数与 CL151 / CL167 相同）

- 运行（一次）：05:26:50 启动，`scoring.rc` `rc=0`；用时 8:05.17，内存峰值 1,780,448 kB，Exit 0；stderr 0 字节。没有抛出 `InvariantFailed`。

| 项 | 值 |
|---|---|
| 窗口数 | 2,915，窗口不重复 |
| 可评分窗口数 | 2,915（`scorable` 不为真的 0 个） |
| 动作数 | 1,688,922，覆盖 2,915 个窗口 |
| 逐窗动作数 = 账本索引 `n_actions` | 2,915 / 2,915，不一致 0 个；账本合计 1,688,922 |
| L_w = 0 的窗口份额 | 0.15780（460 / 2,915） |
| 全部窗口上 T6 残差的最大绝对值（`SUMMARY.json` `T6_max_abs_mm`） | 2.27e-13 mm |

| 输出（留在 241 `formal_s20261006/cl182/scoring/out/`） | SHA-256 |
|---|---|
| `actions.csv`（474,028,085 B，1,688,923 行含表头） | `016a2ac9f047c4ee7d262be0efc5e580a1966e190dd26b316568920e1cc5214a` |
| `windows.csv`（已取回） | `e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a` |
| `SUMMARY.json`（已取回） | `62b055496e8766140839d9207e2c2c1b4c50f8d159bdcdcc07a268931fc8057b` |

**`SUMMARY.json` 的三个日等权汇总**（窗口 → recording → vehicle-day；40 天、146 个 recording、2,915 窗）

| 量 | 值（全精度） |
|---|---|
| S0 Top-1 ADE（`J_S0_mm`） | 314.5487328869784 |
| S0 minADE@6（`minADE_S0_mm`） | 123.62276771990908 |
| oracle headroom H̄（`H_w_mm`；L_w = 0 记 0） | 57.35374316482015 |

由 `windows.csv` 直接数出：H_w > 0 的窗口 2,455；L_w ≥ 1 的窗口 2,455。

### 1.2 与 CL181 门结果的一致性核对（全精度，`cl167_consistency.py` 原样，`1c0b31f3…`）

本机运行：`cl167_consistency.py windows.csv GATE_PER_WINDOW_S0.csv GATE_RESULT.json cl100_f3_scorer`，目标文件为 CL181 的 `GATE_PER_WINDOW_S0.csv`（`398b4c42…`）与 `GATE_RESULT.json`（`71ca28b9…`）；结果 `results/step2_consistency.json`，rc 0，`ok true`（容差 1e-9；脚本内部键名仍写作 `cl166`，取值来自 CL181 文件）。

| 项 | 打分输出 | CL181 | 差 |
|---|---|---|---|
| 795 个 matched 窗口逐窗：`J_S0_mm` 对 `model_top1_ade` | — | — | 最大 0.0 |
| 795 个 matched 窗口逐窗：`minADE_S0_mm` 对 `model_min_ade6` | — | — | 最大 0.0 |
| 共同子集 S0 Top-1 ADE 日等权均值 | 299.76029135988415 | 299.76029135988415 | 0.0 |
| 共同子集 S0 minADE@6 日等权均值 | 118.96159190594157 | 118.96159190594157 | 0.0 |

两项都是 40 个 vehicle-day、40 条 recording、795 个窗口。

### 1.3 描述量（`cl167_wrap.py` → 原样 `cl152_desc.py`）

- 运行：preflight rc 0；run 05:41:16–05:59:22，用时 18:05.19，内存峰值 151,500 kB，Exit 0。
- 包装脚本替换的三处取值（stderr 记录，都从文件读入）：`REGISTERED['actions']` ← `actions.csv` `016a2ac9…`；`REGISTERED['windows']` ← `windows.csv` `e4bf7669…`；对账目标 ← 同目录 `SUMMARY.json`（`62b05549…`）的 `H_w_mm`、`J_S0_mm`、`minADE_S0_mm` 三个 `total`，H_w > 0 的窗口数由 `windows.csv` 数出。

**对账**（`RUN_CHECKS.json` `reconcile.ok = true`）

| 量 | 脚本 | 打分输出 | 差 |
|---|---|---|---|
| H̄（Top-1 ADE） | 57.35374316482015 | 57.35374316482015 | 0.0 |
| S0 Top-1 ADE | 314.5487328869784 | 314.5487328869784 | 0.0 |
| S0 minADE@6 | 123.62276771990908 | 123.62276771990908 | 0.0 |
| H_w > 0 的窗口数 | 2,455 | 2,455 | 0 |

逐动作核对（1,688,922 个动作）：重算 Top-1 ADE、minADE 与 `actions.csv` 最大差都是 0.0；\|Σp − 1\| 最大 1.75e-7；逐窗 H_w、J_w(S0) 与 `windows.csv` 最大差 0.0。预检（`PREFLIGHT.json` `36eee168…`）：2,915 窗、40 天、1,688,922 动作；783 / 783 命中；窗口集合一致；城市层日数 boston 4、las_vegas 23、pittsburgh 3、singapore 6、未认证 4；边界替换距离分类计数 ≤1 m 1,327、1–5 m 871、>5 m 151、<0 0、无定义 106、L_w = 0 460；完全并列 0，近并列（< 1e-4 m）0。

**输出**（`results/desc_fetch/desc/out/`；`window_quantities.csv` 留在 241 并取回）

| 文件 | SHA-256 |
|---|---|
| `T1_B1.csv` | `943cc123af36976213473b165d41212ca613e4793c9865a76fabf7eb91209a49` |
| `T2_B2.csv` | `82b526d2c28ee9d31424c8203ba229e7009fdc2f39fc7f261d9021243aa9ef42` |
| `T3_B4.csv` | `3281604f5025d7f3c378324590df27f78e0b93957c66dc36a5d50d53321a4f6e` |
| `T4_B5.csv` | `05d8db49bc98875c5473677a776271bc17efa68e4643b6002c1b83016bfb4b94` |
| `T5_B9.csv` | `51982a29dd7bf9bbc265b718e572ea16788ac2c086b612cfbedcea32f4231a0c` |
| `BANDS.json` | `3e8da95c577d2d817ec2422e303a1c605af2043f646261be06a9c7e626121781` |
| `RUN_CHECKS.json` | `b7fd1c4fd6a535fff947ce4bad74b7276075d0e1d3cd5481f6a6c4ebbd2450cc` |
| `window_quantities.csv` | `a76776ad2f557dfaccde9a68a8ff69dc0cfe8858094b2f819e9a5018e462a29a` |

### 1.4 五张表（由交付的 CSV 逐行列出；通用表注同 REPORT_CL167 §3：三级聚合日等权、零扩展；名义带 98.75%，`stat_inference.py` `f102a34b…`，B = 1，城市分层日级学生化重抽；未附带的量只报点值）

#### `T1_B1.csv`（`943cc123af369762`，7 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| H (oracle headroom) | Top-1 ADE | all | day-equal mean | 57.35374316482015 | [49.69041667187625, 65.01706965776407] | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | count | 2455 | — | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | share (window count ratio) | 0.8421955403087479 | — | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.87203125 | — | 2915 / 40 | 0 / 0 |  |
| H^del (policy-legal deletion oracle) | Top-1 ADE | all | day-equal mean | 27.708335410948035 | [24.02520520892333, 31.391465612972738] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} (all-slot deletion reference, B9) | Top-1 ADE | all | day-equal mean | 30.966974950827193 | [27.214974672748575, 34.71897522890581] | 2915 / 40 | 0 / 0 |  |
| H^{comb} (swaps + policy-legal deletions) | Top-1 ADE | all | day-equal mean | 57.3839735681561 | [49.715999911528634, 65.05194722478358] | 2915 / 40 | 0 / 0 |  |

#### `T2_B2.csv`（`82b526d2c28ee9d3`，38 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| W (worst loss) | Top-1 ADE | all | day-equal mean | 78.66975550896936 | [68.76468473059545, 88.57482628734333] | 2915 / 40 | 0 / 0 |  |
| boundary swap D(b_w) | Top-1 ADE | all | day-equal mean | 0.21545682748312317 | [-1.6725698512190577, 2.103483506185304] | 2349 / 40 | 566 / 0 | windows with identified i (three tiers + d_i-d_o<0) |
| boundary swap \|D(b_w)\| | Top-1 ADE | all | day-equal mean | 10.263414929618591 | [7.775032299622927, 12.751797559614255] | 2349 / 40 | 566 / 0 | windows with identified i (three tiers + d_i-d_o<0) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | min | 4.367237394525825e-05 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | q25 | 0.15508758532314904 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | median | 1.2845806328857066 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | q75 | 6.56145067444362 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | max | 712.0887518601468 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap class d<=1 | Top-1 ADE | d<=1 | windows | 1327 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | d<=1 | day-equal mean | 0.07704364306756376 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | d<=1 | day-equal mean | 10.995715023399597 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap class 1<d<=5 | Top-1 ADE | 1<d<=5 | windows | 871 | — | 871 / 40 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | 1<d<=5 | day-equal mean | 0.14218964172348392 | — | 871 / 40 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | 1<d<=5 | day-equal mean | 9.78077506926542 | — | 871 / 40 | 0 / 0 |  |
| boundary swap class d>5 | Top-1 ADE | d>5 | windows | 151 | — | 151 / 39 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | d>5 | day-equal mean | 0.5167874968132404 | — | 151 / 39 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | d>5 | day-equal mean | 12.5615992771116 | — | 151 / 39 | 0 / 0 |  |
| boundary swap class d<0 | Top-1 ADE | d<0 | windows | 0 | — | 0 / 0 | 0 / 0 |  |
| boundary swap class distance undefined | Top-1 ADE | distance undefined | windows | 106 | — | 106 / 27 | 0 / 0 |  |
| boundary swap class L_w=0 | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| boundary swap: exact cache-distance tie for nearest candidate | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 | taken in ledger order (G1) |
| boundary swap: nearest - second-nearest cache distance < 1e-4 m | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 |  |
| random swap E_a[D_w(a)] | Top-1 ADE | all | day-equal mean | -1.3265377158189022 | [-2.1972019964851794, -0.45587343515262546] | 2915 / 40 | 0 / 0 | L_w = 0 windows: 0 (zero extension) |
| random swap within-window SD of D (ddof=1) | Top-1 ADE | all | day-equal mean | 26.126285443115016 | — | 2455 / 40 | 460 / 0 | L_w = 0 windows undefined, excluded |
| S0 loss dispersion (i): SD across vehicle-days of the day mean J(S0) | Top-1 ADE | all | SD ddof=1 | 71.52925624611183 | — | 2915 / 40 | 0 / 0 |  |
| S0 loss dispersion (ii): window-equal SD of J_w(S0) | Top-1 ADE | all | SD ddof=1 (window-equal) | 421.77305323830274 | — | 2915 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w=0 | vehicle-days | 25 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 1-26 | windows | 837 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 1-26 | vehicle-days | 40 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w 1-26 | day-equal mean | 46.64447995627631 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 27-52 | windows | 818 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 27-52 | vehicle-days | 39 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w 27-52 | day-equal mean | 64.39614811398256 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w>=53 | windows | 800 | — | 800 / 35 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w>=53 | vehicle-days | 35 | — | 800 / 35 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w>=53 | day-equal mean | 75.78818327032494 | — | 800 / 35 | 0 / 0 |  |

#### `T3_B4.csv`（`3281604f5025d7f3`，22 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | count | 126 | — | 2455 / 40 | 0 / 0 |  |
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | share (window count ratio) | 0.05132382892057027 | — | 2455 / 40 | 0 / 0 |  |
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.04850229333071203 | — | 2455 / 40 | 0 / 0 |  |
| tie at the maximum gain (H_w > 0) | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 | earliest in ledger order (G2) |
| tie at the maximum gain: tied best actions disagree on mode switch | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 |  |
| item 2: share of H from switching windows | Top-1 ADE | all | ratio of day-equal means (sum H*s / sum H) | 0.1955932415647042 | — | 2915 / 40 | 0 / 0 |  |
| item 3: H^same (no-switch swaps) | Top-1 ADE | all | day-equal mean | 49.1597162608624 | [42.50021034413516, 55.81922217758966] | 2915 / 40 | 0 / 0 |  |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | min | 1.3470649719238281e-05 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | q25 | 0.0020211972296237946 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | median | 0.005951046943664551 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | q75 | 0.015210412442684174 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | max | 0.11695843935012817 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| H | prob-weighted ADE | all | day-equal mean | 45.14297299856205 | [39.53141180991006, 50.75453418721404] | 2915 / 40 | 0 / 0 |  |
| W | prob-weighted ADE | all | day-equal mean | 78.5385699457889 | [70.75116864358212, 86.32597124799564] | 2915 / 40 | 0 / 0 |  |
| H^del | prob-weighted ADE | all | day-equal mean | 21.600490350301296 | [19.256816526768695, 23.944164173833904] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} | prob-weighted ADE | all | day-equal mean | 24.654336915120265 | [22.3671790781752, 26.941494752065342] | 2915 / 40 | 0 / 0 |  |
| H^{comb} | prob-weighted ADE | all | day-equal mean | 45.17904613742493 | [39.57379023036984, 50.78430204448006] | 2915 / 40 | 0 / 0 |  |
| H | minADE@6 | all | day-equal mean | 24.53865844746399 | [21.585624985173805, 27.491691909754177] | 2915 / 40 | 0 / 0 |  |
| W | minADE@6 | all | day-equal mean | 34.551457148073204 | [29.619814763441564, 39.483099532704856] | 2915 / 40 | 0 / 0 |  |
| H^del | minADE@6 | all | day-equal mean | 13.005611511530484 | [11.503450870993854, 14.50777215206712] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} | minADE@6 | all | day-equal mean | 15.077345652831045 | [13.514876937521901, 16.6398143681402] | 2915 / 40 | 0 / 0 |  |
| H^{comb} | minADE@6 | all | day-equal mean | 24.5530617677944 | [21.59855486557256, 27.50756867001624] | 2915 / 40 | 0 / 0 |  |

#### `T4_B5.csv`（`05d8db49bc98875c`，45 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| L_w | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w=0 | vehicle-days | 25 | — | 460 / 25 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w=0 | day-equal mean | 378.0350383332279 | — | 460 / 25 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 1-26 | windows | 837 | — | 837 / 40 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 1-26 | vehicle-days | 40 | — | 837 / 40 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w 1-26 | day-equal mean | 325.5499341484968 | — | 837 / 40 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w 1-26 | day-equal mean | 46.64447995627631 | — | 837 / 40 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w 1-26 | day-equal mean | 73.78073777592951 | — | 837 / 40 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 27-52 | windows | 818 | — | 818 / 39 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 27-52 | vehicle-days | 39 | — | 818 / 39 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w 27-52 | day-equal mean | 315.22501351844056 | — | 818 / 39 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w 27-52 | day-equal mean | 64.39614811398256 | — | 818 / 39 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w 27-52 | day-equal mean | 93.91674597997842 | — | 818 / 39 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w>=53 | windows | 800 | — | 800 / 35 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w>=53 | vehicle-days | 35 | — | 800 / 35 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w>=53 | day-equal mean | 320.11119827942525 | — | 800 / 35 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w>=53 | day-equal mean | 75.78818327032494 | — | 800 / 35 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w>=53 | day-equal mean | 113.74135388606534 | — | 800 / 35 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0<0.5 | windows | 966 | — | 966 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0<0.5 | vehicle-days | 40 | — | 966 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | v0<0.5 | day-equal mean | 92.24218498072727 | — | 966 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | v0<0.5 | day-equal mean | 8.030085202214515 | — | 966 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | v0<0.5 | day-equal mean | 17.35590267109354 | — | 966 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | 0.5<=v0<5 | windows | 698 | — | 698 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | 0.5<=v0<5 | vehicle-days | 40 | — | 698 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 443.3716361212907 | — | 698 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 88.70397264006262 | — | 698 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 158.18829933984645 | — | 698 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0>=5 | windows | 1251 | — | 1251 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0>=5 | vehicle-days | 40 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | v0>=5 | day-equal mean | 439.3635782056981 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | v0>=5 | day-equal mean | 88.58241685892628 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | v0>=5 | day-equal mean | 101.99260808196382 | — | 1251 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | in 783 | windows | 783 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | in 783 | vehicle-days | 40 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: S0 loss | Top-1 ADE | in 783 | day-equal mean | 13.203343528156472 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: H | Top-1 ADE | in 783 | day-equal mean | 3.5113118658739824 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: W | Top-1 ADE | in 783 | day-equal mean | 4.247824841529231 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | not in 783 | windows | 2132 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | not in 783 | vehicle-days | 40 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: S0 loss | Top-1 ADE | not in 783 | day-equal mean | 442.14612180954754 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: H | Top-1 ADE | not in 783 | day-equal mean | 83.53260395969703 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: W | Top-1 ADE | not in 783 | day-equal mean | 116.04459776312763 | — | 2132 / 40 | 0 / 0 |  |

#### `T5_B9.csv`（`51982a29dd7bf9bb`，6 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| N_w <= K (L_w = 0) | Top-1 ADE | all | count | 460 | — | 2915 / 40 | 0 / 0 |  |
| N_w <= K (L_w = 0) | Top-1 ADE | all | share (window count ratio) | 0.15780445969125215 | — | 2915 / 40 | 0 / 0 |  |
| N_w <= K (L_w = 0) | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.12796875000000002 | — | 2915 / 40 | 0 / 0 |  |
| N_w = 0 | Top-1 ADE | all | windows | 3 | — | 2915 / 40 | 0 / 0 |  |
| n_occ = 0 (H^{del,all} = 0) | Top-1 ADE | all | windows | 3 | — | 2915 / 40 | 0 / 0 |  |
| L_w >= 1 | Top-1 ADE | all | windows | 2455 | — | 2915 / 40 | 0 / 0 |  |

## 2. 逐动作的三个指标存储（照 CL169 的存储部分）

- `cl169_store.py`（`cfdd44d3…`，CL169 部署包 `deploy_cl169.tar` `fefc0223…` 原样解出）运行一次：06:03:40–06:11:52，rc 0；读取见访问记录第 22 条。
- 输出 `store_s1.npz`：`/home/thsxw/cl131/formal_s20261006/cl182/posthoc/store/store_s1.npz`，148,887,916 B，SHA `f9cf770eb7ba3961451d2c1d8af36e1fc3658c103bf80d52a46c770af1b500de`（241 上计算），头部 `ledger_header_sha256` `7feb17bc…`。
- 核对（新写的只读脚本 `cl182_store_check.py`，SHA `8519627b71ab882519ef46bb7db87b3b37b95697c545670cf4e410bdf97ec244`；`results/r241/posthoc/store/store_check.json`，`ok true`）：

| 项 | 结果 |
|---|---|
| 窗口数：store / 账本 / `actions.csv` | 2,915 / 2,915 / 2,915；窗口集合相同；store 按窗口号排序 |
| 动作数：store / 账本 / `actions.csv` | 1,688,922 / 1,688,922 / 1,688,922；逐窗数目不符 0 |
| store Top-1 ADE 与 `actions.csv` `J_top1_mm` | 不相等 **0**，最大差 0.0 |
| store minADE@6 与 `actions.csv` `minADE_mm` | 不相等 **0**，最大差 0.0 |
| store Top-1 模态与 `actions.csv` `top1_mode` | 不相等 0 |
| 动作身份与顺序：账本分片 (a_type, o_slot, o_id, i_id) 序列 = `actions.csv` 该窗口各行顺序 | 不一致窗口 **0** |
| store 指纹 = 由同一账本分片 (traj, probs) 重算的 `cl169_store.fingerprint` | 不一致动作 **0** |

## 2b. CL155、CL158 事后分析在种子 1 上的重复（补充说明 7）

**事后探索，不是登记分析。** 定义一字未改；报告只给定义、数字与核对结果。

### 2b.0 代码、测试与顺序

- 原脚本 `cl155_posthoc.py` `4ae24d7d…`、`cl158_posthoc2.py` `596cd7df…` 不改；包装脚本 `cl169_wrap155.py` `6fcc94cf…`、`cl169_wrap158.py` `ec35068a…` 不改（补充说明 7 第 2 项）。包装脚本在运行时从种子 1 的输出读入输入 SHA、对账目标与读法乙的 m，没有写死的种子 3 取值需要替换。
- 单元测试（241，原样）：CL155 6/6、CL158 3/3、CL169 回放 2/2，全部通过。
- **包装脚本测试（补充说明 7 第 4 项），在读种子 1 数据之前完成**（`posthoc/run.sh` 第 1 阶段；用 CL169 留在 241 的 `store_s2.npz` `b229a8cd…`、`store_s3.npz` `75d2963f…` 回放，不读真值）：

| 测试 | 结果 |
|---|---|
| 种子 2 回放（读法甲）vs CL155 / CL158 原交付 | CL155 6/6、CL158 3/3 结果文件逐字节相同；`RUN_CHECKS.json` 只有 `/started`、`/finished` 不同 |
| 种子 3 回放（读法甲）vs CL169 交付 `s3/cl155_A`、`s3/cl158_A` | 6/6、3/3 逐字节相同；只有 `/started`、`/finished` 不同 |
| 种子 3 回放（读法乙）vs CL169 交付 `s3/cl155_B`、`s3/cl158_B` | 6/6、3/3 逐字节相同；只有 `/started`、`/finished` 不同 |
| 对账目标故意改错（种子 2）：CL155 `SUMMARY_wrong.json`（H̄ + 1.0）；CL158 `T2_B2_wrong.csv`（W̄ + 1.0） | 两个包装脚本都以 **rc = 3** 退出；不通过的项分别为 `H_bar_ii`、`B1_sum_vs_CL152_W_bar_T2` |

  三个 `gate_*.json` 都是 `ok true`。之后才进入 §2 的种子 1 存储与种子 1 运行。
- 种子 1 运行在 `store_s1.npz` 完成并通过 §2 核对之后、等描述量 `run_rc=0` 之后进行（06:13:46–06:15:57），CL155 读法甲、乙与 CL158 读法甲、乙各一次，rc 都为 0；回放完整性：每次 2,915 窗全部请求，1,688,922 / 1,688,922 动作恰好用一次，没有问题记录。
- m：读法甲 3.2495481599264366（包装脚本核对原值）；读法乙 = 0.01 × 314.5487328869784 = 3.1454873288697844（取自 `SUMMARY.json` `62b05549…`）。CL158 分析丙的容差 (c) 由原脚本按定义用种子 1 自己的 S0 均值算出。

### 2b.1 对账（目标都从种子 1 的输出文件读全精度；两种读法结果相同）

**CL155**（`reconcile.ok = true`，容差 1e-9）

| 项 | 脚本 | 目标 | 差 |
|---|---|---|---|
| H̄（口径 (ii)）= `SUMMARY.json` H̄ | 57.35374316482015 | 57.35374316482015 | 0 |
| 分析三：G_del + G_fill = H̄ | 57.35374316482015 | 57.35374316482015 | 0 |
| 分析四：Top-1 对角元 = H̄ | 57.35374316482015 | 57.35374316482015 | 0 |
| 分析四：概率加权 ADE 对角元 = `T3_B4.csv` 的 H̄（概率加权） | 45.14297299856205 | 45.14297299856205 | 0 |
| 分析四：minADE@6 对角元 = `T3_B4.csv` 的 H̄（minADE@6） | 24.53865844746399 | 24.53865844746399 | 0 |
| 分析五：Σ c_w = H̄ | 57.35374316482015 | 57.35374316482015 | 0 |
| 分析五（W）：Σ c_w = W̄ | 78.66975550896936 | 78.66975550896936 | 0 |

附加核对：回放 Top-1 ADE 与 `actions.csv` 最大差 0；\|Σp − 1\| 最大 1.75e-7；逐窗 H_w 与 `windows.csv` 最大差 0；与 `window_quantities.csv` 不一致窗口 0。

**CL158**（`reconcile.ok = true`）

| 项 | 脚本 | 目标 | 差 |
|---|---|---|---|
| A1 H̄ vs `BANDS.json` | 57.35374316482015 | 57.35374316482016 | 7.1e-15 |
| A1 H̄^comb vs `BANDS.json` | 57.3839735681561 | 57.38397356815611 | 7.1e-15 |
| A1 H̄^del vs `BANDS.json` | 27.708335410948035 | 27.708335410948035 | 0 |
| A5 H̄^{del,all} vs `BANDS.json` | 30.966974950827193 | 30.966974950827193 | 0 |
| B1 Σ vs W̄（`BANDS.json`） | 78.66975550896936 | 78.66975550896939 | 2.8e-14 |
| B1 Σ vs W̄（`T2_B2.csv`） | 78.66975550896936 | 78.66975550896936 | 0 |
| C 对角元（Top-1 / 概率加权 / minADE@6）vs 本次种子 1 CL155 `T4` | 57.35374316482015 / 45.14297299856205 / 24.53865844746399 | 同 | 0 / 0 / 0 |
| C 无约束 vs H̄ | 57.35374316482015 | 57.35374316482015 | 0 |

附加核对：逐窗各指标与 `window_quantities.csv` 最大差都是 0；T6 残差最大 2.27e-13 mm；swap 与 deletion 的 G_del 最大差 0；Top-1 ADE、minADE 与 `actions.csv` 最大差 0。

### 2b.2 种子 1 的表（与 CL169 同结构：先 CL155 六张表，再 CL158 三张表；读法甲在前、乙在后；由交付的 CSV 逐行列出）

### 读法甲（m = A）


#### `cl155_A/T1_A1_good_action_width.csv`（`a50596804c8ee9af`，51 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| f_pos | Top-1 ADE | (i) | all | day-equal mean | 0.2269762428175 | 2455 / 40 | support windows |
| f_neg | Top-1 ADE | (i) | all | day-equal mean | 0.22960589233613912 | 2455 / 40 | support windows |
| f_mid | Top-1 ADE | (i) | all | day-equal mean | 0.5434178648463608 | 2455 / 40 | support windows |
| gap | Top-1 ADE | (i) | all | day-equal mean | 4.162105568568361 | 2455 / 40 | support windows |
| q10 | Top-1 ADE | (i) | all | day-equal mean | -17.76090210095881 | 2455 / 40 | support windows |
| q50 | Top-1 ADE | (i) | all | day-equal mean | 0.07210387428056404 | 2455 / 40 | support windows |
| q90 | Top-1 ADE | (i) | all | day-equal mean | 16.0676005308215 | 2455 / 40 | support windows |
| q99 | Top-1 ADE | (i) | all | day-equal mean | 51.89151518714973 | 2455 / 40 | support windows |
| f_90 | Top-1 ADE | (i) | all | day-equal mean | 0.02103551355517875 | 1756 / 40 | windows with H_w > m |
| f_50 | Top-1 ADE | (i) | all | day-equal mean | 0.08025155438982103 | 1756 / 40 | windows with H_w > m |
| n_90 | Top-1 ADE | (i) | all | day-equal mean | 8.308345347599024 | 1756 / 40 | windows with H_w > m |
| n_50 | Top-1 ADE | (i) | all | day-equal mean | 40.10293573045963 | 1756 / 40 | windows with H_w > m |
| rel_gap | Top-1 ADE | (i) | all | day-equal mean | 0.07556511468885899 | 1756 / 40 | windows with H_w > m |
| f_pos distribution | Top-1 ADE | (i) | all | min | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | median | 0.21506211180124224 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | Q3 | 0.37991248528706567 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | max | 0.8571428571428571 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | min | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | median | 0.22932330827067668 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | Q3 | 0.38803088803088803 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | max | 0.9285714285714286 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | min | 9.381621168813581e-07 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | Q1 | 0.05668272549339215 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | median | 0.4985268878653244 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | Q3 | 2.7175755983080307 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | max | 466.05885200366504 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | min | 0.0003232062055591467 | 1756 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | Q1 | 0.0035984848484848482 | 1756 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | median | 0.009426138876603273 | 1756 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | Q3 | 0.025179601400762176 | 1756 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | max | 0.4166666666666667 | 1756 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | min | 1.0 | 1756 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | Q1 | 2.0 | 1756 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | median | 4.0 | 1756 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | Q3 | 11.0 | 1756 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | max | 182.0 | 1756 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | min | 8.18731208532088e-08 | 1756 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | Q1 | 0.009962674403791054 | 1756 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | median | 0.03583442615314694 | 1756 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | Q3 | 0.09388403756766567 | 1756 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | max | 1.0306296181547916 | 1756 / 40 | window distribution, numpy.quantile linear |
| H_w > m | Top-1 ADE | (i) | all | count | 1756 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (i) | all | share (window count ratio) | 0.7152749490835031 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (i) | all | share (day-equal mean of 0/1 indicator) | 0.7090235346973308 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | count | 1756 | 2915 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | share (window count ratio) | 0.602401372212693 | 2915 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | share (day-equal mean of 0/1 indicator) | 0.6079434523809524 | 2915 / 40 |  |
| support windows with H_w <= m | Top-1 ADE |  | all | count | 699 | 2455 / 40 |  |
| support windows with f_pos = 0 | Top-1 ADE |  | all | count | 699 | 2455 / 40 |  |

#### `cl155_A/T2_A2_candidate_count.csv`（`dddddf098bb26b38`，73 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 32.37626436615604 | 2455 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 52.73727671580464 | 2455 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 35.96981113605535 | 2432 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 57.23259267205583 | 2432 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 39.90795162145344 | 2367 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 61.861149513692695 | 2367 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 44.810478278956616 | 2238 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 66.16395919118067 | 2238 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 51.243555603507204 | 1995 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 73.9504734238462 | 1995 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 1445 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 28.986852559738036 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 51.15664125884445 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 33.17700510184328 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 55.507384753366296 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 37.481491386196666 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 59.85419373335176 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 42.57517543719731 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 65.24208768405748 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 49.20858066809363 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 72.43434834950622 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 1445 / 40 |  |
| common support (L_w >= 32): H with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 69.59237842300891 | 1445 / 40 |  |
| common support (L_w >= 32): W with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 92.18814225136151 | 1445 / 40 |  |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c1 | 50.52551330922305 | 1445 / 40 | numpy.quantile linear at 1/3 |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c2 | 350.93174464145864 | 1445 / 40 | numpy.quantile linear at 2/3 |
| S0 tertile layer | Top-1 ADE |  | S0 < c1 | windows | 482 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 1.424473043116742 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 7.7321811381940035 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 1.623302470227486 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 8.230654510356882 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 1.79894531229617 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 8.690164311204358 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 1.966330289786325 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 9.315907300103714 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 2.1503151811925636 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 10.132804554922068 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 2.3359466988567514 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 11.317094422725141 | 482 / 36 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 2.4595387198465843 | 482 / 36 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 12.81723230142891 | 482 / 36 |  |
| S0 tertile layer | Top-1 ADE |  | c1 <= S0 < c2 | windows | 481 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 23.255360438275883 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 68.39115756004384 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 27.208745267543183 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 74.03409109532028 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 31.199537601580356 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 79.71951554851847 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 35.628628556299894 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 86.99586749521599 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 40.67655750465828 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 96.94477593566323 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 47.167470073057956 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 109.92361266577944 | 481 / 38 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 53.75457475893923 | 481 / 38 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 126.28097054973391 | 481 / 38 |  |
| S0 tertile layer | Top-1 ADE |  | S0 >= c2 | windows | 482 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 67.02230597916703 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 83.27136626868575 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 74.79888865819768 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 89.95798492949767 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 83.19996291520431 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 96.21842117568616 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 93.54807998997157 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 103.74619023876981 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 109.71582167759739 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 113.70057237094825 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 131.06665794632121 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 126.97860491087364 | 482 / 38 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 163.12648384024507 | 482 / 38 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 142.74331298951884 | 482 / 38 |  |

#### `cl155_A/T3_A3_optimal_action.csv`（`a90f98385b9e85be`，26 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| G_del(o*) | Top-1 ADE | (ii) | all | day-equal mean | 24.307551801616263 | 2915 / 40 | 0 when H_w <= 0 or L_w = 0 |
| G_fill(o*, i*) | Top-1 ADE | (ii) | all | day-equal mean | 33.04619136320389 | 2915 / 40 | 0 when H_w <= 0 or L_w = 0 |
| class G_del > 0, G_fill > 0 | Top-1 ADE |  | ++ | windows (among H_w > 0) | 2194 | 2455 / 40 |  |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | contribution to H-bar (day-equal mean, others 0) | 51.156274012680875 | 2915 / 40 |  |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | share of H-bar | 0.8919430745029262 | 2915 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE |  | +- | windows (among H_w > 0) | 50 | 2455 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | contribution to H-bar (day-equal mean, others 0) | 0.753871086043887 | 2915 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | share of H-bar | 0.013144235135228265 | 2915 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE |  | -+ | windows (among H_w > 0) | 211 | 2455 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | contribution to H-bar (day-equal mean, others 0) | 5.443598066095392 | 2915 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | share of H-bar | 0.09491269036184558 | 2915 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE |  | -- | windows (among H_w > 0) | 0 | 2455 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | contribution to H-bar (day-equal mean, others 0) | 0.0 | 2915 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | share of H-bar | 0.0 | 2915 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | count | 1896 | 2455 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (window count ratio) | 0.7723014256619145 | 2455 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7792152752099644 | 2455 / 40 |  |
| R_w (best row mean) | Top-1 ADE | (ii) | all | day-equal mean | 27.210628674455744 | 2915 / 40 |  |
| R_w (best row mean) | Top-1 ADE | (i) | all | day-equal mean | 31.328267218208858 | 2455 / 40 |  |
| C_w (best column mean) | Top-1 ADE | (ii) | all | day-equal mean | 31.557600483827667 | 2915 / 40 |  |
| C_w (best column mean) | Top-1 ADE | (i) | all | day-equal mean | 34.09162982407632 | 2455 / 40 |  |
| R-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.47443509652472515 | 2915 / 40 |  |
| C-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5502273913167115 | 2915 / 40 |  |
| mean of D(o*, i) over i (row of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 27.903103676238395 | 2455 / 40 | not clipped |
| mean of D(o, i*) over o (column of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 29.67885709166193 | 2455 / 40 | not clipped |

#### `cl155_A/T4_A4_cross_metric.csv`（`db19b21e9ee4531a`，35 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| best swap under Top-1 ADE | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under Top-1 ADE | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | prob-weighted ADE |  | all | windows with gain < 0 | 763 | 2915 / 40 |  |
| best swap under Top-1 ADE | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | minADE@6 |  | all | windows with gain < 0 | 612 | 2915 / 40 |  |
| best swap under Top-1 ADE | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best swap under prob-weighted ADE | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | Top-1 ADE |  | all | windows with gain < 0 | 727 | 2915 / 40 |  |
| best swap under prob-weighted ADE | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | prob-weighted ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under prob-weighted ADE | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | minADE@6 |  | all | windows with gain < 0 | 945 | 2915 / 40 |  |
| best swap under prob-weighted ADE | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best swap under minADE@6 | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | Top-1 ADE |  | all | windows with gain < 0 | 695 | 2915 / 40 |  |
| best swap under minADE@6 | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | prob-weighted ADE |  | all | windows with gain < 0 | 1013 | 2915 / 40 |  |
| best swap under minADE@6 | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | minADE@6 |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under minADE@6 | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 49.1597162608624 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 24.719524232135065 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 750 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 10.037325870525216 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 630 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 27.708335410948035 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 9.051664449581512 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 689 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 4.642684757024014 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 681 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | - |  | all | windows without abstention | 2400 | 2915 / 40 |  |

#### `cl155_A/T5_A5_concentration.csv`（`4287fe65cb680066`，28 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H: sum of c_w = omega_w * H_w | Top-1 ADE |  | all | value | 57.35374316482015 | 2915 / 40 |  |
| H: share of H-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.16356665685045566 | 30 / 20 | k = ceil(0.01 * 2915) = 30 |
| H: share of H-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.43682784885307113 | 146 / 36 | k = ceil(0.05 * 2915) = 146 |
| H: share of H-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6202557896604963 | 292 / 38 | k = ceil(0.1 * 2915) = 292 |
| H: share of H-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8660003208996632 | 729 / 40 | k = ceil(0.25 * 2915) = 729 |
| H: windows needed to reach 50% of H-bar | Top-1 ADE |  | all | count | 187 | 2915 / 40 |  |
| H: day means | Top-1 ADE |  | all | min | 7.510758979254801 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | Q1 | 46.50593415155015 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | median | 59.29609772787314 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | Q3 | 72.72827008804664 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | max | 119.8277690627428 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: share of H-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21519750856239778 | 2915 / 40 |  |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | min | 55.751845064873415 | 2915 / 39 |  |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | max | 58.63176840034747 | 2915 / 39 |  |
| W: sum of c_w = omega_w * W_w | Top-1 ADE |  | all | value | 78.66975550896936 | 2915 / 40 |  |
| W: share of W-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.19812280717897793 | 30 / 20 | k = ceil(0.01 * 2915) = 30 |
| W: share of W-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.4640322517844678 | 146 / 36 | k = ceil(0.05 * 2915) = 146 |
| W: share of W-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6415330160387613 | 292 / 40 | k = ceil(0.1 * 2915) = 292 |
| W: share of W-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8707243633469439 | 729 / 40 | k = ceil(0.25 * 2915) = 729 |
| W: windows needed to reach 50% of W-bar | Top-1 ADE |  | all | count | 170 | 2915 / 40 |  |
| W: day means | Top-1 ADE |  | all | min | 8.419656372940356 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | Q1 | 57.14067162537374 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | median | 84.69570423704144 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | Q3 | 103.57195783533956 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | max | 150.6119874191798 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: share of W-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21080864967555257 | 2915 / 40 |  |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | min | 76.82508289588704 | 2915 / 39 |  |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | max | 80.47104010220087 | 2915 / 39 |  |

#### `cl155_A/T6_extreme_cases.csv`（`5a76ee00355ed592`，60 行，全部列）

| group | rank | rank_value | window_id | L_w | n_occ | v0_mps | o_slot | o_id | i_id | J_S0_mm | J_a_mm | D_mm | top1_switch | G_del_mm | G_fill_mm | o_hist_valid_frames | o_anchor_valid | o_anchor_dist_m | i_hist_valid_frames | i_anchor_valid | i_anchor_dist_m | check_i_not_in_S0 | check_i_in_candidates | check_o_slot_occupied |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| largest H_w: optimal swap | 1 | 1493.597071074898 | 2021.06.15.15.06.36_veh-47\|1623784379999614\|ego | 156 | 14 | 5.32817081479645 | 1 | 131314fa79c057a9 | 25bbd59d1eb75fd5 | 1637.5906887926537 | 143.9936177177559 | 1493.597071074898 | 1 | 7.792823094554706 | 1485.804247980343 | 21 | 1 | 3.510382143974342 | 21 | 1 | 14.495192035058793 | 1 | 1 | 1 |
| largest H_w: optimal swap | 2 | 1386.631190250463 | 2021.05.13.23.44.53_veh-35\|1620950460001089\|ego | 96 | 14 | 11.054817674774199 | 6 | 2937affc680a5041 | 55445bf2a9535cf0 | 1664.8550094104949 | 278.2238191600317 | 1386.631190250463 | 0 | 33.60788960088939 | 1353.0233006495737 | 21 | 1 | 12.37568105345765 | 21 | 1 | 30.395276275853696 | 1 | 1 | 1 |
| largest H_w: optimal swap | 3 | 1192.3436646636806 | 2021.06.15.15.06.36_veh-47\|1623785474999559\|ego | 146 | 14 | 4.1036541185505655 | 10 | 322ac8ffbc9d53c7 | 18452e513bdd57ff | 1714.1569049403624 | 521.813240276682 | 1192.3436646636806 | 1 | 326.8656177309599 | 865.4780469327205 | 21 | 1 | 11.629751838042981 | 21 | 1 | 15.225838681205223 | 1 | 1 | 1 |
| largest H_w: optimal swap | 4 | 1109.292885891798 | 2021.06.01.18.47.18_veh-35\|1622588190000230\|ego | 164 | 14 | 10.506435656101353 | 7 | f2788e693a845567 | eac56769e1aa5a51 | 2402.627974657086 | 1293.3350887652878 | 1109.292885891798 | 0 | 67.20359735887178 | 1042.0892885329263 | 21 | 1 | 15.55257887040353 | 21 | 1 | 25.353732526508413 | 1 | 1 | 1 |
| largest H_w: optimal swap | 5 | 1070.2353370849014 | 2021.10.13.17.44.34_veh-28\|1634148345000169\|ego | 160 | 14 | 6.123469167567053 | 1 | 7db446e507615009 | 893c05c81a365aad | 1149.3634837638267 | 79.1281466789253 | 1070.2353370849014 | 1 | 6.287757379791401 | 1063.94757970511 | 21 | 1 | 3.979082439544076 | 21 | 1 | 18.20917370351387 | 1 | 1 | 1 |
| largest H_w: optimal swap | 6 | 953.8149451633876 | 2021.05.13.23.44.53_veh-35\|1620950534999910\|ego | 74 | 14 | 1.8774323831852606 | 14 | 2a84bf53234f5898 | 3754b812b4615a67 | 1591.460224034598 | 637.6452788712104 | 953.8149451633876 | 1 | 22.07578178742574 | 931.7391633759619 | 21 | 1 | 12.177028123021882 | 21 | 1 | 25.433250471649757 | 1 | 1 | 1 |
| largest H_w: optimal swap | 7 | 935.8407964330487 | 2021.09.20.17.01.23_veh-08\|1632158445000193\|ego | 34 | 14 | 2.687761199516994 | 12 | 1f1a67b4acfd5dc9 | 78ba7fde53565b9d | 1821.5954788216147 | 885.754682388566 | 935.8407964330487 | 0 | 728.7856264391389 | 207.05516999390977 | 21 | 1 | 29.333821090219605 | 15 | 1 | 63.77518470187439 | 1 | 1 | 1 |
| largest H_w: optimal swap | 8 | 882.1671625588383 | 2021.08.19.19.03.27_veh-45\|1629402419999983\|ego | 15 | 14 | 1.14701686516588 | 12 | d205ebd8e90452e0 | 4c32936942535b14 | 2679.3158682773737 | 1797.1487057185354 | 882.1671625588383 | 1 | 688.5267779690537 | 193.64038458978462 | 21 | 1 | 31.24374395802289 | 21 | 1 | 74.73693692600204 | 1 | 1 | 1 |
| largest H_w: optimal swap | 9 | 821.3618112781121 | 2021.06.28.15.07.02_veh-35\|1624893495000136\|ego | 9 | 14 | 7.255470101494747 | 4 | 6623b25856585d4a | ca9602da1eab5f0a | 901.7896821832833 | 80.4278709051712 | 821.3618112781121 | 0 | 813.8892786001933 | 7.472532677918764 | 21 | 1 | 24.405917376998822 | 12 | 1 | 70.50145593790974 | 1 | 1 | 1 |
| largest H_w: optimal swap | 10 | 724.2700838099315 | 2021.10.05.13.49.59_veh-28\|1633442820000226\|ego | 10 | 14 | 7.948164089893246 | 14 | a1debc2481d95394 | f74b42857db95557 | 1123.3928807719474 | 399.1227969620158 | 724.2700838099315 | 1 | 708.2428557335944 | 16.027228076337167 | 21 | 1 | 29.599885838505685 | 7 | 1 | 59.50593643486173 | 1 | 1 | 1 |
| largest H_w: optimal swap | 11 | 720.0790764106835 | 2021.07.06.18.22.12_veh-35\|1625596379999883\|ego | 101 | 14 | 0.011854102258550816 | 5 | 58d751240384532b | 3f19e3ba3a395dea | 1312.1239231113557 | 592.0448467006722 | 720.0790764106835 | 1 | 0.21982361877735457 | 719.8592527919061 | 3 | 1 | 5.477955555997779 | 21 | 1 | 10.421309547437435 | 1 | 1 | 1 |
| largest H_w: optimal swap | 12 | 712.6283958108546 | 2021.10.05.18.36.26_veh-28\|1633459949999942\|ego | 19 | 14 | 2.1580909940387567 | 3 | f739075d244c57cc | 11d6120966d754ae | 1053.315679416239 | 340.6872836053843 | 712.6283958108546 | 1 | -280.4898265552399 | 993.1182223660945 | 21 | 1 | 9.460746863235007 | 21 | 1 | 20.581021773864205 | 1 | 1 | 1 |
| largest H_w: optimal swap | 13 | 707.0377322159216 | 2021.06.04.16.32.45_veh-16\|1622840579999778\|ego | 66 | 14 | 5.1829649357314835 | 6 | 4d232f07976c5d7a | 19b7115e39ee51b8 | 1022.6715574240666 | 315.633825208145 | 707.0377322159216 | 1 | 26.422501220415256 | 680.6152309955063 | 8 | 1 | 8.961180954723025 | 21 | 1 | 32.21445745585387 | 1 | 1 | 1 |
| largest H_w: optimal swap | 14 | 699.460865688724 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 5 | dfb0cc272678571c | fadb72d3f1e65cdb | 862.7505016595983 | 163.28963597087431 | 699.460865688724 | 0 | -1466.5666676441483 | 2166.0275333328723 | 21 | 1 | 8.840647548526501 | 21 | 1 | 17.933371780694916 | 1 | 1 | 1 |
| largest H_w: optimal swap | 15 | 682.8797487074469 | 2021.06.12.11.48.53_veh-35\|1623513645000272\|ego | 41 | 14 | 12.595161070354083 | 1 | 8525eeb83c6e5c08 | b0653034d8e35ace | 870.7292659993774 | 187.84951729193057 | 682.8797487074469 | 0 | 34.431173949390654 | 648.4485747580561 | 21 | 1 | 5.723059448710496 | 21 | 1 | 28.64175539424996 | 1 | 1 | 1 |
| largest H_w: optimal swap | 16 | 678.1822136913505 | 2021.10.13.17.10.30_veh-28\|1634146064999652\|ego | 45 | 14 | 8.973751818930532 | 6 | 3c4c59b5fc4d594c | ee46bb951cfa5133 | 849.0634966761002 | 170.88128298474962 | 678.1822136913505 | 0 | 18.98166072448089 | 659.2005529668696 | 21 | 1 | 13.417015336718793 | 21 | 1 | 32.46755505271372 | 1 | 1 | 1 |
| largest H_w: optimal swap | 17 | 677.1419669872811 | 2021.06.30.17.59.22_veh-38\|1625078894999838\|ego | 39 | 14 | 0.5691850293879486 | 3 | fb0cb12f590c5518 | e0a5048074305eb8 | 946.337893401662 | 269.1959264143809 | 677.1419669872811 | 0 | 639.7311940740346 | 37.41077291324643 | 21 | 1 | 10.361572615040483 | 21 | 1 | 49.32583324371688 | 1 | 1 | 1 |
| largest H_w: optimal swap | 18 | 674.3006759403615 | 2021.09.20.14.04.18_veh-08\|1632148904999680\|ego | 1 | 14 | 0.6495817773433076 | 1 | 4f51a5e770815b2a | 3d5cfa9e28185022 | 1764.173848288576 | 1089.8731723482144 | 674.3006759403615 | 1 | 669.0620866689912 | 5.2385892713703015 | 21 | 1 | 4.180287856081502 | 4 | 0 |  | 1 | 1 | 1 |
| largest H_w: optimal swap | 19 | 672.5995030209116 | 2021.06.12.19.12.40_veh-35\|1623543915000357\|ego | 101 | 14 | 9.475137804258818 | 14 | 7283bdd752a45a5e | 670567071c065875 | 1287.8203682041778 | 615.2208651832663 | 672.5995030209116 | 0 | 26.168125436455057 | 646.4313775844565 | 21 | 1 | 17.602398248774204 | 21 | 1 | 21.369157897512913 | 1 | 1 | 1 |
| largest H_w: optimal swap | 20 | 672.0506217769764 | 2021.06.17.14.05.18_veh-38\|1623956024999851\|ego | 116 | 14 | 0.6282577985250839 | 13 | 8d97fbbd291852a2 | f8e50ae0466d557f | 1160.2419197839672 | 488.19129800699073 | 672.0506217769764 | 1 | 659.5147636627368 | 12.535858114239716 | 21 | 1 | 8.863692649582095 | 9 | 1 | 38.215676504245394 | 1 | 1 | 1 |
| largest W_w: worst swap | 1 | 2746.645794482056 | 2021.10.13.18.27.19_veh-28\|1634149830000008\|ego | 33 | 14 | 1.187688173282729 | 1 | 82f03a1382085a38 | c868df3f6f1354ed | 391.099194608628 | 3137.7449890906837 | -2746.645794482056 | 1 | -2723.0002239787887 | -23.64557050326721 | 21 | 1 | 9.061887387600166 | 21 | 1 | 48.86195160593635 | 1 | 1 | 1 |
| largest W_w: worst swap | 2 | 2028.2554416519677 | 2021.06.28.17.56.29_veh-47\|1624905764999578\|ego | 58 | 14 | 10.722574190988992 | 9 | ca815d950a9d541d | 5268323cb373533f | 1027.274456550104 | 3055.5298982020718 | -2028.2554416519677 | 1 | -2001.559504524221 | -26.695937127746674 | 21 | 1 | 26.5000687879784 | 9 | 1 | 69.0428172790523 | 1 | 1 | 1 |
| largest W_w: worst swap | 3 | 1979.1793456474493 | 2021.09.23.19.11.12_veh-28\|1632425234999573\|ego | 20 | 14 | 0.26426289354937904 | 8 | af71c6c79cb35226 | d94d9f904ee45708 | 852.8964916619697 | 2832.075837309419 | -1979.1793456474493 | 1 | -1827.7815718254492 | -151.3977738220001 | 21 | 1 | 11.150243714601444 | 12 | 1 | 47.8087739860774 | 1 | 1 | 1 |
| largest W_w: worst swap | 4 | 1655.9030680598876 | 2021.06.10.17.18.58_veh-26\|1623364724984005\|ego | 34 | 14 | 5.923089759624044 | 5 | 486cdd37cd7f5c24 | 9128d960388651b3 | 348.54792209268703 | 2004.4509901525746 | -1655.9030680598876 | 0 | -1626.4744452667321 | -29.428622793155455 | 21 | 1 | 18.118217478359835 | 21 | 1 | 63.242456279569616 | 1 | 1 | 1 |
| largest W_w: worst swap | 5 | 1648.9075441157156 | 2021.06.30.15.59.35_veh-38\|1625072939999364\|ego | 148 | 14 | 2.0249621012186108 | 5 | 97a6ed447fe551f5 | 7f8f33885a6f5281 | 445.49446781928145 | 2094.402011934997 | -1648.9075441157156 | 1 | -1238.3114518794591 | -410.5960922362565 | 21 | 1 | 10.00643555157009 | 21 | 1 | 23.278485224214172 | 1 | 1 | 1 |
| largest W_w: worst swap | 6 | 1508.883880834117 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 5 | dfb0cc272678571c | 0d5a4f3a71545293 | 862.7505016595983 | 2371.6343824937153 | -1508.883880834117 | 1 | -1466.5666676441483 | -42.3172131899687 | 21 | 1 | 8.840647548526501 | 14 | 1 | 70.92519276508456 | 1 | 1 | 1 |
| largest W_w: worst swap | 7 | 1420.1414714126274 | 2021.07.22.16.46.00_veh-17\|1626973845000708\|ego | 95 | 14 | 1.5751971336972936 | 4 | 6a0ef46c4a035b54 | ba0239d08c2d5a09 | 221.67212775312098 | 1641.8135991657484 | -1420.1414714126274 | 1 | -1407.7224846720146 | -12.418986740612809 | 21 | 1 | 9.696425259202236 | 21 | 1 | 31.562673040417835 | 1 | 1 | 1 |
| largest W_w: worst swap | 8 | 1402.356090792742 | 2021.07.10.01.40.10_veh-35\|1625885115001267\|ego | 11 | 14 | 9.096674302100906 | 8 | 2bfaf7fe4a8d57a3 | 70a3d9732db3538d | 578.6353389853318 | 1980.9914297780738 | -1402.356090792742 | 1 | -1304.299864125635 | -98.05622666710701 | 21 | 1 | 22.032786895926094 | 21 | 1 | 59.68447674884176 | 1 | 1 | 1 |
| largest W_w: worst swap | 9 | 1254.8781977862666 | 2021.06.15.12.58.55_veh-47\|1623780359999446\|ego | 35 | 14 | 1.554885343155331 | 2 | 30b488f97ade522e | 48d41edf9f5c5458 | 652.604167209447 | 1907.4823649957136 | -1254.8781977862666 | 1 | -1213.2003926634738 | -41.67780512279273 | 21 | 1 | 9.68572253003553 | 21 | 1 | 68.05186464772201 | 1 | 1 | 1 |
| largest W_w: worst swap | 10 | 1066.732378715722 | 2021.06.12.16.57.06_veh-35\|1623535230000793\|ego | 46 | 14 | 0.5832563469188282 | 3 | 521ad926ec5a537d | bc6ba29b68d153dc | 160.2089776867798 | 1226.941356402502 | -1066.732378715722 | 1 | -1059.8343856955485 | -6.897993020173544 | 21 | 1 | 8.57849046528322 | 2 | 1 | 61.86772325350786 | 1 | 1 | 1 |
| largest W_w: worst swap | 11 | 1040.8908792790571 | 2021.07.06.23.15.32_veh-35\|1625613870001613\|ego | 37 | 14 | 2.3043233295697547 | 9 | 1bbf9f8e77e05e67 | 33c5fd88ab7c5dc0 | 173.2642116675526 | 1214.1550909466098 | -1040.8908792790571 | 0 | -904.1591491338949 | -136.73173014516237 | 21 | 1 | 12.631767183279125 | 21 | 1 | 52.48596459134846 | 1 | 1 | 1 |
| largest W_w: worst swap | 12 | 1038.309924984349 | 2021.06.28.21.47.53_veh-35\|1624918920000912\|ego | 75 | 14 | 4.978906499982852 | 1 | d32d608d512c580a | bc650534aa625841 | 290.4134494673243 | 1328.7233744516732 | -1038.309924984349 | 1 | -35.937315481188534 | -1002.3726095031603 | 21 | 1 | 13.855022313884078 | 21 | 1 | 29.890417255873352 | 1 | 1 | 1 |
| largest W_w: worst swap | 13 | 1036.6479653159518 | 2021.07.23.00.10.00_veh-47\|1627003530000409\|ego | 33 | 14 | 3.2600686041258626 | 3 | b6544455fcc5528b | d637851d95235221 | 354.97146212839294 | 1391.6194274443446 | -1036.6479653159518 | 0 | -1021.6854919259918 | -14.962473389959996 | 21 | 1 | 9.905228620103637 | 21 | 1 | 52.948586729925786 | 1 | 1 | 1 |
| largest W_w: worst swap | 14 | 953.3855838847697 | 2021.10.04.15.05.57_veh-28\|1633361460000104\|ego | 10 | 14 | 2.157875343022329 | 2 | 9852c8e4b06e5803 | 9298b5c31c535264 | 110.15003165557813 | 1063.5356155403479 | -953.3855838847697 | 0 | -925.0419607551554 | -28.343623129614343 | 21 | 1 | 10.574846348914425 | 21 | 1 | 52.33873088536898 | 1 | 1 | 1 |
| largest W_w: worst swap | 15 | 953.1414419477098 | 2021.09.20.17.01.23_veh-08\|1632158445000193\|ego | 34 | 14 | 2.687761199516994 | 2 | 75f725a096345af4 | 88f9a1d44c365fec | 1821.5954788216147 | 2774.7369207693246 | -953.1414419477098 | 0 | -932.1927830436687 | -20.948658904041167 | 21 | 1 | 9.154374200490446 | 21 | 1 | 37.650663981043 | 1 | 1 | 1 |
| largest W_w: worst swap | 16 | 909.0321465019423 | 2021.08.23.18.22.47_veh-45\|1629744089999803\|ego | 21 | 14 | 6.688429717721057 | 10 | 33798a576edd5173 | af6a6fdcf6b05d3e | 66.77454648722247 | 975.8066929891647 | -909.0321465019423 | 1 | -880.7318678787188 | -28.30027862322345 | 21 | 1 | 26.59092751236528 | 21 | 1 | 42.20899233260182 | 1 | 1 | 1 |
| largest W_w: worst swap | 17 | 892.4081412511883 | 2021.09.20.14.04.18_veh-08\|1632148815000161\|ego | 14 | 14 | 5.803922289553106 | 11 | c666aa85053a53ce | b44464869d6450fa | 191.0044303843259 | 1083.4125716355143 | -892.4081412511883 | 1 | -810.4041606639965 | -82.00398058719179 | 21 | 1 | 23.854424282336122 | 21 | 1 | 38.11116129944497 | 1 | 1 | 1 |
| largest W_w: worst swap | 18 | 870.0476028411102 | 2021.07.06.23.15.32_veh-35\|1625614965001276\|ego | 16 | 14 | 1.984346884084431 | 3 | 424f2e8262995d23 | 7c44299a79f25c5e | 75.06328369572894 | 945.1108865368392 | -870.0476028411102 | 1 | -861.3344921615676 | -8.713110679542638 | 21 | 1 | 18.45519557688663 | 21 | 1 | 46.0076378261316 | 1 | 1 | 1 |
| largest W_w: worst swap | 19 | 853.1220933643547 | 2021.06.30.17.59.22_veh-38\|1625078520000456\|ego | 93 | 14 | 8.452266101054267 | 3 | a543e5213aec50a8 | 394e277433715372 | 927.6607382356581 | 1780.7828316000127 | -853.1220933643547 | 1 | -80.09387349241445 | -773.0282198719402 | 21 | 1 | 11.537155937354859 | 21 | 1 | 21.294587256414772 | 1 | 1 | 1 |
| largest W_w: worst swap | 20 | 848.0523264804806 | 2021.06.02.19.49.00_veh-38\|1622680334999922\|ego | 57 | 14 | 5.548065314981034 | 5 | 3713fad1ca925ff0 | cf42a213947e5e2a | 305.2342019138213 | 1153.286528394302 | -848.0523264804806 | 0 | -841.4948195279869 | -6.557506952493668 | 21 | 1 | 18.513219418149635 | 18 | 1 | 50.347918432663995 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 1 | 712.0887518601468 | 2021.10.05.13.49.59_veh-28\|1633442820000226\|ego | 10 | 14 | 7.948164089893246 | 14 | a1debc2481d95394 | f4a3aa0b254350e9 | 1123.3928807719474 | 411.3041289118006 | 712.0887518601468 | 1 | 708.2428557335944 | 3.8458961265523612 | 21 | 1 | 29.599885838505685 | 3 | 1 | 30.384391645020006 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 2 | 688.6164524467881 | 2021.10.05.18.36.26_veh-28\|1633459949999942\|ego | 19 | 14 | 2.1580909940387567 | 14 | bbd0001ec0c65dd9 | 11d6120966d754ae | 1053.315679416239 | 364.6992269694508 | 688.6164524467881 | 1 | -0.5398746388975724 | 689.1563270856857 | 21 | 1 | 19.824113847477935 | 21 | 1 | 20.581021773864205 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 3 | 624.4014468065911 | 2021.10.04.18.25.22_veh-28\|1633372424999980\|ego | 43 | 14 | 4.708852661946713 | 14 | a127f3acd0995f64 | 346663c3a0e158f2 | 297.6404416081143 | 922.0418884147055 | -624.4014468065911 | 0 | -631.8758059729672 | 7.474359166376075 | 21 | 1 | 17.323975440675035 | 21 | 1 | 17.966771199985395 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 4 | 439.3611795276459 | 2021.06.29.14.49.56_veh-38\|1624978844999675\|ego | 20 | 14 | 12.883951224414254 | 14 | 11714859967153b2 | fe887ae671035177 | 272.16685674430227 | 711.5280362719482 | -439.3611795276459 | 0 | 2.094853081167855 | -441.45603260881376 | 5 | 1 | 46.47284098599626 | 21 | 1 | 46.55361980369478 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 5 | 397.94519081442945 | 2021.07.22.16.46.00_veh-17\|1626973425000624\|ego | 101 | 14 | 6.229383312128073 | 14 | 8e8538d15685564b | 0aaa206ac1db5541 | 857.4671927847261 | 459.5220019702966 | 397.94519081442945 | 0 | 8.751268065897534 | 389.1939227485319 | 21 | 1 | 14.482159357284234 | 21 | 1 | 15.054529540527538 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 6 | 360.6547426792967 | 2021.05.13.22.14.41_veh-35\|1620947235001024\|ego | 50 | 14 | 9.424455653348021 | 14 | c24f5ed882845558 | 69e32d3869785d0d | 319.0464211427546 | 679.7011638220513 | -360.6547426792967 | 0 | 0.40405185436372903 | -361.05879453366043 | 8 | 1 | 24.53699645733008 | 21 | 1 | 27.815556529432747 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 7 | 317.1321658128179 | 2021.06.02.14.43.48_veh-38\|1622662514999848\|ego | 18 | 14 | 12.866656307138989 | 14 | 2edd89dac89c5dac | e3eb068b309552e0 | 232.60607315964296 | 549.7382389724609 | -317.1321658128179 | 0 | -308.4753721251021 | -8.656793687715776 | 21 | 1 | 63.733261946098835 | 21 | 1 | 73.88569577011981 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 8 | 313.73815271948797 | 2021.09.20.20.32.00_veh-08\|1632171989999795\|ego | 23 | 14 | 3.1208195446998968 | 14 | 5475c5b829d05f3a | b009ca07192351cd | 512.4931009161705 | 198.75494819668253 | 313.73815271948797 | 1 | 307.3916410915309 | 6.346511627957085 | 21 | 1 | 35.94683959944323 | 21 | 1 | 38.726123211415775 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 9 | 283.5531700965506 | 2021.06.10.17.18.58_veh-26\|1623360194987529\|ego | 44 | 14 | 0.5447311167350966 | 14 | 7a64561d47ba5e7b | f14612e253cb5328 | 989.1312722055548 | 705.5781021090041 | 283.5531700965506 | 1 | 279.22186197664234 | 4.331308119908272 | 21 | 1 | 15.119442797556498 | 21 | 1 | 17.251840206322203 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 10 | 282.98267716197427 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 14 | 6691d41f3aec5397 | fadb72d3f1e65cdb | 862.7505016595983 | 579.767824497624 | 282.98267716197427 | 0 | -16.227124547985454 | 299.2098017099597 | 21 | 1 | 16.039914973897332 | 21 | 1 | 17.933371780694916 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 11 | 274.69316708646204 | 2021.06.15.14.48.10_veh-38\|1623784664999746\|ego | 29 | 14 | 9.580830511460103 | 14 | 269ab862b14f5847 | f1d4aec24d595aba | 1096.3352701635456 | 821.6421030770836 | 274.69316708646204 | 1 | 284.52980246945026 | -9.83663538298822 | 21 | 1 | 55.29356142006658 | 21 | 1 | 56.09996420445234 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 12 | 271.68424891102933 | 2021.09.30.07.13.28_veh-50\|1632986790000105\|ego | 25 | 14 | 1.4219058817134878 | 14 | 45d097c6befb55f0 | 4dbc47fb9ed55389 | 356.1256289790301 | 84.44138006800081 | 271.68424891102933 | 1 | 267.52196748652875 | 4.162281424500577 | 21 | 1 | 28.81489908779509 | 14 | 1 | 29.007400816992103 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 13 | 268.1782227596235 | 2021.06.30.17.59.22_veh-38\|1625077770000428\|ego | 123 | 14 | 4.413621739059503 | 14 | 6fa76f5497ed5aae | 0743002a26295d8a | 572.5180152997597 | 304.33979254013616 | 268.1782227596235 | 1 | 256.8834013957778 | 11.2948213638457 | 21 | 1 | 19.889417305652653 | 21 | 1 | 20.4604070628383 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 14 | 259.42125450342166 | 2021.06.10.17.18.58_veh-26\|1623365024987116\|ego | 173 | 14 | 2.787416306810334 | 14 | 341b4ed6ed975fb5 | 0327c2a3cb1f58b6 | 423.42278154522506 | 164.00152704180337 | 259.42125450342166 | 0 | 236.4443051900888 | 22.97694931333288 | 21 | 1 | 15.239403895114313 | 21 | 1 | 15.74759862560551 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 15 | 257.99380515999917 | 2021.06.10.14.13.54_veh-26\|1623350894985681\|ego | 21 | 14 | 7.098411429773502 | 14 | 4dd4a75d335e5ef2 | da066c4b123f5a26 | 580.9585967114389 | 838.952401871438 | -257.99380515999917 | 0 | -10.375266670193241 | -247.61853848980593 | 21 | 1 | 42.884924158148024 | 21 | 1 | 44.744867532294016 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 16 | 249.75514931744567 | 2021.07.22.17.54.22_veh-17\|1626977189999835\|ego | 39 | 14 | 12.531009051444808 | 14 | 72b57a340a39514f | 4c4337731efd5090 | 764.1592713340361 | 1013.9144206514818 | -249.75514931744567 | 0 | 0.9110911157818009 | -250.66624043322747 | 9 | 1 | 41.44132434077211 | 21 | 1 | 42.19872437452299 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 17 | 230.66057315589018 | 2021.06.30.16.57.14_veh-12\|1625076705000064\|ego | 80 | 14 | 6.864615142255866 | 14 | 45a4ea365fb35a0e | edbb0a5f22025588 | 503.1844251672356 | 733.8449983231258 | -230.66057315589018 | 1 | -5.662966518346195 | -224.99760663754398 | 21 | 1 | 34.74519359559142 | 21 | 1 | 35.68071083066018 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 18 | 227.64635918917725 | 2021.10.04.04.10.37_veh-49\|1633321785000537\|ego | 16 | 14 | 1.6394985391809882 | 14 | c26684e9ddc55f11 | c2e0febc08e256b7 | 511.787171880078 | 284.14081269090076 | 227.64635918917725 | 1 | 223.22732550283496 | 4.4190336863422885 | 21 | 1 | 46.6637250560927 | 21 | 1 | 48.259431429191636 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 19 | 226.2083568646839 | 2021.06.01.16.57.36_veh-35\|1622581755001328\|ego | 36 | 14 | 2.2305393065914654 | 14 | e5c1465fb2165de2 | dbcf87c1fb0150f9 | 243.33995266301932 | 469.5483095277032 | -226.2083568646839 | 0 | -233.32620466492986 | 7.117847800245954 | 21 | 1 | 23.049176833034306 | 21 | 1 | 28.98523280536107 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 20 | 223.25309398101155 | 2021.05.13.23.44.53_veh-35\|1620951224999850\|ego | 133 | 14 | 8.569067594144942 | 14 | 5b628a3ce0595f93 | 06a91711bdbb5552 | 561.6732498624125 | 338.42015588140094 | 223.25309398101155 | 0 | 207.15124251729344 | 16.101851463718106 | 21 | 1 | 19.20355354060396 | 21 | 1 | 22.87723680722832 | 1 | 1 | 1 |

#### `cl158_A/T1_A_swap_vs_deletion.csv`（`731750b808013dc8`，39 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| Hd-bar (policy-legal deletions) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 27.708335410948035 | 2915 / 40 |  |
| Hc-bar = mean of max(H_w, Hd_w) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.3839735681561 | 2915 / 40 |  |
| mean of (H_w - Hd_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 29.675638157208073 | 2915 / 40 |  |
| mean of (Hd_w - H_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 0.03023040333595254 | 2915 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 1474 | 2455 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.6004073319755601 | 2455 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.5874268467265551 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 8 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.003258655804480652 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.0024816176470588234 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 276 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.11242362525458248 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.11962102270466932 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 697 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.2839103869653768 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.2904705129217168 | 2455 / 40 |  |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | min | -15.016605292374834 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q1 | 0.5514447498995332 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | median | 7.352095892915145 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q3 | 23.394020545096495 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | max | 1485.8042479803432 | 2455 / 40 | window distribution, numpy.quantile linear |
| H-bar | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 57.35374316482015 | 2915 / 40 | H_w = 0 on N_w <= 14 |
| Hd_all-bar (all-slot deletion reference) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 30.966974950827193 | 2915 / 40 | n_occ = 0 -> 0 |
| Hc_all-bar = mean of max(H_w, Hd_all_w) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 60.64261310803526 | 2915 / 40 |  |
| mean of (H_w - Hd_all_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 29.675638157208073 | 2915 / 40 |  |
| mean of (Hd_all_w - H_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 3.28886994321511 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 1474 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.5056603773584906 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.5126428571428572 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 307 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.10531732418524871 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.08724702380952382 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 276 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.09468267581475129 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.09380059523809524 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 858 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.2943396226415094 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.3063095238095238 | 2915 / 40 |  |

#### `cl158_A/T2_B_worst_swap.csv`（`07fd0513207876da`，67 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| W-bar | Top-1 ADE | (ii) | all | day-equal mean | 78.66975550896936 | 2915 / 40 |  |
| W-bar | Top-1 ADE | (i) | all | day-equal mean | 85.73003763167935 | 2455 / 40 |  |
| windows with W_w > 0 | Top-1 ADE |  | all | windows | 2455 | 2455 / 40 |  |
| support windows with W_w = 0 | Top-1 ADE |  | all | windows | 0 | 0 / 0 |  |
| -G_del(o-) | Top-1 ADE | (ii) | all | day-equal mean | 45.85197580691351 | 2915 / 40 | 0 when W_w = 0 or N_w <= 14 |
| -G_fill(o-, i-) | Top-1 ADE | (ii) | all | day-equal mean | 32.81777970205585 | 2915 / 40 | 0 when W_w = 0 or N_w <= 14 |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | -- | windows (among W_w > 0) | 2194 | 2194 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | contribution to W-bar (day-equal mean, others 0) | 73.78288796546744 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | share of W-bar | 0.9378812415027176 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | -+ | windows (among W_w > 0) | 69 | 69 / 26 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | contribution to W-bar (day-equal mean, others 0) | 0.7288334662349769 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | share of W-bar | 0.009264468429063321 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | +- | windows (among W_w > 0) | 192 | 192 / 39 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | contribution to W-bar (day-equal mean, others 0) | 4.158034077266948 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | share of W-bar | 0.05285429006821915 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | ++ | windows (among W_w > 0) | 0 | 0 / 0 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | contribution to W-bar (day-equal mean, others 0) | 0.0 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | share of W-bar | 0.0 | 2915 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | count | 1924 | 2455 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (window count ratio) | 0.7837067209775967 | 2455 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7772941887268443 | 2455 / 40 |  |
| R-_w (worst row mean) | Top-1 ADE | (ii) | all | day-equal mean | 46.987731760954055 | 2915 / 40 |  |
| R-_w (worst row mean) | Top-1 ADE | (i) | all | day-equal mean | 51.56190335026705 | 2455 / 40 |  |
| C-_w (worst column mean) | Top-1 ADE | (ii) | all | day-equal mean | 30.57156893431387 | 2915 / 40 |  |
| C-_w (worst column mean) | Top-1 ADE | (i) | all | day-equal mean | 33.35048339218962 | 2455 / 40 |  |
| R-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5972782228310961 | 2915 / 40 |  |
| C-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.388606380387547 | 2915 / 40 |  |
| R-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.6014450101117611 | 2455 / 40 |  |
| C-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.389017482244354 | 2455 / 40 |  |
| worst deletion row: windows | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | windows | 1585 | 1585 / 40 |  |
| worst deletion row: -G_del(o_d) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 83.78076560678394 | 1585 / 40 |  |
| worst deletion row: mean over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 3.0755388175504104 | 1585 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) > m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.34328302814516765 | 1585 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.13861386138613863 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.31521739130434784 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.5 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.25011138961614 | 1585 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.09090909090909091 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.2127659574468085 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.3829787234042553 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.1489977941707576 | 1585 / 40 |  |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.07142857142857142 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.24324324324324326 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1585 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: max over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 65.26821697496044 | 1585 / 40 |  |
| best deletion row: windows | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | windows | 1521 | 1521 / 40 |  |
| best deletion row: G_del(o_b) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 52.32308478832569 | 1521 / 40 |  |
| best deletion row: mean over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -2.0728499950469383 | 1521 / 40 |  |
| best deletion row: share of i with G_fill(o_b, i) < -m | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.2999686218917187 | 1521 / 40 |  |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.10869565217391304 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.2542372881355932 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.4583333333333333 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.14154720459214704 | 1521 / 40 |  |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.0 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.07142857142857142 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.23529411764705882 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1521 / 40 | window distribution, numpy.quantile linear |
| best deletion row: min over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -56.19826944187789 | 1521 / 40 |  |

#### `cl158_A/T3_C_constrained_headroom.csv`（`afdb0dd703a4dacf`，99 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| S0 prob-weighted ADE | prob-weighted ADE | all windows | all | day-equal mean | 416.1884522451708 | 2915 / 40 |  |
| S0 minADE@6 | minADE@6 | all windows | all | day-equal mean | 123.62276771990908 | 2915 / 40 |  |
| tolerance (a) | prob-weighted ADE |  | all | eps_pw | 0.0 | 2915 / 40 |  |
| tolerance (a) | minADE@6 |  | all | eps_min | 0.0 | 2915 / 40 |  |
| tolerance (b) | prob-weighted ADE |  | all | eps_pw | 3.2495481599264364 | 2915 / 40 |  |
| tolerance (b) | minADE@6 |  | all | eps_min | 3.2495481599264364 | 2915 / 40 |  |
| tolerance (c) | prob-weighted ADE |  | all | eps_pw | 4.161884522451708 | 2915 / 40 |  |
| tolerance (c) | minADE@6 |  | all | eps_min | 1.2362276771990908 | 2915 / 40 |  |
| no constraint | Top-1 ADE | (ii) | none | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 54.674476368366456 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | ratio of means | 0.9532852321642868 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 36.735539111774315 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 10.7285153845814 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2453 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 1692 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2152 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (a) | count | 73 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 55.034238214520585 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | ratio of means | 0.9595579151018288 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 36.01151915195915 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 10.739063376979617 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2455 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 1808 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2268 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (b) | count | 58 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (b) | count | 0 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 55.075705652376406 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | ratio of means | 0.9602809269850576 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 35.859042540787264 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 10.756351799619114 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2455 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 1832 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2292 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (c) | count | 54 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (c) | count | 0 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 44.81496608855874 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | ratio of means | 0.7813782259995108 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 22.086431377034085 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 16.824190067841663 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (a) | count | 2448 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (a) | count | 1843 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (a) | count | 2303 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (a) | count | 69 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (a) | count | 7 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 46.38117658960709 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | ratio of means | 0.8086861298018391 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 21.999845704355394 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 16.296395416581863 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (b) | count | 2454 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (b) | count | 1992 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (b) | count | 2452 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (b) | count | 6 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (b) | count | 1 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 45.65440989046977 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | ratio of means | 0.79601447736847 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 21.91159201923871 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 16.614347421522616 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (c) | count | 2452 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (c) | count | 1935 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (c) | count | 2395 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (c) | count | 23 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (c) | count | 3 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 42.79866007359979 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | ratio of means | 0.7462226127178354 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 31.73964439190663 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 16.076800045737187 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 2439 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1248 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1708 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 128 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 16 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 44.53403626189871 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | ratio of means | 0.7764800308485387 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 31.869339418308567 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 15.636560547944821 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 2454 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1399 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1859 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 66 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 43.847095085985075 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | ratio of means | 0.7645027624435883 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 31.400075095926503 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 15.984794842513997 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 2452 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1385 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1845 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 79 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 3 | 2915 / 40 |  |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 2915 / 40 | abstention = 0 |

### 读法乙（m = B）


#### `cl155_B/T1_A1_good_action_width.csv`（`56136edf03a57363`，51 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| f_pos | Top-1 ADE | (i) | all | day-equal mean | 0.2299437278451227 | 2455 / 40 | support windows |
| f_neg | Top-1 ADE | (i) | all | day-equal mean | 0.2324317571434377 | 2455 / 40 | support windows |
| f_mid | Top-1 ADE | (i) | all | day-equal mean | 0.5376245150114396 | 2455 / 40 | support windows |
| gap | Top-1 ADE | (i) | all | day-equal mean | 4.162105568568361 | 2455 / 40 | support windows |
| q10 | Top-1 ADE | (i) | all | day-equal mean | -17.76090210095881 | 2455 / 40 | support windows |
| q50 | Top-1 ADE | (i) | all | day-equal mean | 0.07210387428056404 | 2455 / 40 | support windows |
| q90 | Top-1 ADE | (i) | all | day-equal mean | 16.0676005308215 | 2455 / 40 | support windows |
| q99 | Top-1 ADE | (i) | all | day-equal mean | 51.89151518714973 | 2455 / 40 | support windows |
| f_90 | Top-1 ADE | (i) | all | day-equal mean | 0.020995833065613586 | 1763 / 40 | windows with H_w > m |
| f_50 | Top-1 ADE | (i) | all | day-equal mean | 0.08021371471081488 | 1763 / 40 | windows with H_w > m |
| n_90 | Top-1 ADE | (i) | all | day-equal mean | 8.284547598016735 | 1763 / 40 | windows with H_w > m |
| n_50 | Top-1 ADE | (i) | all | day-equal mean | 40.09083621557393 | 1763 / 40 | windows with H_w > m |
| rel_gap | Top-1 ADE | (i) | all | day-equal mean | 0.07571153549369414 | 1763 / 40 | windows with H_w > m |
| f_pos distribution | Top-1 ADE | (i) | all | min | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | median | 0.21957671957671956 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | Q3 | 0.3843046776232617 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_pos distribution | Top-1 ADE | (i) | all | max | 0.8571428571428571 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | min | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | median | 0.23214285714285715 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | Q3 | 0.3923992673992674 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_neg distribution | Top-1 ADE | (i) | all | max | 0.9285714285714286 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | min | 9.381621168813581e-07 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | Q1 | 0.05668272549339215 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | median | 0.4985268878653244 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | Q3 | 2.7175755983080307 | 2455 / 40 | window distribution, numpy.quantile linear |
| gap distribution | Top-1 ADE | (i) | all | max | 466.05885200366504 | 2455 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | min | 0.0003232062055591467 | 1763 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | Q1 | 0.0035714285714285713 | 1763 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | median | 0.009453781512605041 | 1763 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | Q3 | 0.025105340173833323 | 1763 / 40 | window distribution, numpy.quantile linear |
| f_90 distribution | Top-1 ADE | (i) | all | max | 0.4166666666666667 | 1763 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | min | 1.0 | 1763 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | Q1 | 2.0 | 1763 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | median | 4.0 | 1763 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | Q3 | 11.0 | 1763 / 40 | window distribution, numpy.quantile linear |
| n_90 distribution | Top-1 ADE | (i) | all | max | 182.0 | 1763 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | min | 8.18731208532088e-08 | 1763 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | Q1 | 0.00992982857246053 | 1763 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | median | 0.03588433657015367 | 1763 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | Q3 | 0.09377595129873725 | 1763 / 40 | window distribution, numpy.quantile linear |
| rel_gap distribution | Top-1 ADE | (i) | all | max | 1.0306296181547916 | 1763 / 40 | window distribution, numpy.quantile linear |
| H_w > m | Top-1 ADE | (i) | all | count | 1763 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (i) | all | share (window count ratio) | 0.7181262729124236 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (i) | all | share (day-equal mean of 0/1 indicator) | 0.7115283004925378 | 2455 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | count | 1763 | 2915 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | share (window count ratio) | 0.604802744425386 | 2915 / 40 |  |
| H_w > m | Top-1 ADE | (ii) | all | share (day-equal mean of 0/1 indicator) | 0.6103809523809524 | 2915 / 40 |  |
| support windows with H_w <= m | Top-1 ADE |  | all | count | 692 | 2455 / 40 |  |
| support windows with f_pos = 0 | Top-1 ADE |  | all | count | 692 | 2455 / 40 |  |

#### `cl155_B/T2_A2_candidate_count.csv`（`dddddf098bb26b38`，73 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 32.37626436615604 | 2455 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 52.73727671580464 | 2455 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 35.96981113605535 | 2432 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 57.23259267205583 | 2432 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 39.90795162145344 | 2367 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 61.861149513692695 | 2367 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 44.810478278956616 | 2238 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 66.16395919118067 | 2238 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 51.243555603507204 | 1995 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 73.9504734238462 | 1995 / 40 |  |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 1445 / 40 |  |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 28.986852559738036 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 51.15664125884445 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 33.17700510184328 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 55.507384753366296 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 37.481491386196666 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 59.85419373335176 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 42.57517543719731 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 65.24208768405748 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 49.20858066809363 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 72.43434834950622 | 1445 / 40 |  |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 1445 / 40 |  |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 1445 / 40 |  |
| common support (L_w >= 32): H with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 69.59237842300891 | 1445 / 40 |  |
| common support (L_w >= 32): W with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 92.18814225136151 | 1445 / 40 |  |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c1 | 50.52551330922305 | 1445 / 40 | numpy.quantile linear at 1/3 |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c2 | 350.93174464145864 | 1445 / 40 | numpy.quantile linear at 2/3 |
| S0 tertile layer | Top-1 ADE |  | S0 < c1 | windows | 482 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 1.424473043116742 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 7.7321811381940035 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 1.623302470227486 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 8.230654510356882 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 1.79894531229617 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 8.690164311204358 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 1.966330289786325 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 9.315907300103714 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 2.1503151811925636 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 10.132804554922068 | 482 / 36 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 2.3359466988567514 | 482 / 36 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 11.317094422725141 | 482 / 36 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 2.4595387198465843 | 482 / 36 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 12.81723230142891 | 482 / 36 |  |
| S0 tertile layer | Top-1 ADE |  | c1 <= S0 < c2 | windows | 481 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 23.255360438275883 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 68.39115756004384 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 27.208745267543183 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 74.03409109532028 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 31.199537601580356 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 79.71951554851847 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 35.628628556299894 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 86.99586749521599 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 40.67655750465828 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 96.94477593566323 | 481 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 47.167470073057956 | 481 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 109.92361266577944 | 481 / 38 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 53.75457475893923 | 481 / 38 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 126.28097054973391 | 481 / 38 |  |
| S0 tertile layer | Top-1 ADE |  | S0 >= c2 | windows | 482 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 67.02230597916703 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 83.27136626868575 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 74.79888865819768 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 89.95798492949767 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 83.19996291520431 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 96.21842117568616 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 93.54807998997157 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 103.74619023876981 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 109.71582167759739 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 113.70057237094825 | 482 / 38 |  |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 131.06665794632121 | 482 / 38 |  |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 126.97860491087364 | 482 / 38 |  |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 163.12648384024507 | 482 / 38 |  |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 142.74331298951884 | 482 / 38 |  |

#### `cl155_B/T3_A3_optimal_action.csv`（`a90f98385b9e85be`，26 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| G_del(o*) | Top-1 ADE | (ii) | all | day-equal mean | 24.307551801616263 | 2915 / 40 | 0 when H_w <= 0 or L_w = 0 |
| G_fill(o*, i*) | Top-1 ADE | (ii) | all | day-equal mean | 33.04619136320389 | 2915 / 40 | 0 when H_w <= 0 or L_w = 0 |
| class G_del > 0, G_fill > 0 | Top-1 ADE |  | ++ | windows (among H_w > 0) | 2194 | 2455 / 40 |  |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | contribution to H-bar (day-equal mean, others 0) | 51.156274012680875 | 2915 / 40 |  |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | share of H-bar | 0.8919430745029262 | 2915 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE |  | +- | windows (among H_w > 0) | 50 | 2455 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | contribution to H-bar (day-equal mean, others 0) | 0.753871086043887 | 2915 / 40 |  |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | share of H-bar | 0.013144235135228265 | 2915 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE |  | -+ | windows (among H_w > 0) | 211 | 2455 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | contribution to H-bar (day-equal mean, others 0) | 5.443598066095392 | 2915 / 40 |  |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | share of H-bar | 0.09491269036184558 | 2915 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE |  | -- | windows (among H_w > 0) | 0 | 2455 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | contribution to H-bar (day-equal mean, others 0) | 0.0 | 2915 / 40 |  |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | share of H-bar | 0.0 | 2915 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | count | 1896 | 2455 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (window count ratio) | 0.7723014256619145 | 2455 / 40 |  |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7792152752099644 | 2455 / 40 |  |
| R_w (best row mean) | Top-1 ADE | (ii) | all | day-equal mean | 27.210628674455744 | 2915 / 40 |  |
| R_w (best row mean) | Top-1 ADE | (i) | all | day-equal mean | 31.328267218208858 | 2455 / 40 |  |
| C_w (best column mean) | Top-1 ADE | (ii) | all | day-equal mean | 31.557600483827667 | 2915 / 40 |  |
| C_w (best column mean) | Top-1 ADE | (i) | all | day-equal mean | 34.09162982407632 | 2455 / 40 |  |
| R-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.47443509652472515 | 2915 / 40 |  |
| C-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5502273913167115 | 2915 / 40 |  |
| mean of D(o*, i) over i (row of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 27.903103676238395 | 2455 / 40 | not clipped |
| mean of D(o, i*) over o (column of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 29.67885709166193 | 2455 / 40 | not clipped |

#### `cl155_B/T4_A4_cross_metric.csv`（`db19b21e9ee4531a`，35 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| best swap under Top-1 ADE | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under Top-1 ADE | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | prob-weighted ADE |  | all | windows with gain < 0 | 763 | 2915 / 40 |  |
| best swap under Top-1 ADE | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 2915 / 40 | abstention = 0 |
| best swap under Top-1 ADE | minADE@6 |  | all | windows with gain < 0 | 612 | 2915 / 40 |  |
| best swap under Top-1 ADE | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best swap under prob-weighted ADE | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | Top-1 ADE |  | all | windows with gain < 0 | 727 | 2915 / 40 |  |
| best swap under prob-weighted ADE | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | prob-weighted ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under prob-weighted ADE | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 2915 / 40 | abstention = 0 |
| best swap under prob-weighted ADE | minADE@6 |  | all | windows with gain < 0 | 945 | 2915 / 40 |  |
| best swap under prob-weighted ADE | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best swap under minADE@6 | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | Top-1 ADE |  | all | windows with gain < 0 | 695 | 2915 / 40 |  |
| best swap under minADE@6 | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | prob-weighted ADE |  | all | windows with gain < 0 | 1013 | 2915 / 40 |  |
| best swap under minADE@6 | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 2915 / 40 | abstention = 0 |
| best swap under minADE@6 | minADE@6 |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best swap under minADE@6 | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 49.1597162608624 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 24.719524232135065 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 750 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 10.037325870525216 | 2915 / 40 | abstention = 0 |
| best same-mode swap (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 630 | 2915 / 40 |  |
| best same-mode swap (Top-1 ADE) | - |  | all | windows without abstention | 2455 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 27.708335410948035 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 9.051664449581512 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 689 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 4.642684757024014 | 2915 / 40 | abstention = 0 |
| best policy-legal deletion (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 681 | 2915 / 40 |  |
| best policy-legal deletion (Top-1 ADE) | - |  | all | windows without abstention | 2400 | 2915 / 40 |  |

#### `cl155_B/T5_A5_concentration.csv`（`4287fe65cb680066`，28 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H: sum of c_w = omega_w * H_w | Top-1 ADE |  | all | value | 57.35374316482015 | 2915 / 40 |  |
| H: share of H-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.16356665685045566 | 30 / 20 | k = ceil(0.01 * 2915) = 30 |
| H: share of H-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.43682784885307113 | 146 / 36 | k = ceil(0.05 * 2915) = 146 |
| H: share of H-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6202557896604963 | 292 / 38 | k = ceil(0.1 * 2915) = 292 |
| H: share of H-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8660003208996632 | 729 / 40 | k = ceil(0.25 * 2915) = 729 |
| H: windows needed to reach 50% of H-bar | Top-1 ADE |  | all | count | 187 | 2915 / 40 |  |
| H: day means | Top-1 ADE |  | all | min | 7.510758979254801 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | Q1 | 46.50593415155015 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | median | 59.29609772787314 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | Q3 | 72.72827008804664 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: day means | Top-1 ADE |  | all | max | 119.8277690627428 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| H: share of H-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21519750856239778 | 2915 / 40 |  |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | min | 55.751845064873415 | 2915 / 39 |  |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | max | 58.63176840034747 | 2915 / 39 |  |
| W: sum of c_w = omega_w * W_w | Top-1 ADE |  | all | value | 78.66975550896936 | 2915 / 40 |  |
| W: share of W-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.19812280717897793 | 30 / 20 | k = ceil(0.01 * 2915) = 30 |
| W: share of W-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.4640322517844678 | 146 / 36 | k = ceil(0.05 * 2915) = 146 |
| W: share of W-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6415330160387613 | 292 / 40 | k = ceil(0.1 * 2915) = 292 |
| W: share of W-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8707243633469439 | 729 / 40 | k = ceil(0.25 * 2915) = 729 |
| W: windows needed to reach 50% of W-bar | Top-1 ADE |  | all | count | 170 | 2915 / 40 |  |
| W: day means | Top-1 ADE |  | all | min | 8.419656372940356 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | Q1 | 57.14067162537374 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | median | 84.69570423704144 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | Q3 | 103.57195783533956 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: day means | Top-1 ADE |  | all | max | 150.6119874191798 | 2915 / 40 | numpy.quantile linear over vehicle-days |
| W: share of W-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21080864967555257 | 2915 / 40 |  |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | min | 76.82508289588704 | 2915 / 39 |  |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | max | 80.47104010220087 | 2915 / 39 |  |

#### `cl155_B/T6_extreme_cases.csv`（`5a76ee00355ed592`，60 行，全部列）

| group | rank | rank_value | window_id | L_w | n_occ | v0_mps | o_slot | o_id | i_id | J_S0_mm | J_a_mm | D_mm | top1_switch | G_del_mm | G_fill_mm | o_hist_valid_frames | o_anchor_valid | o_anchor_dist_m | i_hist_valid_frames | i_anchor_valid | i_anchor_dist_m | check_i_not_in_S0 | check_i_in_candidates | check_o_slot_occupied |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| largest H_w: optimal swap | 1 | 1493.597071074898 | 2021.06.15.15.06.36_veh-47\|1623784379999614\|ego | 156 | 14 | 5.32817081479645 | 1 | 131314fa79c057a9 | 25bbd59d1eb75fd5 | 1637.5906887926537 | 143.9936177177559 | 1493.597071074898 | 1 | 7.792823094554706 | 1485.804247980343 | 21 | 1 | 3.510382143974342 | 21 | 1 | 14.495192035058793 | 1 | 1 | 1 |
| largest H_w: optimal swap | 2 | 1386.631190250463 | 2021.05.13.23.44.53_veh-35\|1620950460001089\|ego | 96 | 14 | 11.054817674774199 | 6 | 2937affc680a5041 | 55445bf2a9535cf0 | 1664.8550094104949 | 278.2238191600317 | 1386.631190250463 | 0 | 33.60788960088939 | 1353.0233006495737 | 21 | 1 | 12.37568105345765 | 21 | 1 | 30.395276275853696 | 1 | 1 | 1 |
| largest H_w: optimal swap | 3 | 1192.3436646636806 | 2021.06.15.15.06.36_veh-47\|1623785474999559\|ego | 146 | 14 | 4.1036541185505655 | 10 | 322ac8ffbc9d53c7 | 18452e513bdd57ff | 1714.1569049403624 | 521.813240276682 | 1192.3436646636806 | 1 | 326.8656177309599 | 865.4780469327205 | 21 | 1 | 11.629751838042981 | 21 | 1 | 15.225838681205223 | 1 | 1 | 1 |
| largest H_w: optimal swap | 4 | 1109.292885891798 | 2021.06.01.18.47.18_veh-35\|1622588190000230\|ego | 164 | 14 | 10.506435656101353 | 7 | f2788e693a845567 | eac56769e1aa5a51 | 2402.627974657086 | 1293.3350887652878 | 1109.292885891798 | 0 | 67.20359735887178 | 1042.0892885329263 | 21 | 1 | 15.55257887040353 | 21 | 1 | 25.353732526508413 | 1 | 1 | 1 |
| largest H_w: optimal swap | 5 | 1070.2353370849014 | 2021.10.13.17.44.34_veh-28\|1634148345000169\|ego | 160 | 14 | 6.123469167567053 | 1 | 7db446e507615009 | 893c05c81a365aad | 1149.3634837638267 | 79.1281466789253 | 1070.2353370849014 | 1 | 6.287757379791401 | 1063.94757970511 | 21 | 1 | 3.979082439544076 | 21 | 1 | 18.20917370351387 | 1 | 1 | 1 |
| largest H_w: optimal swap | 6 | 953.8149451633876 | 2021.05.13.23.44.53_veh-35\|1620950534999910\|ego | 74 | 14 | 1.8774323831852606 | 14 | 2a84bf53234f5898 | 3754b812b4615a67 | 1591.460224034598 | 637.6452788712104 | 953.8149451633876 | 1 | 22.07578178742574 | 931.7391633759619 | 21 | 1 | 12.177028123021882 | 21 | 1 | 25.433250471649757 | 1 | 1 | 1 |
| largest H_w: optimal swap | 7 | 935.8407964330487 | 2021.09.20.17.01.23_veh-08\|1632158445000193\|ego | 34 | 14 | 2.687761199516994 | 12 | 1f1a67b4acfd5dc9 | 78ba7fde53565b9d | 1821.5954788216147 | 885.754682388566 | 935.8407964330487 | 0 | 728.7856264391389 | 207.05516999390977 | 21 | 1 | 29.333821090219605 | 15 | 1 | 63.77518470187439 | 1 | 1 | 1 |
| largest H_w: optimal swap | 8 | 882.1671625588383 | 2021.08.19.19.03.27_veh-45\|1629402419999983\|ego | 15 | 14 | 1.14701686516588 | 12 | d205ebd8e90452e0 | 4c32936942535b14 | 2679.3158682773737 | 1797.1487057185354 | 882.1671625588383 | 1 | 688.5267779690537 | 193.64038458978462 | 21 | 1 | 31.24374395802289 | 21 | 1 | 74.73693692600204 | 1 | 1 | 1 |
| largest H_w: optimal swap | 9 | 821.3618112781121 | 2021.06.28.15.07.02_veh-35\|1624893495000136\|ego | 9 | 14 | 7.255470101494747 | 4 | 6623b25856585d4a | ca9602da1eab5f0a | 901.7896821832833 | 80.4278709051712 | 821.3618112781121 | 0 | 813.8892786001933 | 7.472532677918764 | 21 | 1 | 24.405917376998822 | 12 | 1 | 70.50145593790974 | 1 | 1 | 1 |
| largest H_w: optimal swap | 10 | 724.2700838099315 | 2021.10.05.13.49.59_veh-28\|1633442820000226\|ego | 10 | 14 | 7.948164089893246 | 14 | a1debc2481d95394 | f74b42857db95557 | 1123.3928807719474 | 399.1227969620158 | 724.2700838099315 | 1 | 708.2428557335944 | 16.027228076337167 | 21 | 1 | 29.599885838505685 | 7 | 1 | 59.50593643486173 | 1 | 1 | 1 |
| largest H_w: optimal swap | 11 | 720.0790764106835 | 2021.07.06.18.22.12_veh-35\|1625596379999883\|ego | 101 | 14 | 0.011854102258550816 | 5 | 58d751240384532b | 3f19e3ba3a395dea | 1312.1239231113557 | 592.0448467006722 | 720.0790764106835 | 1 | 0.21982361877735457 | 719.8592527919061 | 3 | 1 | 5.477955555997779 | 21 | 1 | 10.421309547437435 | 1 | 1 | 1 |
| largest H_w: optimal swap | 12 | 712.6283958108546 | 2021.10.05.18.36.26_veh-28\|1633459949999942\|ego | 19 | 14 | 2.1580909940387567 | 3 | f739075d244c57cc | 11d6120966d754ae | 1053.315679416239 | 340.6872836053843 | 712.6283958108546 | 1 | -280.4898265552399 | 993.1182223660945 | 21 | 1 | 9.460746863235007 | 21 | 1 | 20.581021773864205 | 1 | 1 | 1 |
| largest H_w: optimal swap | 13 | 707.0377322159216 | 2021.06.04.16.32.45_veh-16\|1622840579999778\|ego | 66 | 14 | 5.1829649357314835 | 6 | 4d232f07976c5d7a | 19b7115e39ee51b8 | 1022.6715574240666 | 315.633825208145 | 707.0377322159216 | 1 | 26.422501220415256 | 680.6152309955063 | 8 | 1 | 8.961180954723025 | 21 | 1 | 32.21445745585387 | 1 | 1 | 1 |
| largest H_w: optimal swap | 14 | 699.460865688724 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 5 | dfb0cc272678571c | fadb72d3f1e65cdb | 862.7505016595983 | 163.28963597087431 | 699.460865688724 | 0 | -1466.5666676441483 | 2166.0275333328723 | 21 | 1 | 8.840647548526501 | 21 | 1 | 17.933371780694916 | 1 | 1 | 1 |
| largest H_w: optimal swap | 15 | 682.8797487074469 | 2021.06.12.11.48.53_veh-35\|1623513645000272\|ego | 41 | 14 | 12.595161070354083 | 1 | 8525eeb83c6e5c08 | b0653034d8e35ace | 870.7292659993774 | 187.84951729193057 | 682.8797487074469 | 0 | 34.431173949390654 | 648.4485747580561 | 21 | 1 | 5.723059448710496 | 21 | 1 | 28.64175539424996 | 1 | 1 | 1 |
| largest H_w: optimal swap | 16 | 678.1822136913505 | 2021.10.13.17.10.30_veh-28\|1634146064999652\|ego | 45 | 14 | 8.973751818930532 | 6 | 3c4c59b5fc4d594c | ee46bb951cfa5133 | 849.0634966761002 | 170.88128298474962 | 678.1822136913505 | 0 | 18.98166072448089 | 659.2005529668696 | 21 | 1 | 13.417015336718793 | 21 | 1 | 32.46755505271372 | 1 | 1 | 1 |
| largest H_w: optimal swap | 17 | 677.1419669872811 | 2021.06.30.17.59.22_veh-38\|1625078894999838\|ego | 39 | 14 | 0.5691850293879486 | 3 | fb0cb12f590c5518 | e0a5048074305eb8 | 946.337893401662 | 269.1959264143809 | 677.1419669872811 | 0 | 639.7311940740346 | 37.41077291324643 | 21 | 1 | 10.361572615040483 | 21 | 1 | 49.32583324371688 | 1 | 1 | 1 |
| largest H_w: optimal swap | 18 | 674.3006759403615 | 2021.09.20.14.04.18_veh-08\|1632148904999680\|ego | 1 | 14 | 0.6495817773433076 | 1 | 4f51a5e770815b2a | 3d5cfa9e28185022 | 1764.173848288576 | 1089.8731723482144 | 674.3006759403615 | 1 | 669.0620866689912 | 5.2385892713703015 | 21 | 1 | 4.180287856081502 | 4 | 0 |  | 1 | 1 | 1 |
| largest H_w: optimal swap | 19 | 672.5995030209116 | 2021.06.12.19.12.40_veh-35\|1623543915000357\|ego | 101 | 14 | 9.475137804258818 | 14 | 7283bdd752a45a5e | 670567071c065875 | 1287.8203682041778 | 615.2208651832663 | 672.5995030209116 | 0 | 26.168125436455057 | 646.4313775844565 | 21 | 1 | 17.602398248774204 | 21 | 1 | 21.369157897512913 | 1 | 1 | 1 |
| largest H_w: optimal swap | 20 | 672.0506217769764 | 2021.06.17.14.05.18_veh-38\|1623956024999851\|ego | 116 | 14 | 0.6282577985250839 | 13 | 8d97fbbd291852a2 | f8e50ae0466d557f | 1160.2419197839672 | 488.19129800699073 | 672.0506217769764 | 1 | 659.5147636627368 | 12.535858114239716 | 21 | 1 | 8.863692649582095 | 9 | 1 | 38.215676504245394 | 1 | 1 | 1 |
| largest W_w: worst swap | 1 | 2746.645794482056 | 2021.10.13.18.27.19_veh-28\|1634149830000008\|ego | 33 | 14 | 1.187688173282729 | 1 | 82f03a1382085a38 | c868df3f6f1354ed | 391.099194608628 | 3137.7449890906837 | -2746.645794482056 | 1 | -2723.0002239787887 | -23.64557050326721 | 21 | 1 | 9.061887387600166 | 21 | 1 | 48.86195160593635 | 1 | 1 | 1 |
| largest W_w: worst swap | 2 | 2028.2554416519677 | 2021.06.28.17.56.29_veh-47\|1624905764999578\|ego | 58 | 14 | 10.722574190988992 | 9 | ca815d950a9d541d | 5268323cb373533f | 1027.274456550104 | 3055.5298982020718 | -2028.2554416519677 | 1 | -2001.559504524221 | -26.695937127746674 | 21 | 1 | 26.5000687879784 | 9 | 1 | 69.0428172790523 | 1 | 1 | 1 |
| largest W_w: worst swap | 3 | 1979.1793456474493 | 2021.09.23.19.11.12_veh-28\|1632425234999573\|ego | 20 | 14 | 0.26426289354937904 | 8 | af71c6c79cb35226 | d94d9f904ee45708 | 852.8964916619697 | 2832.075837309419 | -1979.1793456474493 | 1 | -1827.7815718254492 | -151.3977738220001 | 21 | 1 | 11.150243714601444 | 12 | 1 | 47.8087739860774 | 1 | 1 | 1 |
| largest W_w: worst swap | 4 | 1655.9030680598876 | 2021.06.10.17.18.58_veh-26\|1623364724984005\|ego | 34 | 14 | 5.923089759624044 | 5 | 486cdd37cd7f5c24 | 9128d960388651b3 | 348.54792209268703 | 2004.4509901525746 | -1655.9030680598876 | 0 | -1626.4744452667321 | -29.428622793155455 | 21 | 1 | 18.118217478359835 | 21 | 1 | 63.242456279569616 | 1 | 1 | 1 |
| largest W_w: worst swap | 5 | 1648.9075441157156 | 2021.06.30.15.59.35_veh-38\|1625072939999364\|ego | 148 | 14 | 2.0249621012186108 | 5 | 97a6ed447fe551f5 | 7f8f33885a6f5281 | 445.49446781928145 | 2094.402011934997 | -1648.9075441157156 | 1 | -1238.3114518794591 | -410.5960922362565 | 21 | 1 | 10.00643555157009 | 21 | 1 | 23.278485224214172 | 1 | 1 | 1 |
| largest W_w: worst swap | 6 | 1508.883880834117 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 5 | dfb0cc272678571c | 0d5a4f3a71545293 | 862.7505016595983 | 2371.6343824937153 | -1508.883880834117 | 1 | -1466.5666676441483 | -42.3172131899687 | 21 | 1 | 8.840647548526501 | 14 | 1 | 70.92519276508456 | 1 | 1 | 1 |
| largest W_w: worst swap | 7 | 1420.1414714126274 | 2021.07.22.16.46.00_veh-17\|1626973845000708\|ego | 95 | 14 | 1.5751971336972936 | 4 | 6a0ef46c4a035b54 | ba0239d08c2d5a09 | 221.67212775312098 | 1641.8135991657484 | -1420.1414714126274 | 1 | -1407.7224846720146 | -12.418986740612809 | 21 | 1 | 9.696425259202236 | 21 | 1 | 31.562673040417835 | 1 | 1 | 1 |
| largest W_w: worst swap | 8 | 1402.356090792742 | 2021.07.10.01.40.10_veh-35\|1625885115001267\|ego | 11 | 14 | 9.096674302100906 | 8 | 2bfaf7fe4a8d57a3 | 70a3d9732db3538d | 578.6353389853318 | 1980.9914297780738 | -1402.356090792742 | 1 | -1304.299864125635 | -98.05622666710701 | 21 | 1 | 22.032786895926094 | 21 | 1 | 59.68447674884176 | 1 | 1 | 1 |
| largest W_w: worst swap | 9 | 1254.8781977862666 | 2021.06.15.12.58.55_veh-47\|1623780359999446\|ego | 35 | 14 | 1.554885343155331 | 2 | 30b488f97ade522e | 48d41edf9f5c5458 | 652.604167209447 | 1907.4823649957136 | -1254.8781977862666 | 1 | -1213.2003926634738 | -41.67780512279273 | 21 | 1 | 9.68572253003553 | 21 | 1 | 68.05186464772201 | 1 | 1 | 1 |
| largest W_w: worst swap | 10 | 1066.732378715722 | 2021.06.12.16.57.06_veh-35\|1623535230000793\|ego | 46 | 14 | 0.5832563469188282 | 3 | 521ad926ec5a537d | bc6ba29b68d153dc | 160.2089776867798 | 1226.941356402502 | -1066.732378715722 | 1 | -1059.8343856955485 | -6.897993020173544 | 21 | 1 | 8.57849046528322 | 2 | 1 | 61.86772325350786 | 1 | 1 | 1 |
| largest W_w: worst swap | 11 | 1040.8908792790571 | 2021.07.06.23.15.32_veh-35\|1625613870001613\|ego | 37 | 14 | 2.3043233295697547 | 9 | 1bbf9f8e77e05e67 | 33c5fd88ab7c5dc0 | 173.2642116675526 | 1214.1550909466098 | -1040.8908792790571 | 0 | -904.1591491338949 | -136.73173014516237 | 21 | 1 | 12.631767183279125 | 21 | 1 | 52.48596459134846 | 1 | 1 | 1 |
| largest W_w: worst swap | 12 | 1038.309924984349 | 2021.06.28.21.47.53_veh-35\|1624918920000912\|ego | 75 | 14 | 4.978906499982852 | 1 | d32d608d512c580a | bc650534aa625841 | 290.4134494673243 | 1328.7233744516732 | -1038.309924984349 | 1 | -35.937315481188534 | -1002.3726095031603 | 21 | 1 | 13.855022313884078 | 21 | 1 | 29.890417255873352 | 1 | 1 | 1 |
| largest W_w: worst swap | 13 | 1036.6479653159518 | 2021.07.23.00.10.00_veh-47\|1627003530000409\|ego | 33 | 14 | 3.2600686041258626 | 3 | b6544455fcc5528b | d637851d95235221 | 354.97146212839294 | 1391.6194274443446 | -1036.6479653159518 | 0 | -1021.6854919259918 | -14.962473389959996 | 21 | 1 | 9.905228620103637 | 21 | 1 | 52.948586729925786 | 1 | 1 | 1 |
| largest W_w: worst swap | 14 | 953.3855838847697 | 2021.10.04.15.05.57_veh-28\|1633361460000104\|ego | 10 | 14 | 2.157875343022329 | 2 | 9852c8e4b06e5803 | 9298b5c31c535264 | 110.15003165557813 | 1063.5356155403479 | -953.3855838847697 | 0 | -925.0419607551554 | -28.343623129614343 | 21 | 1 | 10.574846348914425 | 21 | 1 | 52.33873088536898 | 1 | 1 | 1 |
| largest W_w: worst swap | 15 | 953.1414419477098 | 2021.09.20.17.01.23_veh-08\|1632158445000193\|ego | 34 | 14 | 2.687761199516994 | 2 | 75f725a096345af4 | 88f9a1d44c365fec | 1821.5954788216147 | 2774.7369207693246 | -953.1414419477098 | 0 | -932.1927830436687 | -20.948658904041167 | 21 | 1 | 9.154374200490446 | 21 | 1 | 37.650663981043 | 1 | 1 | 1 |
| largest W_w: worst swap | 16 | 909.0321465019423 | 2021.08.23.18.22.47_veh-45\|1629744089999803\|ego | 21 | 14 | 6.688429717721057 | 10 | 33798a576edd5173 | af6a6fdcf6b05d3e | 66.77454648722247 | 975.8066929891647 | -909.0321465019423 | 1 | -880.7318678787188 | -28.30027862322345 | 21 | 1 | 26.59092751236528 | 21 | 1 | 42.20899233260182 | 1 | 1 | 1 |
| largest W_w: worst swap | 17 | 892.4081412511883 | 2021.09.20.14.04.18_veh-08\|1632148815000161\|ego | 14 | 14 | 5.803922289553106 | 11 | c666aa85053a53ce | b44464869d6450fa | 191.0044303843259 | 1083.4125716355143 | -892.4081412511883 | 1 | -810.4041606639965 | -82.00398058719179 | 21 | 1 | 23.854424282336122 | 21 | 1 | 38.11116129944497 | 1 | 1 | 1 |
| largest W_w: worst swap | 18 | 870.0476028411102 | 2021.07.06.23.15.32_veh-35\|1625614965001276\|ego | 16 | 14 | 1.984346884084431 | 3 | 424f2e8262995d23 | 7c44299a79f25c5e | 75.06328369572894 | 945.1108865368392 | -870.0476028411102 | 1 | -861.3344921615676 | -8.713110679542638 | 21 | 1 | 18.45519557688663 | 21 | 1 | 46.0076378261316 | 1 | 1 | 1 |
| largest W_w: worst swap | 19 | 853.1220933643547 | 2021.06.30.17.59.22_veh-38\|1625078520000456\|ego | 93 | 14 | 8.452266101054267 | 3 | a543e5213aec50a8 | 394e277433715372 | 927.6607382356581 | 1780.7828316000127 | -853.1220933643547 | 1 | -80.09387349241445 | -773.0282198719402 | 21 | 1 | 11.537155937354859 | 21 | 1 | 21.294587256414772 | 1 | 1 | 1 |
| largest W_w: worst swap | 20 | 848.0523264804806 | 2021.06.02.19.49.00_veh-38\|1622680334999922\|ego | 57 | 14 | 5.548065314981034 | 5 | 3713fad1ca925ff0 | cf42a213947e5e2a | 305.2342019138213 | 1153.286528394302 | -848.0523264804806 | 0 | -841.4948195279869 | -6.557506952493668 | 21 | 1 | 18.513219418149635 | 18 | 1 | 50.347918432663995 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 1 | 712.0887518601468 | 2021.10.05.13.49.59_veh-28\|1633442820000226\|ego | 10 | 14 | 7.948164089893246 | 14 | a1debc2481d95394 | f4a3aa0b254350e9 | 1123.3928807719474 | 411.3041289118006 | 712.0887518601468 | 1 | 708.2428557335944 | 3.8458961265523612 | 21 | 1 | 29.599885838505685 | 3 | 1 | 30.384391645020006 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 2 | 688.6164524467881 | 2021.10.05.18.36.26_veh-28\|1633459949999942\|ego | 19 | 14 | 2.1580909940387567 | 14 | bbd0001ec0c65dd9 | 11d6120966d754ae | 1053.315679416239 | 364.6992269694508 | 688.6164524467881 | 1 | -0.5398746388975724 | 689.1563270856857 | 21 | 1 | 19.824113847477935 | 21 | 1 | 20.581021773864205 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 3 | 624.4014468065911 | 2021.10.04.18.25.22_veh-28\|1633372424999980\|ego | 43 | 14 | 4.708852661946713 | 14 | a127f3acd0995f64 | 346663c3a0e158f2 | 297.6404416081143 | 922.0418884147055 | -624.4014468065911 | 0 | -631.8758059729672 | 7.474359166376075 | 21 | 1 | 17.323975440675035 | 21 | 1 | 17.966771199985395 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 4 | 439.3611795276459 | 2021.06.29.14.49.56_veh-38\|1624978844999675\|ego | 20 | 14 | 12.883951224414254 | 14 | 11714859967153b2 | fe887ae671035177 | 272.16685674430227 | 711.5280362719482 | -439.3611795276459 | 0 | 2.094853081167855 | -441.45603260881376 | 5 | 1 | 46.47284098599626 | 21 | 1 | 46.55361980369478 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 5 | 397.94519081442945 | 2021.07.22.16.46.00_veh-17\|1626973425000624\|ego | 101 | 14 | 6.229383312128073 | 14 | 8e8538d15685564b | 0aaa206ac1db5541 | 857.4671927847261 | 459.5220019702966 | 397.94519081442945 | 0 | 8.751268065897534 | 389.1939227485319 | 21 | 1 | 14.482159357284234 | 21 | 1 | 15.054529540527538 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 6 | 360.6547426792967 | 2021.05.13.22.14.41_veh-35\|1620947235001024\|ego | 50 | 14 | 9.424455653348021 | 14 | c24f5ed882845558 | 69e32d3869785d0d | 319.0464211427546 | 679.7011638220513 | -360.6547426792967 | 0 | 0.40405185436372903 | -361.05879453366043 | 8 | 1 | 24.53699645733008 | 21 | 1 | 27.815556529432747 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 7 | 317.1321658128179 | 2021.06.02.14.43.48_veh-38\|1622662514999848\|ego | 18 | 14 | 12.866656307138989 | 14 | 2edd89dac89c5dac | e3eb068b309552e0 | 232.60607315964296 | 549.7382389724609 | -317.1321658128179 | 0 | -308.4753721251021 | -8.656793687715776 | 21 | 1 | 63.733261946098835 | 21 | 1 | 73.88569577011981 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 8 | 313.73815271948797 | 2021.09.20.20.32.00_veh-08\|1632171989999795\|ego | 23 | 14 | 3.1208195446998968 | 14 | 5475c5b829d05f3a | b009ca07192351cd | 512.4931009161705 | 198.75494819668253 | 313.73815271948797 | 1 | 307.3916410915309 | 6.346511627957085 | 21 | 1 | 35.94683959944323 | 21 | 1 | 38.726123211415775 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 9 | 283.5531700965506 | 2021.06.10.17.18.58_veh-26\|1623360194987529\|ego | 44 | 14 | 0.5447311167350966 | 14 | 7a64561d47ba5e7b | f14612e253cb5328 | 989.1312722055548 | 705.5781021090041 | 283.5531700965506 | 1 | 279.22186197664234 | 4.331308119908272 | 21 | 1 | 15.119442797556498 | 21 | 1 | 17.251840206322203 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 10 | 282.98267716197427 | 2021.07.13.17.36.02_veh-12\|1626199784999481\|ego | 46 | 14 | 0.4384192205735796 | 14 | 6691d41f3aec5397 | fadb72d3f1e65cdb | 862.7505016595983 | 579.767824497624 | 282.98267716197427 | 0 | -16.227124547985454 | 299.2098017099597 | 21 | 1 | 16.039914973897332 | 21 | 1 | 17.933371780694916 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 11 | 274.69316708646204 | 2021.06.15.14.48.10_veh-38\|1623784664999746\|ego | 29 | 14 | 9.580830511460103 | 14 | 269ab862b14f5847 | f1d4aec24d595aba | 1096.3352701635456 | 821.6421030770836 | 274.69316708646204 | 1 | 284.52980246945026 | -9.83663538298822 | 21 | 1 | 55.29356142006658 | 21 | 1 | 56.09996420445234 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 12 | 271.68424891102933 | 2021.09.30.07.13.28_veh-50\|1632986790000105\|ego | 25 | 14 | 1.4219058817134878 | 14 | 45d097c6befb55f0 | 4dbc47fb9ed55389 | 356.1256289790301 | 84.44138006800081 | 271.68424891102933 | 1 | 267.52196748652875 | 4.162281424500577 | 21 | 1 | 28.81489908779509 | 14 | 1 | 29.007400816992103 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 13 | 268.1782227596235 | 2021.06.30.17.59.22_veh-38\|1625077770000428\|ego | 123 | 14 | 4.413621739059503 | 14 | 6fa76f5497ed5aae | 0743002a26295d8a | 572.5180152997597 | 304.33979254013616 | 268.1782227596235 | 1 | 256.8834013957778 | 11.2948213638457 | 21 | 1 | 19.889417305652653 | 21 | 1 | 20.4604070628383 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 14 | 259.42125450342166 | 2021.06.10.17.18.58_veh-26\|1623365024987116\|ego | 173 | 14 | 2.787416306810334 | 14 | 341b4ed6ed975fb5 | 0327c2a3cb1f58b6 | 423.42278154522506 | 164.00152704180337 | 259.42125450342166 | 0 | 236.4443051900888 | 22.97694931333288 | 21 | 1 | 15.239403895114313 | 21 | 1 | 15.74759862560551 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 15 | 257.99380515999917 | 2021.06.10.14.13.54_veh-26\|1623350894985681\|ego | 21 | 14 | 7.098411429773502 | 14 | 4dd4a75d335e5ef2 | da066c4b123f5a26 | 580.9585967114389 | 838.952401871438 | -257.99380515999917 | 0 | -10.375266670193241 | -247.61853848980593 | 21 | 1 | 42.884924158148024 | 21 | 1 | 44.744867532294016 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 16 | 249.75514931744567 | 2021.07.22.17.54.22_veh-17\|1626977189999835\|ego | 39 | 14 | 12.531009051444808 | 14 | 72b57a340a39514f | 4c4337731efd5090 | 764.1592713340361 | 1013.9144206514818 | -249.75514931744567 | 0 | 0.9110911157818009 | -250.66624043322747 | 9 | 1 | 41.44132434077211 | 21 | 1 | 42.19872437452299 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 17 | 230.66057315589018 | 2021.06.30.16.57.14_veh-12\|1625076705000064\|ego | 80 | 14 | 6.864615142255866 | 14 | 45a4ea365fb35a0e | edbb0a5f22025588 | 503.1844251672356 | 733.8449983231258 | -230.66057315589018 | 1 | -5.662966518346195 | -224.99760663754398 | 21 | 1 | 34.74519359559142 | 21 | 1 | 35.68071083066018 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 18 | 227.64635918917725 | 2021.10.04.04.10.37_veh-49\|1633321785000537\|ego | 16 | 14 | 1.6394985391809882 | 14 | c26684e9ddc55f11 | c2e0febc08e256b7 | 511.787171880078 | 284.14081269090076 | 227.64635918917725 | 1 | 223.22732550283496 | 4.4190336863422885 | 21 | 1 | 46.6637250560927 | 21 | 1 | 48.259431429191636 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 19 | 226.2083568646839 | 2021.06.01.16.57.36_veh-35\|1622581755001328\|ego | 36 | 14 | 2.2305393065914654 | 14 | e5c1465fb2165de2 | dbcf87c1fb0150f9 | 243.33995266301932 | 469.5483095277032 | -226.2083568646839 | 0 | -233.32620466492986 | 7.117847800245954 | 21 | 1 | 23.049176833034306 | 21 | 1 | 28.98523280536107 | 1 | 1 | 1 |
| largest \|D(b_w)\|: boundary swap | 20 | 223.25309398101155 | 2021.05.13.23.44.53_veh-35\|1620951224999850\|ego | 133 | 14 | 8.569067594144942 | 14 | 5b628a3ce0595f93 | 06a91711bdbb5552 | 561.6732498624125 | 338.42015588140094 | 223.25309398101155 | 0 | 207.15124251729344 | 16.101851463718106 | 21 | 1 | 19.20355354060396 | 21 | 1 | 22.87723680722832 | 1 | 1 | 1 |

#### `cl158_B/T1_A_swap_vs_deletion.csv`（`cdacf76efeb3a91c`，39 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| Hd-bar (policy-legal deletions) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 27.708335410948035 | 2915 / 40 |  |
| Hc-bar = mean of max(H_w, Hd_w) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.3839735681561 | 2915 / 40 |  |
| mean of (H_w - Hd_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 29.675638157208073 | 2915 / 40 |  |
| mean of (Hd_w - H_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 0.03023040333595254 | 2915 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 1482 | 2455 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.6036659877800408 | 2455 / 40 |  |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.5901004578376662 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 9 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.0036659877800407333 | 2455 / 40 |  |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.0027316176470588236 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 274 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.11160896130346232 | 2455 / 40 |  |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.11920217738876518 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 690 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.28105906313645623 | 2455 / 40 |  |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.2879657471265098 | 2455 / 40 |  |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | min | -15.016605292374834 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q1 | 0.5514447498995332 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | median | 7.352095892915145 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q3 | 23.394020545096495 | 2455 / 40 | window distribution, numpy.quantile linear |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | max | 1485.8042479803432 | 2455 / 40 | window distribution, numpy.quantile linear |
| H-bar | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 57.35374316482015 | 2915 / 40 | H_w = 0 on N_w <= 14 |
| Hd_all-bar (all-slot deletion reference) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 30.966974950827193 | 2915 / 40 | n_occ = 0 -> 0 |
| Hc_all-bar = mean of max(H_w, Hd_all_w) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 60.64261310803526 | 2915 / 40 |  |
| mean of (H_w - Hd_all_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 29.675638157208073 | 2915 / 40 |  |
| mean of (Hd_all_w - H_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 3.28886994321511 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 1482 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.5084048027444253 | 2915 / 40 |  |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.5147991071428571 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 308 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.10566037735849057 | 2915 / 40 |  |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.08749702380952382 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 274 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.09399656946826758 | 2915 / 40 |  |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.09383184523809525 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 851 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.2919382504288165 | 2915 / 40 |  |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.30387202380952383 | 2915 / 40 |  |

#### `cl158_B/T2_B_worst_swap.csv`（`a87c206cd04bf373`，67 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| W-bar | Top-1 ADE | (ii) | all | day-equal mean | 78.66975550896936 | 2915 / 40 |  |
| W-bar | Top-1 ADE | (i) | all | day-equal mean | 85.73003763167935 | 2455 / 40 |  |
| windows with W_w > 0 | Top-1 ADE |  | all | windows | 2455 | 2455 / 40 |  |
| support windows with W_w = 0 | Top-1 ADE |  | all | windows | 0 | 0 / 0 |  |
| -G_del(o-) | Top-1 ADE | (ii) | all | day-equal mean | 45.85197580691351 | 2915 / 40 | 0 when W_w = 0 or N_w <= 14 |
| -G_fill(o-, i-) | Top-1 ADE | (ii) | all | day-equal mean | 32.81777970205585 | 2915 / 40 | 0 when W_w = 0 or N_w <= 14 |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | -- | windows (among W_w > 0) | 2194 | 2194 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | contribution to W-bar (day-equal mean, others 0) | 73.78288796546744 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | share of W-bar | 0.9378812415027176 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | -+ | windows (among W_w > 0) | 69 | 69 / 26 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | contribution to W-bar (day-equal mean, others 0) | 0.7288334662349769 | 2915 / 40 |  |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | share of W-bar | 0.009264468429063321 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | +- | windows (among W_w > 0) | 192 | 192 / 39 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | contribution to W-bar (day-equal mean, others 0) | 4.158034077266948 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | share of W-bar | 0.05285429006821915 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | ++ | windows (among W_w > 0) | 0 | 0 / 0 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | contribution to W-bar (day-equal mean, others 0) | 0.0 | 2915 / 40 |  |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | share of W-bar | 0.0 | 2915 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | count | 1924 | 2455 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (window count ratio) | 0.7837067209775967 | 2455 / 40 |  |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7772941887268443 | 2455 / 40 |  |
| R-_w (worst row mean) | Top-1 ADE | (ii) | all | day-equal mean | 46.987731760954055 | 2915 / 40 |  |
| R-_w (worst row mean) | Top-1 ADE | (i) | all | day-equal mean | 51.56190335026705 | 2455 / 40 |  |
| C-_w (worst column mean) | Top-1 ADE | (ii) | all | day-equal mean | 30.57156893431387 | 2915 / 40 |  |
| C-_w (worst column mean) | Top-1 ADE | (i) | all | day-equal mean | 33.35048339218962 | 2455 / 40 |  |
| R-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5972782228310961 | 2915 / 40 |  |
| C-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.388606380387547 | 2915 / 40 |  |
| R-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.6014450101117611 | 2455 / 40 |  |
| C-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.389017482244354 | 2455 / 40 |  |
| worst deletion row: windows | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | windows | 1596 | 1596 / 40 |  |
| worst deletion row: -G_del(o_d) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 83.25021898142617 | 1596 / 40 |  |
| worst deletion row: mean over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 3.074715211448569 | 1596 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) > m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.3488514971704846 | 1596 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.14285714285714285 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.3181818181818182 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.5 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.25439491691465943 | 1596 / 40 |  |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.09460538321167883 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.2222222222222222 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.38803854875283444 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.14962809282161293 | 1596 / 40 |  |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.07142857142857142 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.25 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1596 / 40 | window distribution, numpy.quantile linear |
| worst deletion row: max over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 65.10279112559054 | 1596 / 40 |  |
| best deletion row: windows | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | windows | 1533 | 1533 / 40 |  |
| best deletion row: G_del(o_b) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 51.97970821207982 | 1533 / 40 |  |
| best deletion row: mean over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -2.0715067482822276 | 1533 / 40 |  |
| best deletion row: share of i with G_fill(o_b, i) < -m | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.3029282287419611 | 1533 / 40 |  |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.1111111111111111 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.2602739726027397 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.4666666666666667 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.14176739656568874 | 1533 / 40 |  |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.0 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.07142857142857142 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.23529411764705882 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1533 / 40 | window distribution, numpy.quantile linear |
| best deletion row: min over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -55.76243150837634 | 1533 / 40 |  |

#### `cl158_B/T3_C_constrained_headroom.csv`（`7df48d5000b823af`，99 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 值 | 窗口 / 日 | 注 |
|---|---|---|---|---|---|---|---|
| S0 prob-weighted ADE | prob-weighted ADE | all windows | all | day-equal mean | 416.1884522451708 | 2915 / 40 |  |
| S0 minADE@6 | minADE@6 | all windows | all | day-equal mean | 123.62276771990908 | 2915 / 40 |  |
| tolerance (a) | prob-weighted ADE |  | all | eps_pw | 0.0 | 2915 / 40 |  |
| tolerance (a) | minADE@6 |  | all | eps_min | 0.0 | 2915 / 40 |  |
| tolerance (b) | prob-weighted ADE |  | all | eps_pw | 3.1454873288697844 | 2915 / 40 |  |
| tolerance (b) | minADE@6 |  | all | eps_min | 3.1454873288697844 | 2915 / 40 |  |
| tolerance (c) | prob-weighted ADE |  | all | eps_pw | 4.161884522451708 | 2915 / 40 |  |
| tolerance (c) | minADE@6 |  | all | eps_min | 1.2362276771990908 | 2915 / 40 |  |
| no constraint | Top-1 ADE | (ii) | none | day-equal mean | 57.35374316482015 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 54.674476368366456 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | ratio of means | 0.9532852321642868 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 36.735539111774315 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 10.7285153845814 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2453 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 1692 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2152 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (a) | count | 79 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 55.02890386166522 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | ratio of means | 0.9594649071731215 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 36.02469320261096 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 10.7419402327485 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2455 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 1807 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2267 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (b) | count | 63 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (b) | count | 0 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 55.075705652376406 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | ratio of means | 0.9602809269850576 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 35.859042540787264 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 10.756351799619114 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2455 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 1832 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2292 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (c) | count | 57 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (c) | count | 0 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 44.81496608855874 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | ratio of means | 0.7813782259995108 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 22.086431377034085 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 16.824190067841663 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (a) | count | 2448 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (a) | count | 1843 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (a) | count | 2303 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (a) | count | 68 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (a) | count | 7 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 46.336343191923675 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | ratio of means | 0.8079044302089359 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 21.96572650460651 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 16.307291031768536 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (b) | count | 2454 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (b) | count | 1988 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (b) | count | 2448 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (b) | count | 6 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (b) | count | 1 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 45.65440989046977 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | ratio of means | 0.79601447736847 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 21.91159201923871 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 16.614347421522616 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (c) | count | 2452 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (c) | count | 1935 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (c) | count | 2395 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (c) | count | 21 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (c) | count | 3 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 42.79866007359979 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | ratio of means | 0.7462226127178354 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 31.73964439190663 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 16.076800045737187 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 2439 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1248 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1708 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 133 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 16 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 44.486408122801414 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | ratio of means | 0.7756496031123675 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 31.84340271973097 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 15.645846329149554 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 2454 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1394 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1854 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 71 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1 | 2915 / 40 |  |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 43.847095085985075 | 2915 / 40 | abstention = 0 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | ratio of means | 0.7645027624435883 | 2915 / 40 |  |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 31.400075095926503 | 2915 / 40 | abstention = 0 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 15.984794842513997 | 2915 / 40 | abstention = 0 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 2452 | 2915 / 40 |  |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1385 | 2455 / 40 |  |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1845 | 2915 / 40 |  |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 79 | 2915 / 40 |  |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 3 | 2915 / 40 |  |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 2915 / 40 | abstention = 0 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 2915 / 40 | abstention = 0 |

### 2b.3 三颗种子并列的汇总表（只放数值，不计算差异）

- 种子 2 取 CL155、CL158 的原交付（只有一种读法，阈值即读法甲的 m）；种子 3 取 CL169 交付的读法甲、乙；种子 1 取本次读法甲、乙。来源文件与 SHA 列在 `results/report_parts/THREE_SEED_SOURCES.json`；种子 2、3 的 26 个来源文件 SHA 都与各自 `SHA256SUMS_CL155/158/169/178.txt` 一致。
- 每张表三颗种子的行键（table, item, metric, caliber, stratum, stat）完全相同；CSV 另存为 `results/report_parts/THREE_SEED_*.csv`（另含各种子的窗口 / 日数）。T6 极端个案是个案清单，不并列。

#### `THREE_SEED_CL155_T1_A1_good_action_width.csv`（行键一致：是；51 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| f_pos | Top-1 ADE | (i) | all | day-equal mean | 0.2269762428175 | 0.23838993611001014 | 0.24874440359028333 | 0.2299437278451227 | 0.25089366847628247 |
| f_neg | Top-1 ADE | (i) | all | day-equal mean | 0.22960589233613912 | 0.24114743930805962 | 0.24521892347255436 | 0.2324317571434377 | 0.2472502344681476 |
| f_mid | Top-1 ADE | (i) | all | day-equal mean | 0.5434178648463608 | 0.5204626245819302 | 0.5060366729371624 | 0.5376245150114396 | 0.5018560970555699 |
| gap | Top-1 ADE | (i) | all | day-equal mean | 4.162105568568361 | 4.112732118739092 | 4.582442217463619 | 4.162105568568361 | 4.582442217463619 |
| q10 | Top-1 ADE | (i) | all | day-equal mean | -17.76090210095881 | -18.164429133614515 | -21.81243729245449 | -17.76090210095881 | -21.81243729245449 |
| q50 | Top-1 ADE | (i) | all | day-equal mean | 0.07210387428056404 | -0.22302533258740742 | 0.7798958257148804 | 0.07210387428056404 | 0.7798958257148804 |
| q90 | Top-1 ADE | (i) | all | day-equal mean | 16.0676005308215 | 18.125932291121508 | 21.314591448211164 | 16.0676005308215 | 21.314591448211164 |
| q99 | Top-1 ADE | (i) | all | day-equal mean | 51.89151518714973 | 56.6528137776074 | 63.20770894139612 | 51.89151518714973 | 63.20770894139612 |
| f_90 | Top-1 ADE | (i) | all | day-equal mean | 0.02103551355517875 | 0.019788113636258074 | 0.022287118487881164 | 0.020995833065613586 | 0.02227970138980666 |
| f_50 | Top-1 ADE | (i) | all | day-equal mean | 0.08025155438982103 | 0.08842615556624582 | 0.09000970629924748 | 0.08021371471081488 | 0.0900367034325518 |
| n_90 | Top-1 ADE | (i) | all | day-equal mean | 8.308345347599024 | 9.120020994644944 | 9.969349779568004 | 8.284547598016735 | 9.968431557165406 |
| n_50 | Top-1 ADE | (i) | all | day-equal mean | 40.10293573045963 | 47.37541474840227 | 45.55124420503925 | 40.09083621557393 | 45.58567602322106 |
| rel_gap | Top-1 ADE | (i) | all | day-equal mean | 0.07556511468885899 | 0.07431394785757812 | 0.06884521971138062 | 0.07571153549369414 | 0.06876198005542164 |
| f_pos distribution | Top-1 ADE | (i) | all | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| f_pos distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| f_pos distribution | Top-1 ADE | (i) | all | median | 0.21506211180124224 | 0.21875 | 0.22544642857142858 | 0.21957671957671956 | 0.22959183673469388 |
| f_pos distribution | Top-1 ADE | (i) | all | Q3 | 0.37991248528706567 | 0.4025974025974026 | 0.41186241938635915 | 0.3843046776232617 | 0.4154300017879492 |
| f_pos distribution | Top-1 ADE | (i) | all | max | 0.8571428571428571 | 0.9642857142857143 | 0.9489795918367347 | 0.8571428571428571 | 0.9489795918367347 |
| f_neg distribution | Top-1 ADE | (i) | all | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| f_neg distribution | Top-1 ADE | (i) | all | Q1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| f_neg distribution | Top-1 ADE | (i) | all | median | 0.22932330827067668 | 0.24175824175824176 | 0.2488479262672811 | 0.23214285714285715 | 0.25 |
| f_neg distribution | Top-1 ADE | (i) | all | Q3 | 0.38803088803088803 | 0.4072948328267477 | 0.41964285714285715 | 0.3923992673992674 | 0.4238863287250384 |
| f_neg distribution | Top-1 ADE | (i) | all | max | 0.9285714285714286 | 1.0 | 0.9060150375939849 | 0.9285714285714286 | 0.9116541353383458 |
| gap distribution | Top-1 ADE | (i) | all | min | 9.381621168813581e-07 | 5.802567577983808e-06 | 7.714242215461908e-06 | 9.381621168813581e-07 | 7.714242215461908e-06 |
| gap distribution | Top-1 ADE | (i) | all | Q1 | 0.05668272549339215 | 0.0782758873080649 | 0.03291182769866907 | 0.05668272549339215 | 0.03291182769866907 |
| gap distribution | Top-1 ADE | (i) | all | median | 0.4985268878653244 | 0.5245743994995564 | 0.48059684167213845 | 0.4985268878653244 | 0.48059684167213845 |
| gap distribution | Top-1 ADE | (i) | all | Q3 | 2.7175755983080307 | 2.9076139171351656 | 2.972543694342235 | 2.7175755983080307 | 2.972543694342235 |
| gap distribution | Top-1 ADE | (i) | all | max | 466.05885200366504 | 440.01247075199126 | 280.54889265636785 | 466.05885200366504 | 280.54889265636785 |
| f_90 distribution | Top-1 ADE | (i) | all | min | 0.0003232062055591467 | 0.0003232062055591467 | 0.0003232062055591467 | 0.0003232062055591467 | 0.0003232062055591467 |
| f_90 distribution | Top-1 ADE | (i) | all | Q1 | 0.0035984848484848482 | 0.0035714285714285713 | 0.0037593984962406013 | 0.0035714285714285713 | 0.0037593984962406013 |
| f_90 distribution | Top-1 ADE | (i) | all | median | 0.009426138876603273 | 0.009433962264150943 | 0.00974025974025974 | 0.009453781512605041 | 0.00974025974025974 |
| f_90 distribution | Top-1 ADE | (i) | all | Q3 | 0.025179601400762176 | 0.024553571428571428 | 0.025310173697270472 | 0.025105340173833323 | 0.025274725274725275 |
| f_90 distribution | Top-1 ADE | (i) | all | max | 0.4166666666666667 | 0.2722689075630252 | 0.7857142857142857 | 0.4166666666666667 | 0.7857142857142857 |
| n_90 distribution | Top-1 ADE | (i) | all | min | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| n_90 distribution | Top-1 ADE | (i) | all | Q1 | 2.0 | 2.0 | 2.0 | 2.0 | 2.0 |
| n_90 distribution | Top-1 ADE | (i) | all | median | 4.0 | 4.0 | 4.0 | 4.0 | 4.0 |
| n_90 distribution | Top-1 ADE | (i) | all | Q3 | 11.0 | 11.0 | 11.0 | 11.0 | 11.0 |
| n_90 distribution | Top-1 ADE | (i) | all | max | 182.0 | 648.0 | 303.0 | 182.0 | 303.0 |
| rel_gap distribution | Top-1 ADE | (i) | all | min | 8.18731208532088e-08 | 5.927249507031386e-06 | 1.0992221296135448e-06 | 8.18731208532088e-08 | 1.0992221296135448e-06 |
| rel_gap distribution | Top-1 ADE | (i) | all | Q1 | 0.009962674403791054 | 0.009756295742982517 | 0.008403038842497636 | 0.00992982857246053 | 0.00843797626628379 |
| rel_gap distribution | Top-1 ADE | (i) | all | median | 0.03583442615314694 | 0.03389173145626842 | 0.03240449402020543 | 0.03588433657015367 | 0.03242384042576178 |
| rel_gap distribution | Top-1 ADE | (i) | all | Q3 | 0.09388403756766567 | 0.09663841653721007 | 0.09138415208249351 | 0.09377595129873725 | 0.09124480317387147 |
| rel_gap distribution | Top-1 ADE | (i) | all | max | 1.0306296181547916 | 0.926923039037354 | 0.8742426661458826 | 1.0306296181547916 | 0.8742426661458826 |
| H_w > m | Top-1 ADE | (i) | all | count | 1756 | 1734 | 1711 | 1763 | 1713 |
| H_w > m | Top-1 ADE | (i) | all | share (window count ratio) | 0.7152749490835031 | 0.7063136456211813 | 0.6969450101832994 | 0.7181262729124236 | 0.6977596741344195 |
| H_w > m | Top-1 ADE | (i) | all | share (day-equal mean of 0/1 indicator) | 0.7090235346973308 | 0.6996867016841344 | 0.6926774316454284 | 0.7115283004925378 | 0.6933371538676506 |
| H_w > m | Top-1 ADE | (ii) | all | count | 1756 | 1734 | 1711 | 1763 | 1713 |
| H_w > m | Top-1 ADE | (ii) | all | share (window count ratio) | 0.602401372212693 | 0.5948542024013722 | 0.5869639794168096 | 0.604802744425386 | 0.5876500857632934 |
| H_w > m | Top-1 ADE | (ii) | all | share (day-equal mean of 0/1 indicator) | 0.6079434523809524 | 0.6011875 | 0.5934360119047619 | 0.6103809523809524 | 0.5939047619047619 |
| support windows with H_w <= m | Top-1 ADE |  | all | count | 699 | 721 | 744 | 692 | 742 |
| support windows with f_pos = 0 | Top-1 ADE |  | all | count | 699 | 721 | 744 | 692 | 742 |

#### `THREE_SEED_CL155_T2_A2_candidate_count.csv`（行键一致：是；73 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 32.37626436615604 | 36.706805064892464 | 38.32307370646675 | 32.37626436615604 | 38.32307370646675 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 52.73727671580464 | 57.52172168204021 | 58.746716978571726 | 52.73727671580464 | 58.746716978571726 |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 35.96981113605535 | 40.83667602171318 | 43.016561358533586 | 35.96981113605535 | 43.016561358533586 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 57.23259267205583 | 62.627863923936545 | 64.5521334128006 | 57.23259267205583 | 64.5521334128006 |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 39.90795162145344 | 44.66349811779277 | 47.80032116913093 | 39.90795162145344 | 47.80032116913093 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 61.861149513692695 | 68.05786774872158 | 70.86784415592429 | 61.861149513692695 | 70.86784415592429 |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 44.810478278956616 | 50.43726365416394 | 54.41312194358502 | 44.810478278956616 | 54.41312194358502 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 66.16395919118067 | 72.56255136874253 | 77.31023794355008 | 66.16395919118067 | 77.31023794355008 |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 51.243555603507204 | 59.19620529747707 | 64.21856946074936 | 51.243555603507204 | 64.21856946074936 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 73.9504734238462 | 80.90549290882616 | 85.32718503331527 | 73.9504734238462 | 85.32718503331527 |
| own support (L_w >= n): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 66.32832617998268 | 69.08384691952764 | 57.640729795313426 | 69.08384691952764 |
| own support (L_w >= n): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 92.8625284013237 | 93.59532013325921 | 81.668008282383 | 93.59532013325921 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 28.986852559738036 | 37.26323801727664 | 34.88038271884381 | 28.986852559738036 | 34.88038271884381 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=1 | day-equal mean | 51.15664125884445 | 57.858719841942005 | 52.83558093203872 | 51.15664125884445 | 52.83558093203872 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 33.17700510184328 | 41.73546738921146 | 39.95483389955482 | 33.17700510184328 | 39.95483389955482 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=2 | day-equal mean | 55.507384753366296 | 63.12818161203457 | 58.54451583188287 | 55.507384753366296 | 58.54451583188287 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 37.481491386196666 | 46.063708681521526 | 45.08382171748964 | 37.481491386196666 | 45.08382171748964 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=4 | day-equal mean | 59.85419373335176 | 68.34747687279544 | 64.53841591998528 | 59.85419373335176 | 64.53841591998528 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 42.57517543719731 | 51.024288248100426 | 51.00058239398998 | 42.57517543719731 | 51.00058239398998 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=8 | day-equal mean | 65.24208768405748 | 74.56327343788507 | 71.51841869549942 | 65.24208768405748 | 71.51841869549942 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 49.20858066809363 | 57.54819230819682 | 58.83442207950494 | 49.20858066809363 | 58.83442207950494 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=16 | day-equal mean | 72.43434834950622 | 82.74538654825525 | 81.04606534255 | 72.43434834950622 | 81.04606534255 |
| common support (L_w >= 32): H^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 57.640729795313426 | 66.32832617998268 | 69.08384691952764 | 57.640729795313426 | 69.08384691952764 |
| common support (L_w >= 32): W^(n) | Top-1 ADE | (i) | n=32 | day-equal mean | 81.668008282383 | 92.8625284013237 | 93.59532013325921 | 81.668008282383 | 93.59532013325921 |
| common support (L_w >= 32): H with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 69.59237842300891 | 78.99706903713879 | 83.5433400141292 | 69.59237842300891 | 83.5433400141292 |
| common support (L_w >= 32): W with all candidates | Top-1 ADE | (i) | all candidates | day-equal mean | 92.18814225136151 | 104.4451614775168 | 107.29719459394542 | 92.18814225136151 | 107.29719459394542 |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c1 | 50.52551330922305 | 54.66865260820809 | 59.100709656833814 | 50.52551330922305 | 59.100709656833814 |
| S0 loss tertile cut points on the common support | Top-1 ADE |  | all | c2 | 350.93174464145864 | 366.3899962296912 | 331.8838177260203 | 350.93174464145864 | 331.8838177260203 |
| S0 tertile layer | Top-1 ADE |  | S0 < c1 | windows | 482 | 482 | 482 | 482 | 482 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 1.424473043116742 | 1.69082172356927 | 1.0221588430718347 | 1.424473043116742 | 1.0221588430718347 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=1 | day-equal mean | 7.7321811381940035 | 11.12508899251985 | 5.60299912266357 | 7.7321811381940035 | 5.60299912266357 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 1.623302470227486 | 1.8801155072089624 | 1.1842416633319284 | 1.623302470227486 | 1.1842416633319284 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=2 | day-equal mean | 8.230654510356882 | 11.85667406344184 | 6.4813546898664 | 8.230654510356882 | 6.4813546898664 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 1.79894531229617 | 2.053477021877926 | 1.3319167443069666 | 1.79894531229617 | 1.3319167443069666 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=4 | day-equal mean | 8.690164311204358 | 12.606142352198027 | 7.640924752937868 | 8.690164311204358 | 7.640924752937868 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 1.966330289786325 | 2.1982451824562137 | 1.4790792592181887 | 1.966330289786325 | 1.4790792592181887 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=8 | day-equal mean | 9.315907300103714 | 13.535195357991434 | 8.989592854981112 | 9.315907300103714 | 8.989592854981112 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 2.1503151811925636 | 2.346221689354903 | 1.6332728671915697 | 2.1503151811925636 | 1.6332728671915697 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=16 | day-equal mean | 10.132804554922068 | 14.791165246836178 | 11.041630019303822 | 10.132804554922068 | 11.041630019303822 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 2.3359466988567514 | 2.5028417921447708 | 1.80748144483703 | 2.3359466988567514 | 1.80748144483703 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 < c1; n=32 | day-equal mean | 11.317094422725141 | 16.313551067200383 | 13.855998543607289 | 11.317094422725141 | 13.855998543607289 |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 2.4595387198465843 | 2.644133930760916 | 1.941377713732237 | 2.4595387198465843 | 1.941377713732237 |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 < c1 | day-equal mean | 12.81723230142891 | 18.31180278089085 | 16.915945822439756 | 12.81723230142891 | 16.915945822439756 |
| S0 tertile layer | Top-1 ADE |  | c1 <= S0 < c2 | windows | 481 | 481 | 481 | 481 | 481 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 23.255360438275883 | 30.9246884955875 | 28.421307037091413 | 23.255360438275883 | 28.421307037091413 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=1 | day-equal mean | 68.39115756004384 | 76.61353173244727 | 85.20677849985604 | 68.39115756004384 | 85.20677849985604 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 27.208745267543183 | 35.320648341543446 | 33.4464102264506 | 27.208745267543183 | 33.4464102264506 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=2 | day-equal mean | 74.03409109532028 | 83.35875481901009 | 93.55264156303961 | 74.03409109532028 | 93.55264156303961 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 31.199537601580356 | 39.31710233876889 | 38.146012867829825 | 31.199537601580356 | 38.146012867829825 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=4 | day-equal mean | 79.71951554851847 | 90.1592628837756 | 102.4731936091052 | 79.71951554851847 | 102.4731936091052 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 35.628628556299894 | 43.5404756467041 | 43.56377866164907 | 35.628628556299894 | 43.56377866164907 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=8 | day-equal mean | 86.99586749521599 | 97.99954218883575 | 113.15838539681307 | 86.99586749521599 | 113.15838539681307 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 40.67655750465828 | 48.56379871171233 | 50.548507052276776 | 40.67655750465828 | 50.548507052276776 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=16 | day-equal mean | 96.94477593566323 | 109.52565837991136 | 127.0692088253777 | 96.94477593566323 | 127.0692088253777 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 47.167470073057956 | 54.44971219982011 | 58.75003347316933 | 47.167470073057956 | 58.75003347316933 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | c1 <= S0 < c2; n=32 | day-equal mean | 109.92361266577944 | 124.40380734258157 | 144.84906694064134 | 109.92361266577944 | 144.84906694064134 |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 53.75457475893923 | 61.326993799793186 | 67.11811014616744 | 53.75457475893923 | 67.11811014616744 |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | c1 <= S0 < c2 | day-equal mean | 126.28097054973391 | 146.05047435725362 | 164.2762580039466 | 126.28097054973391 | 164.2762580039466 |
| S0 tertile layer | Top-1 ADE |  | S0 >= c2 | windows | 482 | 482 | 482 | 482 | 482 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 67.02230597916703 | 80.58707389520305 | 81.99387846598283 | 67.02230597916703 | 81.99387846598283 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=1 | day-equal mean | 83.27136626868575 | 96.47516209668672 | 68.8862986349812 | 83.27136626868575 | 68.8862986349812 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 74.79888865819768 | 89.24253039971393 | 91.8724547351567 | 74.79888865819768 | 91.8724547351567 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=2 | day-equal mean | 89.95798492949767 | 105.00530623043039 | 76.8872639363188 | 89.95798492949767 | 76.8872639363188 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 83.19996291520431 | 98.11680192097023 | 102.39723236099076 | 83.19996291520431 | 102.39723236099076 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=4 | day-equal mean | 96.21842117568616 | 112.97450872250865 | 85.17150160941526 | 96.21842117568616 | 85.17150160941526 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 93.54807998997157 | 108.95408476955397 | 115.17603752258626 | 93.54807998997157 | 115.17603752258626 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=8 | day-equal mean | 103.74619023876981 | 122.95019650945419 | 94.8234479913368 | 103.74619023876981 | 94.8234479913368 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 109.71582167759739 | 124.61432438973826 | 133.33516200749648 | 109.71582167759739 | 133.33516200749648 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=16 | day-equal mean | 113.70057237094825 | 135.34039745065388 | 109.21754141354405 | 113.70057237094825 | 109.21754141354405 |
| S0 tertile layer: H^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 131.06665794632121 | 146.5464698745579 | 157.58905020113747 | 131.06665794632121 | 157.58905020113747 |
| S0 tertile layer: W^(n) | Top-1 ADE | (i) | S0 >= c2; n=32 | day-equal mean | 126.97860491087364 | 151.0551748719158 | 129.21882956243326 | 126.97860491087364 | 129.21882956243326 |
| S0 tertile layer: H with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 163.12648384024507 | 179.5506309635276 | 196.22958985268946 | 163.12648384024507 | 196.22958985268946 |
| S0 tertile layer: W with all candidates | Top-1 ADE | (i) | S0 >= c2 | day-equal mean | 142.74331298951884 | 167.67591073207322 | 150.54487452306324 | 142.74331298951884 | 150.54487452306324 |

#### `THREE_SEED_CL155_T3_A3_optimal_action.csv`（行键一致：是；26 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| G_del(o*) | Top-1 ADE | (ii) | all | day-equal mean | 24.307551801616263 | 27.410996336057913 | 27.952470036227318 | 24.307551801616263 | 27.952470036227318 |
| G_fill(o*, i*) | Top-1 ADE | (ii) | all | day-equal mean | 33.04619136320389 | 36.58301211267493 | 42.396721351885915 | 33.04619136320389 | 42.396721351885915 |
| class G_del > 0, G_fill > 0 | Top-1 ADE |  | ++ | windows (among H_w > 0) | 2194 | 2200 | 2113 | 2194 | 2113 |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | contribution to H-bar (day-equal mean, others 0) | 51.156274012680875 | 55.33824798926721 | 58.776997557104515 | 51.156274012680875 | 58.776997557104515 |
| class G_del > 0, G_fill > 0 | Top-1 ADE | (ii) | ++ | share of H-bar | 0.8919430745029262 | 0.8647410801528399 | 0.8355035274369331 | 0.8919430745029262 | 0.8355035274369331 |
| class G_del > 0, G_fill <= 0 | Top-1 ADE |  | +- | windows (among H_w > 0) | 50 | 64 | 78 | 50 | 78 |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | contribution to H-bar (day-equal mean, others 0) | 0.753871086043887 | 0.6484995698793901 | 0.9551293656414088 | 0.753871086043887 | 0.9551293656414088 |
| class G_del > 0, G_fill <= 0 | Top-1 ADE | (ii) | +- | share of H-bar | 0.013144235135228265 | 0.010133754481076439 | 0.013576977173369406 | 0.013144235135228265 | 0.013576977173369406 |
| class G_del <= 0, G_fill > 0 | Top-1 ADE |  | -+ | windows (among H_w > 0) | 211 | 190 | 264 | 211 | 264 |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | contribution to H-bar (day-equal mean, others 0) | 5.443598066095392 | 8.007260889586243 | 10.617064465367303 | 5.443598066095392 | 10.617064465367303 |
| class G_del <= 0, G_fill > 0 | Top-1 ADE | (ii) | -+ | share of H-bar | 0.09491269036184558 | 0.1251251653660835 | 0.15091949538969754 | 0.09491269036184558 | 0.15091949538969754 |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE |  | -- | windows (among H_w > 0) | 0 | 0 | 0 | 0 | 0 |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | contribution to H-bar (day-equal mean, others 0) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| class G_del <= 0, G_fill <= 0 | Top-1 ADE | (ii) | -- | share of H-bar | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | count | 1896 | 1958 | 1774 | 1896 | 1774 |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (window count ratio) | 0.7723014256619145 | 0.797881010594947 | 0.7226069246435846 | 0.7723014256619145 | 0.7226069246435846 |
| o* is the slot with the largest deletion gain | Top-1 ADE | H_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7792152752099644 | 0.8053205590777186 | 0.7285249428203631 | 0.7792152752099644 | 0.7285249428203631 |
| R_w (best row mean) | Top-1 ADE | (ii) | all | day-equal mean | 27.210628674455744 | 31.627414418369472 | 32.32475152465771 | 27.210628674455744 | 32.32475152465771 |
| R_w (best row mean) | Top-1 ADE | (i) | all | day-equal mean | 31.328267218208858 | 35.5020438887314 | 36.68096174367413 | 31.328267218208858 | 36.68096174367413 |
| C_w (best column mean) | Top-1 ADE | (ii) | all | day-equal mean | 31.557600483827667 | 35.16811175831323 | 41.24526492212833 | 31.557600483827667 | 41.24526492212833 |
| C_w (best column mean) | Top-1 ADE | (i) | all | day-equal mean | 34.09162982407632 | 37.7724486520345 | 44.703619947273985 | 34.09162982407632 | 44.703619947273985 |
| R-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.47443509652472515 | 0.494224618601708 | 0.45949002237031483 | 0.47443509652472515 | 0.45949002237031483 |
| C-bar / H-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5502273913167115 | 0.5495531942882943 | 0.5862933760614264 | 0.5502273913167115 | 0.5862933760614264 |
| mean of D(o*, i) over i (row of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 27.903103676238395 | 30.489479416982835 | 31.730321997706916 | 27.903103676238395 | 31.730321997706916 |
| mean of D(o, i*) over o (column of a*) | Top-1 ADE | (i), H_w > 0 windows | all | day-equal mean | 29.67885709166193 | 32.354180906829065 | 39.33931255356468 | 29.67885709166193 | 39.33931255356468 |

#### `THREE_SEED_CL155_T4_A4_cross_metric.csv`（行键一致：是；35 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| best swap under Top-1 ADE | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| best swap under Top-1 ADE | Top-1 ADE |  | all | windows with gain < 0 | 0 | 0 | 0 | 0 | 0 |
| best swap under Top-1 ADE | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 26.938489255589296 | 39.68165096293843 | 25.391135570845304 | 39.68165096293843 |
| best swap under Top-1 ADE | prob-weighted ADE |  | all | windows with gain < 0 | 763 | 787 | 499 | 763 | 499 |
| best swap under Top-1 ADE | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 11.535557476632759 | 11.2742142564303 | 10.98478771031947 | 11.2742142564303 |
| best swap under Top-1 ADE | minADE@6 |  | all | windows with gain < 0 | 612 | 734 | 518 | 612 | 518 |
| best swap under Top-1 ADE | - |  | all | windows without abstention | 2455 | 2454 | 2455 | 2455 | 2455 |
| best swap under prob-weighted ADE | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 50.05742402717696 | 55.60252362218263 | 45.097238101958126 | 55.60252362218263 |
| best swap under prob-weighted ADE | Top-1 ADE |  | all | windows with gain < 0 | 727 | 725 | 457 | 727 | 457 |
| best swap under prob-weighted ADE | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 49.75534369391765 | 54.029151373629986 | 45.14297299856205 | 54.029151373629986 |
| best swap under prob-weighted ADE | prob-weighted ADE |  | all | windows with gain < 0 | 0 | 0 | 0 | 0 | 0 |
| best swap under prob-weighted ADE | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 11.499549902080876 | 10.30280138145304 | 10.019213231753232 | 10.30280138145304 |
| best swap under prob-weighted ADE | minADE@6 |  | all | windows with gain < 0 | 945 | 933 | 779 | 945 | 779 |
| best swap under prob-weighted ADE | - |  | all | windows without abstention | 2455 | 2453 | 2454 | 2455 | 2454 |
| best swap under minADE@6 | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 14.867602181754956 | 15.30531395428388 | 9.077367386195032 | 15.30531395428388 |
| best swap under minADE@6 | Top-1 ADE |  | all | windows with gain < 0 | 695 | 812 | 637 | 695 | 637 |
| best swap under minADE@6 | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 11.045483750000148 | 16.882099281516396 | 6.807659464748598 | 16.882099281516396 |
| best swap under minADE@6 | prob-weighted ADE |  | all | windows with gain < 0 | 1013 | 1015 | 829 | 1013 | 829 |
| best swap under minADE@6 | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 26.531948697536627 | 25.948609798255383 | 24.53865844746399 | 25.948609798255383 |
| best swap under minADE@6 | minADE@6 |  | all | windows with gain < 0 | 0 | 0 | 0 | 0 | 0 |
| best swap under minADE@6 | - |  | all | windows without abstention | 2455 | 2455 | 2455 | 2455 | 2455 |
| best same-mode swap (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 49.1597162608624 | 54.58824217761459 | 56.626551617761265 | 49.1597162608624 | 56.626551617761265 |
| best same-mode swap (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 0 | 0 | 0 | 0 |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 24.719524232135065 | 26.015038500256384 | 37.352783678022774 | 24.719524232135065 | 37.352783678022774 |
| best same-mode swap (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 750 | 770 | 489 | 750 | 489 |
| best same-mode swap (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 10.037325870525216 | 11.455457124860256 | 10.290707058022933 | 10.037325870525216 | 10.290707058022933 |
| best same-mode swap (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 630 | 755 | 551 | 630 | 551 |
| best same-mode swap (Top-1 ADE) | - |  | all | windows without abstention | 2455 | 2454 | 2454 | 2455 | 2454 |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE | (ii) | all | day-equal mean | 27.708335410948035 | 32.26840869812124 | 33.316262458160104 | 27.708335410948035 | 33.316262458160104 |
| best policy-legal deletion (Top-1 ADE) | Top-1 ADE |  | all | windows with gain < 0 | 0 | 0 | 0 | 0 | 0 |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE | (ii) | all | day-equal mean | 9.051664449581512 | 10.121676195792201 | 17.434478589777008 | 9.051664449581512 | 17.434478589777008 |
| best policy-legal deletion (Top-1 ADE) | prob-weighted ADE |  | all | windows with gain < 0 | 689 | 763 | 506 | 689 | 506 |
| best policy-legal deletion (Top-1 ADE) | minADE@6 | (ii) | all | day-equal mean | 4.642684757024014 | 6.188138257598832 | 4.833168636396885 | 4.642684757024014 | 4.833168636396885 |
| best policy-legal deletion (Top-1 ADE) | minADE@6 |  | all | windows with gain < 0 | 681 | 790 | 606 | 681 | 606 |
| best policy-legal deletion (Top-1 ADE) | - |  | all | windows without abstention | 2400 | 2414 | 2406 | 2400 | 2406 |

#### `THREE_SEED_CL155_T5_A5_concentration.csv`（行键一致：是；28 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| H: sum of c_w = omega_w * H_w | Top-1 ADE |  | all | value | 57.35374316482015 | 63.99400844873284 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| H: share of H-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.16356665685045566 | 0.16607271222790235 | 0.14931427163928357 | 0.16356665685045566 | 0.14931427163928357 |
| H: share of H-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.43682784885307113 | 0.4455910885088724 | 0.43117489165838224 | 0.43682784885307113 | 0.43117489165838224 |
| H: share of H-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6202557896604963 | 0.6318964931838982 | 0.6194499176587963 | 0.6202557896604963 | 0.6194499176587963 |
| H: share of H-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8660003208996632 | 0.8730276573605416 | 0.8723382929151013 | 0.8660003208996632 | 0.8723382929151013 |
| H: windows needed to reach 50% of H-bar | Top-1 ADE |  | all | count | 187 | 181 | 192 | 187 | 192 |
| H: day means | Top-1 ADE |  | all | min | 7.510758979254801 | 10.329969818437565 | 12.470421761500926 | 7.510758979254801 | 12.470421761500926 |
| H: day means | Top-1 ADE |  | all | Q1 | 46.50593415155015 | 46.189069313770005 | 52.44956112551113 | 46.50593415155015 | 52.44956112551113 |
| H: day means | Top-1 ADE |  | all | median | 59.29609772787314 | 63.272806589687164 | 74.92601922611755 | 59.29609772787314 | 74.92601922611755 |
| H: day means | Top-1 ADE |  | all | Q3 | 72.72827008804664 | 82.47670332100571 | 89.07096955792004 | 72.72827008804664 | 89.07096955792004 |
| H: day means | Top-1 ADE |  | all | max | 119.8277690627428 | 126.196185976205 | 124.50226051936805 | 119.8277690627428 | 124.50226051936805 |
| H: share of H-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21519750856239778 | 0.22886479960560183 | 0.2099135217093539 | 0.21519750856239778 | 0.2099135217093539 |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | min | 55.751845064873415 | 62.399080819823304 | 68.96065115397849 | 55.751845064873415 | 68.96065115397849 |
| H: leave-one-day-out H-bar | Top-1 ADE |  | all | max | 58.63176840034747 | 65.37000943925324 | 71.83326240418022 | 58.63176840034747 | 71.83326240418022 |
| W: sum of c_w = omega_w * W_w | Top-1 ADE |  | all | value | 78.66975550896936 | 86.32141789836756 | 95.50716852009282 | 78.66975550896936 | 95.50716852009282 |
| W: share of W-bar from the top 1% windows by c_w | Top-1 ADE |  | all | share | 0.19812280717897793 | 0.20193665242660572 | 0.16495185295078524 | 0.19812280717897793 | 0.16495185295078524 |
| W: share of W-bar from the top 5% windows by c_w | Top-1 ADE |  | all | share | 0.4640322517844678 | 0.46348857269498045 | 0.42262052900635333 | 0.4640322517844678 | 0.42262052900635333 |
| W: share of W-bar from the top 10% windows by c_w | Top-1 ADE |  | all | share | 0.6415330160387613 | 0.6441409547257949 | 0.6098110695520859 | 0.6415330160387613 | 0.6098110695520859 |
| W: share of W-bar from the top 25% windows by c_w | Top-1 ADE |  | all | share | 0.8707243633469439 | 0.8762393838900613 | 0.8663849864032171 | 0.8707243633469439 | 0.8663849864032171 |
| W: windows needed to reach 50% of W-bar | Top-1 ADE |  | all | count | 170 | 171 | 200 | 170 | 200 |
| W: day means | Top-1 ADE |  | all | min | 8.419656372940356 | 14.497285288749657 | 12.142418176682098 | 8.419656372940356 | 12.142418176682098 |
| W: day means | Top-1 ADE |  | all | Q1 | 57.14067162537374 | 52.7182692395571 | 58.95642417209875 | 57.14067162537374 | 58.95642417209875 |
| W: day means | Top-1 ADE |  | all | median | 84.69570423704144 | 90.57118093087257 | 102.87049015883159 | 84.69570423704144 | 102.87049015883159 |
| W: day means | Top-1 ADE |  | all | Q3 | 103.57195783533956 | 114.02753209670732 | 130.78952132690512 | 103.57195783533956 | 130.78952132690512 |
| W: day means | Top-1 ADE |  | all | max | 150.6119874191798 | 187.6958039638449 | 165.67538781194588 | 150.6119874191798 | 165.67538781194588 |
| W: share of W-bar from the 5 days with the largest day mean | Top-1 ADE |  | all | share | 0.21080864967555257 | 0.2190291666194247 | 0.2032874892727216 | 0.21080864967555257 | 0.2032874892727216 |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | min | 76.82508289588704 | 83.72207466591942 | 93.70798341004532 | 76.82508289588704 | 93.70798341004532 |
| W: leave-one-day-out W-bar | Top-1 ADE |  | all | max | 80.47104010220087 | 88.1630623242552 | 97.64472622120591 | 80.47104010220087 | 97.64472622120591 |

#### `THREE_SEED_CL158_T1_A_swap_vs_deletion.csv`（行键一致：是；39 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| H-bar | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| Hd-bar (policy-legal deletions) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 27.708335410948035 | 32.26840869812124 | 33.316262458160104 | 27.708335410948035 | 33.316262458160104 |
| Hc-bar = mean of max(H_w, Hd_w) | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 57.3839735681561 | 64.02384677890615 | 70.37688694760098 | 57.3839735681561 | 70.37688694760098 |
| mean of (H_w - Hd_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 29.675638157208073 | 31.7554380807849 | 37.06062448944087 | 29.675638157208073 | 37.06062448944087 |
| mean of (Hd_w - H_w)+ | Top-1 ADE | (ii) | deletions on support windows only | day-equal mean | 0.03023040333595254 | 0.029838330173299798 | 0.027695559487748007 | 0.03023040333595254 | 0.027695559487748007 |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 1474 | 1465 | 1454 | 1482 | 1461 |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.6004073319755601 | 0.5967413441955194 | 0.5922606924643584 | 0.6036659877800408 | 0.595112016293279 |
| category 1: H_w > Hd_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.5874268467265551 | 0.5826165187738849 | 0.5819447952508406 | 0.5901004578376662 | 0.58499666599914 |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 8 | 10 | 9 | 9 | 9 |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.003258655804480652 | 0.004073319755600814 | 0.0036659877800407333 | 0.0036659877800407333 | 0.0036659877800407333 |
| category 2: Hd_w > H_w + m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.0024816176470588234 | 0.003014202556022409 | 0.0028252323656735422 | 0.0027316176470588236 | 0.0028252323656735422 |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 276 | 267 | 250 | 274 | 245 |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.11242362525458248 | 0.10875763747454176 | 0.10183299389002037 | 0.11160896130346232 | 0.09979633401221996 |
| category 3: \|H_w - Hd_w\| <= m and max(H_w, Hd_w) > m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.11962102270466932 | 0.11705760461504255 | 0.10842823736224746 | 0.11920217738876518 | 0.10603608883617037 |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | count | 697 | 713 | 742 | 690 | 740 |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (window count ratio) | 0.2839103869653768 | 0.2904276985743381 | 0.3022403258655805 | 0.28105906313645623 | 0.3014256619144603 |
| category 4: H_w <= m and Hd_w <= m | Top-1 ADE | support (2,455) | deletions on support windows only | share (day-equal mean of 0/1 indicator) | 0.2904705129217168 | 0.2973116740550502 | 0.3068017350212383 | 0.2879657471265098 | 0.3061420127990161 |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | min | -15.016605292374834 | -13.802872333158575 | -11.684930238435982 | -15.016605292374834 | -11.684930238435982 |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q1 | 0.5514447498995332 | 0.4627284504359847 | 0.33753784290663313 | 0.5514447498995332 | 0.33753784290663313 |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | median | 7.352095892915145 | 7.019093177847935 | 7.360216606363849 | 7.352095892915145 | 7.360216606363849 |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | Q3 | 23.394020545096495 | 24.13897333338268 | 29.232696629253212 | 23.394020545096495 | 29.232696629253212 |
| H_w - Hd_w distribution | Top-1 ADE | support windows | all | max | 1485.8042479803432 | 1558.9848095634259 | 1537.526200066149 | 1485.8042479803432 | 1537.526200066149 |
| H-bar | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| Hd_all-bar (all-slot deletion reference) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 30.966974950827193 | 36.87667482869823 | 37.67693444807014 | 30.966974950827193 | 37.67693444807014 |
| Hc_all-bar = mean of max(H_w, Hd_all_w) | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 60.64261310803526 | 68.63211290948314 | 74.73755893751101 | 60.64261310803526 | 74.73755893751101 |
| mean of (H_w - Hd_all_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 29.675638157208073 | 31.7554380807849 | 37.06062448944087 | 29.675638157208073 | 37.06062448944087 |
| mean of (Hd_all_w - H_w)+ | Top-1 ADE | (ii) | all-slot deletions on all windows | day-equal mean | 3.28886994321511 | 4.638104460750287 | 4.388367549397784 | 3.28886994321511 | 4.388367549397784 |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 1474 | 1465 | 1454 | 1482 | 1461 |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.5056603773584906 | 0.5025728987993139 | 0.4987993138936535 | 0.5084048027444253 | 0.5012006861063465 |
| category 1: H_w > Hd_all_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.5126428571428572 | 0.5094702380952381 | 0.509985119047619 | 0.5147991071428571 | 0.5122886904761905 |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 307 | 329 | 310 | 308 | 310 |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.10531732418524871 | 0.11286449399656946 | 0.10634648370497427 | 0.10566037735849057 | 0.10634648370497427 |
| category 2: Hd_all_w > H_w + m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.08724702380952382 | 0.09194791666666666 | 0.08709821428571428 | 0.08749702380952382 | 0.08709821428571428 |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 276 | 267 | 250 | 274 | 245 |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.09468267581475129 | 0.09159519725557462 | 0.08576329331046312 | 0.09399656946826758 | 0.08404802744425385 |
| category 3: \|H_w - Hd_all_w\| <= m and max(H_w, Hd_all_w) > m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.09380059523809524 | 0.09173809523809524 | 0.08190625 | 0.09383184523809525 | 0.08007142857142857 |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | count | 858 | 854 | 901 | 851 | 899 |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (window count ratio) | 0.2943396226415094 | 0.29296740994854203 | 0.3090909090909091 | 0.2919382504288165 | 0.3084048027444254 |
| category 4: H_w <= m and Hd_all_w <= m | Top-1 ADE | all windows (2,915) | all-slot deletions on all windows | share (day-equal mean of 0/1 indicator) | 0.3063095238095238 | 0.30684374999999997 | 0.32101041666666663 | 0.30387202380952383 | 0.32054166666666667 |

#### `THREE_SEED_CL158_T2_B_worst_swap.csv`（行键一致：是；67 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| W-bar | Top-1 ADE | (ii) | all | day-equal mean | 78.66975550896936 | 86.32141789836756 | 95.50716852009282 | 78.66975550896936 | 95.50716852009282 |
| W-bar | Top-1 ADE | (i) | all | day-equal mean | 85.73003763167935 | 93.99460777747696 | 103.75390473190706 | 85.73003763167935 | 103.75390473190706 |
| windows with W_w > 0 | Top-1 ADE |  | all | windows | 2455 | 2454 | 2453 | 2455 | 2453 |
| support windows with W_w = 0 | Top-1 ADE |  | all | windows | 0 | 1 | 2 | 0 | 2 |
| -G_del(o-) | Top-1 ADE | (ii) | all | day-equal mean | 45.85197580691351 | 49.35871789676885 | 48.84484809889257 | 45.85197580691351 | 48.84484809889257 |
| -G_fill(o-, i-) | Top-1 ADE | (ii) | all | day-equal mean | 32.81777970205585 | 36.962700001598705 | 46.66232042120025 | 32.81777970205585 | 46.66232042120025 |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | -- | windows (among W_w > 0) | 2194 | 2292 | 2189 | 2194 | 2189 |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | contribution to W-bar (day-equal mean, others 0) | 73.78288796546744 | 80.47381122920406 | 85.1758374401758 | 73.78288796546744 | 85.1758374401758 |
| class G_del(o-) < 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | -- | share of W-bar | 0.9378812415027176 | 0.9322577546623677 | 0.8918266425441823 | 0.9378812415027176 | 0.8918266425441823 |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | -+ | windows (among W_w > 0) | 69 | 50 | 42 | 69 | 42 |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | contribution to W-bar (day-equal mean, others 0) | 0.7288334662349769 | 0.389853111310377 | 0.48859492563188595 | 0.7288334662349769 | 0.48859492563188595 |
| class G_del(o-) < 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | -+ | share of W-bar | 0.009264468429063321 | 0.004516296427954638 | 0.0051157932247682045 | 0.009264468429063321 | 0.0051157932247682045 |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE |  | +- | windows (among W_w > 0) | 192 | 112 | 222 | 192 | 222 |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | contribution to W-bar (day-equal mean, others 0) | 4.158034077266948 | 5.457753557853129 | 9.842736154285127 | 4.158034077266948 | 9.842736154285127 |
| class G_del(o-) >= 0, G_fill(o-, i-) < 0 | Top-1 ADE | (ii) | +- | share of W-bar | 0.05285429006821915 | 0.06322594890967774 | 0.10305756423104942 | 0.05285429006821915 | 0.10305756423104942 |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE |  | ++ | windows (among W_w > 0) | 0 | 0 | 0 | 0 | 0 |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | contribution to W-bar (day-equal mean, others 0) | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| class G_del(o-) >= 0, G_fill(o-, i-) >= 0 | Top-1 ADE | (ii) | ++ | share of W-bar | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | count | 1924 | 2044 | 1933 | 1924 | 1933 |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (window count ratio) | 0.7837067209775967 | 0.8329258353708231 | 0.7880146759070525 | 0.7837067209775967 | 0.7880146759070525 |
| o- is the slot with the smallest deletion gain (ties: smaller slot) | Top-1 ADE | W_w > 0 | all | share (day-equal mean of 0/1 indicator) | 0.7772941887268443 | 0.8434988735047959 | 0.7956909010002705 | 0.7772941887268443 | 0.7956909010002705 |
| R-_w (worst row mean) | Top-1 ADE | (ii) | all | day-equal mean | 46.987731760954055 | 51.452233220017796 | 51.95045976439926 | 46.987731760954055 | 51.95045976439926 |
| R-_w (worst row mean) | Top-1 ADE | (i) | all | day-equal mean | 51.56190335026705 | 56.18140635579194 | 56.858641577384596 | 51.56190335026705 | 56.858641577384596 |
| C-_w (worst column mean) | Top-1 ADE | (ii) | all | day-equal mean | 30.57156893431387 | 33.97887253823033 | 42.029232811423455 | 30.57156893431387 | 42.029232811423455 |
| C-_w (worst column mean) | Top-1 ADE | (i) | all | day-equal mean | 33.35048339218962 | 36.42841916612218 | 45.58669200049881 | 33.35048339218962 | 45.58669200049881 |
| R-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.5972782228310961 | 0.5960540787292932 | 0.5439430418615113 | 0.5972782228310961 | 0.5439430418615113 |
| C-bar / W-bar | Top-1 ADE | (ii) | all | ratio of means | 0.388606380387547 | 0.3936320019469109 | 0.44006364613962284 | 0.388606380387547 | 0.44006364613962284 |
| R-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.6014450101117611 | 0.5977088227102977 | 0.5480144744846318 | 0.6014450101117611 | 0.5480144744846318 |
| C-bar / W-bar | Top-1 ADE | (i) | all | ratio of means | 0.389017482244354 | 0.3875586060464543 | 0.4393732661752989 | 0.389017482244354 | 0.4393732661752989 |
| worst deletion row: windows | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | windows | 1585 | 1616 | 1565 | 1596 | 1568 |
| worst deletion row: -G_del(o_d) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 83.78076560678394 | 89.15021099720892 | 94.51357750319406 | 83.25021898142617 | 94.37005837633191 |
| worst deletion row: mean over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 3.0755388175504104 | 3.2028011566590893 | 4.0776555740029625 | 3.074715211448569 | 4.066362941408944 |
| worst deletion row: share of i with G_fill(o_d, i) > m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.34328302814516765 | 0.35353104151248527 | 0.35853928325499684 | 0.3488514971704846 | 0.36138041813405597 |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.13861386138613863 | 0.14814814814814814 | 0.15 | 0.14285714285714285 | 0.15384615384615385 |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.31521739130434784 | 0.3333333333333333 | 0.3191489361702128 | 0.3181818181818182 | 0.3228287841191067 |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.5 | 0.5357142857142857 | 0.5161290322580645 | 0.5 | 0.52 |
| worst deletion row: share of i with G_fill(o_d, i) > m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| worst deletion row: share of i with G_fill(o_d, i) < -m | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.25011138961614 | 0.2605078097731766 | 0.2975560963782192 | 0.25439491691465943 | 0.3013975495148328 |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.09090909090909091 | 0.09090909090909091 | 0.125 | 0.09460538321167883 | 0.1312929061784897 |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.2127659574468085 | 0.23076923076923078 | 0.2692307692307692 | 0.2222222222222222 | 0.2755457133818412 |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.3829787234042553 | 0.4026943206047684 | 0.46 | 0.38803854875283444 | 0.4644933554817276 |
| worst deletion row: share of i with G_fill(o_d, i) < -m distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 0.1489977941707576 | 0.1532135075008223 | 0.16200229719916207 | 0.14962809282161293 | 0.16210439524947762 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | median | 0.07142857142857142 | 0.06451612903225806 | 0.075 | 0.07142857142857142 | 0.075 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | Q3 | 0.24324324324324326 | 0.23809523809523808 | 0.24561403508771928 | 0.25 | 0.24834070796460178 |
| worst deletion row: share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered) distribution | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | max | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| worst deletion row: max over i of G_fill(o_d, i) | Top-1 ADE |  | item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m | day-equal mean | 65.26821697496044 | 73.09475440493847 | 89.98314732355338 | 65.10279112559054 | 89.8578742641761 |
| best deletion row: windows | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | windows | 1521 | 1545 | 1511 | 1533 | 1517 |
| best deletion row: G_del(o_b) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 52.32308478832569 | 57.45013863721855 | 61.856342687723554 | 51.97970821207982 | 61.65076135956402 |
| best deletion row: mean over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -2.0728499950469383 | -2.266951359979797 | -3.4902336435404004 | -2.0715067482822276 | -3.475254351059551 |
| best deletion row: share of i with G_fill(o_b, i) < -m | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.2999686218917187 | 0.30907381815591084 | 0.33725865887303846 | 0.3029282287419611 | 0.3393500666303778 |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.10869565217391304 | 0.13333333333333333 | 0.1608920748705695 | 0.1111111111111111 | 0.16666666666666666 |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.2542372881355932 | 0.27419354838709675 | 0.3068181818181818 | 0.2602739726027397 | 0.3137254901960784 |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.4583333333333333 | 0.4731182795698925 | 0.5 | 0.4666666666666667 | 0.5 |
| best deletion row: share of i with G_fill(o_b, i) < -m distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | 0.14154720459214704 | 0.14501990966548473 | 0.1558927654047187 | 0.14176739656568874 | 0.15579034881442116 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | median | 0.07142857142857142 | 0.07377049180327869 | 0.08450704225352113 | 0.07142857142857142 | 0.08571428571428572 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | Q3 | 0.23529411764705882 | 0.22695035460992907 | 0.25 | 0.23529411764705882 | 0.25 |
| best deletion row: share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost) distribution | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | max | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| best deletion row: min over i of G_fill(o_b, i) | Top-1 ADE |  | item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m | day-equal mean | -56.19826944187789 | -62.86564976598139 | -78.29307975709672 | -55.76243150837634 | -78.01540131288084 |

#### `THREE_SEED_CL158_T3_C_constrained_headroom.csv`（行键一致：是；99 行）

| 项 | 指标 | 口径 | 层 | 统计量 | 种子 1 甲 | 种子 2 | 种子 3 甲 | 种子 1 乙 | 种子 3 乙 |
|---|---|---|---|---|---|---|---|---|---|
| S0 prob-weighted ADE | prob-weighted ADE | all windows | all | day-equal mean | 416.1884522451708 | 422.88575282862314 | 426.1811237028727 | 416.1884522451708 | 426.1811237028727 |
| S0 minADE@6 | minADE@6 | all windows | all | day-equal mean | 123.62276771990908 | 123.8370636509273 | 125.00055705902889 | 123.62276771990908 | 125.00055705902889 |
| tolerance (a) | prob-weighted ADE |  | all | eps_pw | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| tolerance (a) | minADE@6 |  | all | eps_min | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| tolerance (b) | prob-weighted ADE |  | all | eps_pw | 3.2495481599264364 | 3.2495481599264364 | 3.2495481599264364 | 3.1454873288697844 | 3.160639528117274 |
| tolerance (b) | minADE@6 |  | all | eps_min | 3.2495481599264364 | 3.2495481599264364 | 3.2495481599264364 | 3.1454873288697844 | 3.160639528117274 |
| tolerance (c) | prob-weighted ADE |  | all | eps_pw | 4.161884522451708 | 4.228857528286231 | 4.261811237028727 | 4.161884522451708 | 4.261811237028727 |
| tolerance (c) | minADE@6 |  | all | eps_min | 1.2362276771990908 | 1.238370636509273 | 1.250005570590289 | 1.2362276771990908 | 1.250005570590289 |
| no constraint | Top-1 ADE | (ii) | none | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 54.674476368366456 | 61.20979221611316 | 67.77587238868482 | 54.674476368366456 | 67.77587238868482 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | ratio of means | 0.9532852321642868 | 0.9564925482852009 | 0.9634207735916746 | 0.9532852321642868 | 0.9634207735916746 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 36.735539111774315 | 40.34831165077547 | 45.93829037531715 | 36.735539111774315 | 45.93829037531715 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (a) | day-equal mean | 10.7285153845814 | 11.753213214397386 | 10.895787608593846 | 10.7285153845814 | 10.895787608593846 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2453 | 2453 | 2452 | 2453 | 2452 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 1692 | 1667 | 1956 | 1692 | 1956 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2152 | 2128 | 2416 | 2152 | 2416 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (a) | count | 73 | 40 | 19 | 79 | 19 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (a) | count | 2 | 1 | 3 | 2 | 3 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 55.034238214520585 | 61.60001309395053 | 68.17371611435901 | 55.02890386166522 | 68.17334003126368 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | ratio of means | 0.9595579151018288 | 0.9625903203625663 | 0.9690760443605922 | 0.9594649071731215 | 0.9690706984129288 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 36.01151915195915 | 39.651095212935104 | 45.45387515234767 | 36.02469320261096 | 45.45792891529371 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (b) | day-equal mean | 10.739063376979617 | 11.770815871895227 | 10.941131262656967 | 10.7419402327485 | 10.939556592571895 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2455 | 2453 | 2454 | 2455 | 2454 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 1808 | 1767 | 2057 | 1807 | 2057 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (b) | count | 2268 | 2228 | 2517 | 2267 | 2517 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (b) | count | 58 | 30 | 10 | 63 | 11 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (b) | count | 0 | 1 | 1 | 0 | 1 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 55.075705652376406 | 61.64790846380307 | 68.32350055690111 | 55.075705652376406 | 68.32350055690111 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | ratio of means | 0.9602809269850576 | 0.9633387555835122 | 0.9712052009235405 | 0.9602809269850576 | 0.9712052009235405 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 35.859042540787264 | 39.400101301998795 | 45.27906536446037 | 35.859042540787264 | 45.27906536446037 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw; tolerance (c) | day-equal mean | 10.756351799619114 | 11.561367615865937 | 11.012579103832142 | 10.756351799619114 | 11.012579103832142 |
| windows without abstention | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2455 | 2454 | 2454 | 2455 | 2454 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 1832 | 1793 | 2086 | 1832 | 2086 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw; tolerance (c) | count | 2292 | 2254 | 2546 | 2292 | 2546 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw; tolerance (c) | count | 54 | 26 | 10 | 57 | 11 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw; tolerance (c) | count | 0 | 0 | 1 | 0 | 1 |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 44.81496608855874 | 52.43479783881783 | 58.352182681358386 | 44.81496608855874 | 58.352182681358386 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (a) | ratio of means | 0.7813782259995108 | 0.8193704240425042 | 0.8294648670434902 | 0.7813782259995108 | 0.8294648670434902 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 22.086431377034085 | 26.02744741357419 | 36.05063815554934 | 22.086431377034085 | 36.05063815554934 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (a) | day-equal mean | 16.824190067841663 | 18.063839381908362 | 17.328952058748353 | 16.824190067841663 | 17.328952058748353 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (a) | count | 2448 | 2441 | 2448 | 2448 | 2448 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (a) | count | 1843 | 1720 | 1937 | 1843 | 1937 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (a) | count | 2303 | 2181 | 2397 | 2303 | 2397 |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (a) | count | 69 | 56 | 41 | 68 | 42 |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (a) | count | 7 | 13 | 7 | 7 | 7 |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 46.38117658960709 | 54.52969536248544 | 59.65418240524108 | 46.336343191923675 | 59.61360517773795 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (b) | ratio of means | 0.8086861298018391 | 0.8521062625131617 | 0.8479725385346893 | 0.8079044302089359 | 0.8473957411799158 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 21.999845704355394 | 24.045020975074344 | 36.50411679892971 | 21.96572650460651 | 36.500546949820574 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (b) | day-equal mean | 16.296395416581863 | 17.441635168599593 | 16.768148945592973 | 16.307291031768536 | 16.780716728495342 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (b) | count | 2454 | 2451 | 2455 | 2454 | 2455 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (b) | count | 1992 | 1963 | 2010 | 1988 | 2007 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (b) | count | 2452 | 2424 | 2470 | 2448 | 2467 |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (b) | count | 6 | 15 | 11 | 6 | 12 |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (b) | count | 1 | 3 | 0 | 1 | 0 |
| Hk-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 45.65440989046977 | 53.58186441153502 | 58.78280471409554 | 45.65440989046977 | 58.78280471409554 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_min >= -eps_min; tolerance (c) | ratio of means | 0.79601447736847 | 0.8372950173055772 | 0.8355860750380703 | 0.79601447736847 | 0.8355860750380703 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 21.91159201923871 | 24.34168161006452 | 36.098673910318524 | 21.91159201923871 | 36.098673910318524 |
| gain of the chosen action | minADE@6 | (ii) | D_min >= -eps_min; tolerance (c) | day-equal mean | 16.614347421522616 | 17.812649173278768 | 17.13821818226142 | 16.614347421522616 | 17.13821818226142 |
| windows without abstention | - |  | D_min >= -eps_min; tolerance (c) | count | 2452 | 2451 | 2452 | 2452 | 2452 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_min >= -eps_min; tolerance (c) | count | 1935 | 1896 | 1970 | 1935 | 1970 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_min >= -eps_min; tolerance (c) | count | 2395 | 2357 | 2430 | 2395 | 2430 |
| H_w > m but Hk_w <= m | - |  | D_min >= -eps_min; tolerance (c) | count | 23 | 27 | 19 | 21 | 20 |
| Hk_w = 0 while H_w > 0 | - |  | D_min >= -eps_min; tolerance (c) | count | 3 | 3 | 3 | 3 | 3 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 42.79866007359979 | 50.16199485810198 | 56.21115317167945 | 42.79866007359979 | 56.21115317167945 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | ratio of means | 0.7462226127178354 | 0.7838545525443678 | 0.7990305512051322 | 0.7462226127178354 | 0.7990305512051322 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 31.73964439190663 | 35.63526922057727 | 40.85559693399802 | 31.73964439190663 | 40.85559693399802 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | day-equal mean | 16.076800045737187 | 17.426370202682186 | 16.610742585328175 | 16.076800045737187 | 16.610742585328175 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 2439 | 2430 | 2442 | 2439 | 2442 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1248 | 1183 | 1524 | 1248 | 1524 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 1708 | 1644 | 1984 | 1708 | 1984 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 128 | 92 | 66 | 133 | 66 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (a) | count | 16 | 24 | 13 | 16 | 13 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 44.53403626189871 | 52.386540513926455 | 57.814117029792826 | 44.486408122801414 | 57.77221654349122 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | ratio of means | 0.7764800308485387 | 0.8186163327445659 | 0.8218163690160278 | 0.7756496031123675 | 0.8212207617961744 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 31.869339418308567 | 35.79465081812273 | 41.15323346001951 | 31.84340271973097 | 41.15328700966328 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | day-equal mean | 15.636560547944821 | 16.94308768149945 | 16.166654528148136 | 15.645846329149554 | 16.177868495270236 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 2454 | 2450 | 2453 | 2454 | 2453 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1399 | 1329 | 1666 | 1394 | 1663 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1859 | 1790 | 2126 | 1854 | 2123 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 66 | 42 | 20 | 71 | 22 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (b) | count | 1 | 4 | 2 | 1 | 2 |
| Hk-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 43.847095085985075 | 51.55463470500788 | 57.10969259706801 | 43.847095085985075 | 57.10969259706801 |
| Hk-bar / H-bar | Top-1 ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | ratio of means | 0.7645027624435883 | 0.8056165874702089 | 0.811803113443003 | 0.7645027624435883 | 0.811803113443003 |
| gain of the chosen action | prob-weighted ADE | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 31.400075095926503 | 35.37497061493803 | 40.49166985835071 | 31.400075095926503 | 40.49166985835071 |
| gain of the chosen action | minADE@6 | (ii) | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | day-equal mean | 15.984794842513997 | 17.32406775080296 | 16.58690887502138 | 15.984794842513997 | 16.58690887502138 |
| windows without abstention | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 2452 | 2450 | 2451 | 2452 | 2451 |
| constrained best = unconstrained best (reading A: among H_w > 0 windows) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1385 | 1325 | 1658 | 1385 | 1658 |
| constrained best = unconstrained best (reading B: all windows, both abstaining counts as same) | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 1845 | 1786 | 2118 | 1845 | 2118 |
| H_w > m but Hk_w <= m | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 79 | 49 | 30 | 79 | 32 |
| Hk_w = 0 while H_w > 0 | - |  | D_pw >= -eps_pw and D_min >= -eps_min; tolerance (c) | count | 3 | 4 | 4 | 3 | 4 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 57.35374316482015 | 63.99400844873285 | 70.34919138811323 | 57.35374316482015 | 70.34919138811323 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 25.391135570845304 | 26.938489255589296 | 39.68165096293843 | 25.391135570845304 | 39.68165096293843 |
| cross-check: best swap under Top-1 ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.98478771031947 | 11.535557476632759 | 11.2742142564303 | 10.98478771031947 | 11.2742142564303 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 45.097238101958126 | 50.05742402717696 | 55.60252362218263 | 45.097238101958126 | 55.60252362218263 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 45.14297299856205 | 49.75534369391765 | 54.029151373629986 | 45.14297299856205 | 54.029151373629986 |
| cross-check: best swap under prob-weighted ADE (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 10.019213231753232 | 11.499549902080876 | 10.30280138145304 | 10.019213231753232 | 10.30280138145304 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | Top-1 ADE | (ii) | all | day-equal mean | 9.077367386195032 | 14.867602181754956 | 15.30531395428388 | 9.077367386195032 | 15.30531395428388 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | prob-weighted ADE | (ii) | all | day-equal mean | 6.807659464748598 | 11.045483750000148 | 16.882099281516396 | 6.807659464748598 | 16.882099281516396 |
| cross-check: best swap under minADE@6 (CL155 analysis 4) | minADE@6 | (ii) | all | day-equal mean | 24.53865844746399 | 26.531948697536627 | 25.948609798255383 | 24.53865844746399 | 25.948609798255383 |

## 3. B6（照 CL178）

- `cl178_b6.py`（`ad152d17…`）原样部署到 `formal_s20261006/cl182/b6/`；输入 SHA 全部核对（种子 1 checkpoint `84e51bcd…`、账本 `7feb17bc…`、cache_v2、`provenance.jsonl` `06a8e24c…`、场景映射 `31a32838…`、城市表、`stat_inference.py`、评分函数、`bound_seed2.json` `f8ef0dcb…`）。参数同 CL178（`--batch-size 128`，`highest`，确定性，`CUBLAS_WORKSPACE_CONFIG=:4096:8`）。
- **preflight**（不读真值；与 §1 打分并行，ssh_log #205）：GPU0（两张卡都没有空卡；GPU0 空闲 19,116 MiB、他人进程 2 个，取空闲较多者），用时 0:16.3，rc 0；记录数 33,678 = ego 2,915 + 非 ego 30,763；前 20 个 ego 窗口 S0 输出与账本 S0 逐位相同 20/20。
- **run1、run2**：在描述量 `run_rc=0`、`window_quantities.csv` SHA 核对为 `a76776ad…` 之后才启动（ssh_log #233，06:01）。GPU0（空闲 19,186 MiB，他人进程 2 个：本账号 WOMD 训练 10,258 MiB、waynecheng191 约 2,674 MiB）。run1 06:01:09–06:09:29（8:20.3，内存峰值 4.77 GB），run2 06:09:29–06:18:20（8:51.4，4.78 GB），都 Exit 0；两次各读一次真值，分别记为访问记录第 23、24 条。
- **两次运行逐字节相同**：`records.csv` 都是 `efa91ff79b55c65fcd87823e732ced54d76197f69dfe0728c7be5ec558184af6`（5,197,613 B，留在 241），`SUMMARY.json` 都是 `f3bac5aecb6bb76cecedc7a50081a9f613f91048a6642a72a684fe49fd1341a1`（`cmp_rc=0`）。

**对账与核对**（`SUMMARY.json`，`ok true`）

| 核对 | 结果 |
|---|---|
| ego 逐窗 Top-1 ADE 与窗口表 `S0_top1` 最大差 | 0.0 mm（容差 0.01 mm，通过） |
| ego 逐窗 minADE@6 与窗口表 `S0_min` 最大差 | 0.0 mm（通过） |
| 记录数 33,678 = 2,915 + 30,763 | 是；`center_objects_type` 全为 1（VEHICLE） |
| 非 ego 记录 30 帧掩码不全有效 / 全无效 | 1,800 / 0 |
| 非 ego 记录在各 recording 的条数 | 最小 21，中位数 223.5，最大 429（146 条 recording） |
| `ego_generic_minus_primary_max_abs_mm` | Top-1 0.0194，minADE 0.0084 |

**结果**（定义同 CL178：ego 窗口 → recording → vehicle-day 日等权；非 ego 记录 → recording → vehicle-day）

| 量 | 种子 1 | 种子 2（CL178） | 种子 3（CL178） | 三种子算术平均 |
|---|---|---|---|---|
| ego Top-1 ADE | 314.548733 | 324.954816 | 316.063953 | 318.522501 |
| ego Top-1 ADE 名义带 | [287.078, 342.020] | [297.471, 352.438] | [290.511, 341.616] | — |
| ego minADE@6 | 123.622768 | 123.837064 | 125.000557 | 124.153463 |
| ego minADE@6 名义带 | [112.137, 135.108] | [111.957, 135.717] | [113.131, 136.870] | — |
| 非 ego Top-1 ADE | 600.647215 | 605.699497 | 594.880418 | 600.409043 |
| 非 ego minADE@6 | 243.600252 | 245.098898 | 245.503827 | 244.734326 |
| 差（非 ego − ego），Top-1 ADE | 286.098482 | 280.744681 | 278.816465 | 281.886543 |
| 差（非 ego − ego），minADE@6 | 119.977484 | 121.261835 | 120.503270 | 120.580863 |

- 名义带：98.75%，`stat_inference.py` `analyze_effect`，B = 1，城市分层；种子 1 两个带都可用，q 分别为 2.7037（Top-1）、2.6650（minADE@6）。非 ego 与差值只报点值（同 CL178）。
- 三种子平均的全精度值与来源 SHA 见 `results/report_parts/b6_three_seed.json`；种子 2、3 取 CL178 已交付的 `results/s2|s3/run1/SUMMARY.json`（`252a2c4c…`、`a6b1b532…`，与 `SHA256SUMS_CL178.txt` 一致）。
- 计数：ego 2,915 记录、146 recording、40 天；非 ego 30,763 记录、146 recording、40 天（与种子 2、3 相同）。

## 4. 并行与选卡

- §3 preflight（GPU0）与 §1 打分（CPU）并行；§3 run 在 `window_quantities.csv` SHA 核对之后才启动；§2 在 §1 打分之后，§2b 种子 1 运行在 §2 核对与描述量之后（`posthoc/run.sh` 内用 `stage.rc` 串接）。B6 两次运行是确定性核验，不算重跑。
- 所有 GPU 步骤运行时两张卡都各有 2 个他人进程、空闲约 19 GiB，满足"空闲 ≥ 8 GiB"；没有等待；没有终止或挤占任何训练；没有 OOM。

## 5. 约束遵守情况

- 没有做跨种子比较；种子 2、3 的输出只在派发 §5 列明的三种情况下读取：第 2b 节并列汇总（原样并列）、包装脚本回放测试（只比较字节）、第 3 节三种子平均（读 CL178 已交付的汇总）。
- 没有拟合或评估任何策略；没有连接策略流程代码；没有生成标签切片。没有读 confirmation 与 sealed。结果出来后没有改定义、没有重跑。
- 只用了 `scoring` 用途的解锁文件；每一次真值读取都单独记录（第 20–24 条），第 2b 节的查看记为第 25 条。
- 没有 kill / 修改任何进程，没有 sudo，没有删除文件，没有向已有终端发送输入；SSH 密钥 + `BatchMode=yes`。

## 6. 新写或改动的文件

- 没有改动任何已有工具或脚本（`cl131` 工具包、`cl152_desc.py`、`cl167_wrap.py`、`cl167_consistency.py`、`cl155_posthoc.py`、`cl158_posthoc2.py`、`cl169_*.py`、`cl178_b6.py` 都原样使用）。
- 新写：远程 shell 脚本 `s1_deploy_score.sh`、`s1_counts.sh`、`s1_fetch_scoring.sh`、`s2_desc.sh`、`s2_desc_fetch.sh`、`s2_posthoc.template.sh` / `s2_posthoc.sh`、`s3_b6_preflight.sh`、`s3_b6_runs.template.sh` / `s3_b6_runs.sh`、`s4_fetch_all.sh`（由 CL167 / CL169 / CL178 的脚本替换路径与种子 1 的 SHA 得到）；只读核对脚本 `cl182_store_check.py`（`8519627b…`）；报告辅助脚本 `make_tables_cl182.py`（只把交付的 CSV 排成表、并列三种子取值，不计算新量）。

## 7. 需要注意的事项

1. CL167 补充 01 的两项包装测试本次没有重跑（包装脚本未改，CL182 §1 未要求；CL221 §5 不做清单外的测试）。补充说明 7 第 4 项要求的 CL169 包装测试已做（见 2b.0）。
2. 第 2b 节种子 1 的表与三种子并列表由交付的 CSV 逐行排出（列为 CSV 原列），不是 CL169 报告那样逐张手工排版的表；数值与 CSV 相同。
3. 存储核对脚本 `cl182_store_check.py` 是为 CL182 §2 的"逐值相等、身份与顺序一致"新写的只读脚本（CL169 没有单独的核对脚本）。

## 8. SHA 清单

见 `SHA256SUMS_CL182.txt`。其中五个 241 条目（条目名为 241 绝对路径，SHA 在 241 上计算，ssh_log #243）：

| 241 路径 | SHA-256 |
|---|---|
| `/home/thsxw/cl131/formal_s20261006/cl182/scoring/out/actions.csv` | `016a2ac9f047c4ee7d262be0efc5e580a1966e190dd26b316568920e1cc5214a` |
| `/home/thsxw/cl131/formal_s20261006/cl182/scoring/out/windows.csv` | `e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a` |
| `/home/thsxw/cl131/formal_s20261006/cl182/desc/out/window_quantities.csv` | `a76776ad2f557dfaccde9a68a8ff69dc0cfe8858094b2f819e9a5018e462a29a` |
| `/home/thsxw/cl131/formal_s20261006/cl182/posthoc/store/store_s1.npz` | `f9cf770eb7ba3961451d2c1d8af36e1fc3658c103bf80d52a46c770af1b500de` |
| `/home/thsxw/cl131/formal_s20261006/cl182/b6/run1/records.csv` | `efa91ff79b55c65fcd87823e732ced54d76197f69dfe0728c7be5ec558184af6` |
