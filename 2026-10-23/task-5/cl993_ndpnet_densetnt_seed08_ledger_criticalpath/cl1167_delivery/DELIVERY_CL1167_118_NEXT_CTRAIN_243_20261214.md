# 交付 CL1167：118 再下一项的起跑包（等你按摘要批准）；C-train 起跑后自己停了，已修好；243 已起跑

Tier 1 - 若写错，118 会按错的条件起一项候选作业，最多白跑约 21 卡时；恢复：新目录、零幅度、不读标签，错了重跑即可。

Action: read-only

时间：2026-12-14 12:07。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 批准 CL1167 [C01]；派发 CL1081 [C02]；118、243 的运行记录；登记条文 [C03][C04][C05]。

## 1. 结论

- **正幅噪声账本在 118 上的闸没过。** 差闸 R、闸 V 两道，还差你的放行；换读数基准要负责人签。逐条在第 2 节。
- **所以 118 的再下一项给无标签的替代项：DenseTNT 主账本在 118 上整套重写，三颗，零幅度，候选件。** 每卡两个进程，约 10.4 小时 [C20]。起跑包在第 3 节，**请按摘要批准**。118 的盘现在够两颗，第三颗要看别人腾不腾 [C23]。
- **C-train 全量 11:14:03 起跑，11:14:23 自己停了，没有做任何前向** [C30][C31]。原因是我的数据核对写错了，把对的数据当成错的。已修好，100 片在 118 的处理器上全部走通 [C33]。续跑脚本备好了，见第 4 节；写这份时还没有续跑，两张卡空着 [C36]。
- **243 的 NDPNet 重复前向已起跑**，开头检查过了，没有碰目录外的文件 [C40][C41]。**07 的正式账本不在你放行的两个目录里**，要你给路径，见第 5 节。

## 2. 正幅噪声账本还差哪道闸

| 闸或前提 | 现状 | 过了没有 | 出处 |
|---|---|---|---|
| 主账本先产完 | 08 于 12-13 11:54:23 正常结束 | 过 | [C10] |
| 位移、动作表、随机流等几项检查（P、T、U、K、D） | 入口 r4 只在本机替身上过；118 的真场景上没对 r4 跑 | **没跑** | [C11] |
| 闸 R：零幅 N1 对正式账本，6 个模态前 30 帧最大差不超过 1e-3 m | 118 对 133：06、07、08 各有 3、7、13 个窗超差，最大 5.48、3.92、7.23 m；首选没有变 | **不过** | [C04][C12][C13][C14] |
| 闸 V：零幅 N2 对正式账本逐位一致 | 118 的原生行对 133 一行也不逐位相同，三颗都是 | **不过** | [C15] |
| 读数基准 | N1 的收益减的是正式账本的原生输出；CL1081 写明不换成 118 自己的 | 不换就过不了上面两道 | [C03][C02] |
| 放行 | CL1081：118 上正幅先不放行，等量完再定。测量 12-13 已交，我没收到后续放行 | **没有** | [C02][C16][N01] |

**要负责人签的是一句话**：118 上产出的正幅 N1、N1b、N2，闸和收益都对 118 自己的主账本，而不是 133 的。这改了登记的基准，我不替他定。

我的建议：先不请签。替代项跑完会给出三颗全部动作的 118 对 133 差，带着这张表再定，比现在只有 95 个窗的读数稳 [C17][N02]。

## 3. 替代项：DenseTNT 主账本在 118 上整套重写

**跑什么。** 入口 r4 的零幅主臂，S0、D、R、O 四种动作，每颗 3,299,254 次前向 [C21]。不动坐标，不读标签。

**有什么用。**
- 负责人若签换基准：118 自己的账本已经在盘上，闸 R 用已有的零幅 N1 当场能判；闸 V 还要补一臂零幅 N2。
- 负责人若不签：它给出两台机器在全部动作上的差。现在替换动作只量过 95 个窗，其中 67 行超过 1e-3 m [C17]。
- 没过关之前它只是候选件，不替换 133 的正式账本，也不进读取线 [N02]。

**什么时候起。** 在 118 的 tmux 里等，不靠电脑。每张卡各等 C-train 的结束行：日志里最后一次续跑之后出现这张卡的 `LANE_END`，并且卡上没有别人的进程，才起。第一次起跑留下的结束行不算 [C22]。
- 你写的是“C-train 的结束行出现之后”。我按卡分开等，没有等全部结束，因为 GPU0 的那条线会比 GPU1 早完约 40 分钟 [C25][N02]。若你要等全部结束，说一声，我出新版。
- C-train 没有续跑，它就一直等，到 12-15 12:00 自己结束 [N01]。

**要占多少。**

| 项 | 读数 | 出处 |
|---|---|---|
| 速度 | 每卡两个进程合计每秒 132.5 次前向（12-14 实测） | [C20] |
| 用时 | 每颗约 3.5 小时，三颗约 10.4 小时；一片约 69 分钟 | [C20] |
| 盘，要写 | 每颗约 10.9 到 11.6 GB，三颗最多约 34.8 GB | [C23] |
| 盘，现有 | `/` 可用 55.5 GB；11:29 还是 79.2 GB，22 分钟里少了 23.7 GB | [C23] |
| 盘，底线 | 每片开始前 `/` 可用要有 30 GB；不够就原地等，每分钟再看，最多等 12 小时 | [C22] |

盘是 118 上别的用户在用，不是我写的 [N01]。30 GB 这条线是这样来的：见过的 23.7 GB 涨落，加上正在写的四片 3.9 GB，往上取整 [C23]。照现在的读数，线以上还有 25.5 GB，够 06、07 两颗；08 要等空间回来。

要是你想让三颗一定放得下，有一个办法：118 上零幅 N1 的 36 片占 29.75 GB，每一行都与 118 的 S0 逐位相同 [C12][C13][C14][C18]，先搬到 NAS、核过摘要再删本地。删要负责人写明主机和路径的原话，我没有动。

**让卡。** 放一个 YIELD 文件，跑着的片做完就停，最多等约 69 分钟 [C20]。C-train 若中途要重跑，要先这样让出来。

**核对。** 每片写完先核对再算数：动作键、身份、数值、每窗 S0 与 118 已收下的 S0 逐位相同。没过就停，不重跑那一片；程序自己出错的一片重跑一次 [C24][C37]。

**测过什么。**

| 测了什么 | 结果 | 出处 |
|---|---|---|
| **整套挂起脚本在 118 上演练**：只改目录和会话名，处理器上跑，C-train 的日志用真的 | 41 个摘要都对；真权重两窗 139 行写出并核对；两张卡都在等；放 YIELD 后正常退出 | [C19] |
| 作业的起跑、等待、让卡、续跑、盘不够，电脑替身 | 31 种情形都过 | [C22] |
| 核对程序读 118 的真行：CL1147 B 的 95 个窗、58,756 行（NDPNet，同一个入口写的） | 键、身份、数值都对 | [C26] |
| 同一程序给错的名单、种子、模型、S0 文件 | 四种都拒绝 | [C27] |
| S0 全部相同时 / 改一个比特时 | 通过 / 拒绝 | [C28] |
| 合计程序，用真窗表造的 36 片 | 好的通过，五种坏的都拒绝 | [C29] |

**没测到的。** 这个包还没有上过卡。作业轮到卡时每卡先跑两窗，S0 与已收下的逐位相同才开全量 [N01]。同卡两个进程的速度是 12-14 量的，那次跑的是零幅 N1，不是主臂 [C20]。

### 请批准

| 文件 | SHA-256 |
|---|---|
| 挂起脚本 `dense_main118\scripts\arm118_main_03.sh`（程序全在里面） | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42 [C50] |
| 作业 `dense_main118\code\main_job.sh` | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a [C51] |
| 核对 `dense_main118\code\check_main.py` | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463 [C52] |
| 合计 `dense_main118\code\total_main.py` | 7071f76db1777f794ce3dd417b5f9c7407015d347f6da9fd937a7fe75973269a [C53] |
| 入口 r4 `cl1147_118_abd\code\n0_ledger_r4.py`（没有改） | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461 [C54] |
| 停后再起 `again118_main_03.sh`、让卡 `yield118_main_03.sh`、看进度 `progress118_main_03.sh` | [C55][C56][C57] |
| 验收计划、运行前记下的全部摘要 | [C58][C59] |

也请一并写进访问块：写 118 `/home/thsxw/dense_main118_20261214`（新目录）；读 118 `/home/thsxw/dense_n1zero118_20261213`、`/home/thsxw/dense_s0pre118_20261213`。

## 4. C-train：为什么停，改了什么

**经过。** 你批的脚本 11:14:03 起跑。公共数组那一步在第 9 片（training-00008）上报核对不过，按设计停下，什么都没写 [C30][C31]。

**原因。** 那一步拿原始状态和 DenseTNT 的包逐位对。我的核对有三处想错了，数据是对的：
1. 我把“尺寸大于 0”当成“这一帧有效”。原始数据里有些无效帧也带尺寸，100 片里有 396 个对象 [C33]。
2. 有一个对象的原始长度是负数。仓库里存的是绝对值，包里留着负号 [C33][C34]。
3. 我把两边未来点的差固定限在 2 mm。离原点几十到两百公里的地方，float32 的间隔就有 4 到 16 mm，有 133 条记录的限要放到 2 mm 以上，最大 8.07 mm [C33][C35]。

**改法。** 有效与否和尺寸的正负从包里读，再要求它和仓库的有效掩码逐帧相符；距离限按坐标处的 float32 间隔算。**只改了核对，产品怎么算没有动。** 每一处都先把不符的记录打出来看过再改。

**验证。** 在 118 的处理器上把 100 片、36,854 条记录全走一遍，全过；改一个比特、丢一帧、晚一帧、两轴对调等情形都拒绝 [C32][C33]。
- 留下一处：有 10 条记录，某一帧无效只有包能看出来，没有第二个来源可对 [C33]。

**教训。** 请你批准之前，我只用一片的 66 条试过；100 片在处理器上走一遍只要 35 秒 [C33]，本该先做。第 3 节的包也照这条补了真行的核对。

**续跑用的文件。** 等待程序和作业脚本还是你批过的字节；换了两个 Python 文件，另写了续跑脚本：

| 文件 | SHA-256 |
|---|---|
| 续跑脚本 `cl1148_ctrain\scripts\arm118_full_03.sh` | c6336a8fefc13579d6a8e6b4a9454f4f511f93767012c011c0e224e8dfc98f3b [C60] |
| `cl1148_ctrain\code_06\dense_input.py` | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11 [C61] |
| `cl1148_ctrain\code_06\ego_arrays.py` | dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a [C62] |

你在 CL1167 里写了工程问题自己修了接着做、逐次列出，所以我按工程问题处理。续跑脚本把第一次留下的文件改名收进 `first_start_0`，不删东西 [N01]。卡上核对若不过，我停下报你。

## 5. 243：NDPNet 重复前向

- **用的是 A 的同一套程序。** 入口、比对、核对程序与 118 同字节；243 上的 56 个来源文件逐个对过，都相同 [C42]。改的是路径、卡号，以及三处跟着主机变的：
  - 你说别人的进程不挡，所以“卡上有别人就等”换成“空闲显存不足 8,000 MiB 就等” [N01]；
  - 磁盘停线改看 `/mnt/disk1`，100 GB [N01]；
  - 新加一个程序，比 243 正式原生行，电脑上四种情形都按要求 [C43]。
- 验收计划和全部摘要在起跑前记下 [C63][C64]。
- **06、07 的权重**从 118 经电脑传到 243，摘要都对 [C44]；08 用 243 上已有的。
- **进度。** 开头两窗检查：读写都没有出目录；零幅 N2 没有一行逐位相同，有 2 行超过 1e-5 m，没有超过 1e-3 m 的 [C41]。11:42:07 第一遍做到 1,707 窗 [C45]。243 的卡上别人占着约 10 GB [C40]。照开头这一段的速度，一遍约 35 到 38 分钟，六遍估计 15:00 到 15:25 完 [C46][N02]。
- **08 正式账本**的退出码和回执我自己核过：退出 0，3,299,254 行，读回核对全过 [C47]。
- **差一个路径：07 的正式原生行。** 你放行的两个目录里只有 06 和 08 的正式账本 [C48]。07 的两遍照跑；和正式行比这一格，要你给路径。

## 6. 说明

- 为定第 3 节的包，我在 118 上读了自己以前的三个目录，不在 CL1167 的访问块里：`dense_n1zero118_20261213`（清单；演练时读了入口、来源和分片名单）、`dense_s0pre118_20261213`（清单；演练时由程序读了两窗的 S0 行）、`dense_x118_20261211/run`（元数据）。都是只读 [C49][C19]。
- 演练的产物在 118 `/home/thsxw/cl1148_ctrain/tmp_diag` 下，不到 2 MB，留着 [N01]。
- 服务器上没有删任何文件，没有动别人的进程。表里的值我没有看 [N01]。
- 第 3 节的包在交出前自己改过两次：结束标记改了名字；盘不够从“停”改成“等”。替身测试前几轮有三项不过，都先看了不符再改：一项是我测试文件夹的名字撞了匹配式，一项是结束标记在电脑上与文件夹同名，一项是测试等早了。最后一轮整套重跑，全过 [C22]。
- 本件第一次过门被拒：C24 的匹配式末尾是空格，门会去掉它，于是匹配到全部 31 行而不是 2 行。我把它拆成 C24、C37 两条，各写明一种情形；正文的事实没有改，被拒的回执留着 [N01]。

```access
READ   | pc  | T5\cl1167_approval_118_ctrain_full_waiter_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
```

```claims
C01 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C02 | line | T5\cl1081_dense_n1_baseline_reading_and_host_measure\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 27 | contains "118 上正幅 N1、N1b 的正式产出现在不放行。判据不改，也不把基准换成 118 自己的零幅臂"
C03 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "S0 取该种子正式账本里的原生输出"
C04 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 102 | contains "Noise production follows main-ledger production"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | 13 | contains "08 主账本在 133 上于 2026-12-13T11:54:23 正常结束，退出码 0"
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_ENTRY_R4_20261213.md | 94132bf0a9adf3bd315e2f825fd15f5ee9cf7cf5d86aa5b2d0bdeb29cde414a7
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261006 .* rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 3348 failing_windows 3 top_differs 0 max_m 5\.4738 | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261007 .* rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 8742 failing_windows 7 top_differs 0 max_m 3\.9133 | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261008 .* rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 12958 failing_windows 13 top_differs 0 max_m 7\.2251 | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 2026100[678] .*windows.: 5858, .bitwise_equal.: 0, | exactly 3
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md | 8e2da3fea27e833c4eaa47dffb4489bf39ea218d09dcc68ff4df00f4169258ce
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | regex ^KIND R rows 53723 over_1e-3_m 67 top_flips 0 | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^RECEIPTS .* 36 of 36; bytes in all 29752688640$ | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_rehearse_end_02 | regex ^2026-12-14T11:53:07\+08:00 JOB_END lanes rc 9 9 shards done 0 of 36 total rc=not_run | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | regex ^MAIN forwards_per_seed 3299254 three 9897762 per_s_per_card 132\.47 hours_per_seed_two_cards 3\.46 hours_three 10\.38 minutes_per_shard 69$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_total_main_01.txt | regex ^PASS good exit 0 \[\] .*'rows': 3299254. fails as required *$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_main_job_05.txt | regex ^RESULT PASS cases failed 0$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | regex ^DISK .* GB_per_seed 10\.92 to 11\.57 GB_three_high 34\.72 free_1129_GB 79\.18 free_1151_GB 55\.53 swing_GB 23\.66 four_shards_GB 3\.86 above_line_30_GB 25\.53 seeds_that_fit 2\.21$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_main_job_05.txt | regex ^PASS 21_one_failure_is_tried_again | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_main_job_05.txt | regex ^PASS 23_a_failed_check_is_not_tried_again | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^CTRAIN_NDPNET estimate minutes 67 | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | regex ^WALK runs 5 windows 95 rows 58756 keys values identity good$ | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_checker_walk_01 | regex ^CASE \w+ exit 2 CHECK_MAIN | exactly 4
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_checker_walk_02 | regex ^CASE (?:same exit 0)?(?:bit exit 3)? CHECK_MAIN | exactly 2
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\outputs\test_total_main_01.txt | regex ^PASS \w+ exit [02] | exactly 6
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_full_read_01 | regex ^2026-12-14T11:14:15\+08:00 STEP_EXIT common 8 STOP 8 training-00008: checks failed, nothing written$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_full_read_01 | regex ^2026-12-14T11:14:23\+08:00 ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run; | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_dry_02 | regex ^CASE \w+ PASS | exactly 15
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | regex ^DRY roots 100 records 36854 selected 36854 .* actors_invalid_with_size 396 actors_negative_size 1 .* records_only_the_pack_shows_it 10 records_limit_over_2mm 133 seconds_118 35 largest_limit_um 8067$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_04 | regex ^  actor 19 frame 12 col 22 pack -0\.6470980644226074 store 0\.6470980644226074$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_03 | regex ^FUTURE training-00(?:885)?(?:348)?(?:351)? largest difference .* spacing of float32 there \[ | exactly 3
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_rehearse_end_02 | regex ^[01], \d\d MiB, 0 %$ | exactly 2
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7704_10.4.42.243\stdout.txt | regex ^2026-12-14T11:28:46\+08:00 RUN_START a_smoke_112846 free card MiB 21878 .* apps \[2597948, 10198 MiB;\]$ | exactly 1
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7721_10.4.42.243\stdout.txt | regex writes_outside.: \[\], .reads_outside.: \[\]\}$ | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7704_10.4.42.243\stdout.txt | regex ^SOURCES files 56 different or missing 0 | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\test_compare_formal_02.txt | regex ^PASS \w+ exit [02] | exactly 4
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\records\relay_weights_01.txt | regex RELAY_DONE 4 files$ | exactly 1
C45 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7726_10.4.42.243\stdout.txt | regex ^a_20261006_p1_t1 1707$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_delivery\NUMBERS_01.txt | regex ^PASS243 windows 1333 at 11:39:53 and 1707 at 11:42:07 minutes_per_pass 35 to 38 six_passes_end_PC_time 15:04 to 15:22$ | exactly 1
C47 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7668_10.4.42.243\stdout.txt | regex ^NDP08_FORMAL_READBACK_COMPLETE$ | exactly 1
C48 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7668_10.4.42.243\stdout.txt | regex ^drwx.* ledger_ndpnet_2026100\d$ | exactly 2
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1167_probe_main_01 | 34b1b52e7e4083f5d3412f0e5523fa815c7ca51b36587118c4df2966be57cea0
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\total_main.py | 7071f76db1777f794ce3dd417b5f9c7407015d347f6da9fd937a7fe75973269a
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\again118_main_03.sh | 4fd177d3a2c1826776449d05ead646a663526cce2563fb8a8692763470e4d53a
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\yield118_main_03.sh | 2899030850c19d9bdf9fd6d529b03444ad6ad292a27217320dd218107fb0c6fe
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\progress118_main_03.sh | 139aec6ec8d58f6269f6ee269ecda10b095d88ea39d0766ed893a4937c5ebd9f
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\ACCEPTANCE_PLAN_CL1167_MAIN118.md | ba9d40feb3c65535166b9369a67dd912bd7235afae7f71906e91f15e6b935d61
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\PLAN_DIGESTS_03.txt | aefd5c9477e18aad21dd3a984896b43353dee0aed15ce1d39024c107d604ec70
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_03.sh | c6336a8fefc13579d6a8e6b4a9454f4f511f93767012c011c0e224e8dfc98f3b
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\ego_arrays.py | dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\ACCEPTANCE_PLAN_CL1167_243.md | a0925b58a0ceda1bbf5b5bfe8b4308ac84fff477e29e726eb4b3896722ab2836
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\PLAN_DIGESTS_CL1167_243_01.txt | 6c44f6edea201ea52c810239ba31355ac12e29c0760965d6c7e89c1a3b7a12f3
N01 | nocode | 本会话这次的动作、设定和状态；如实列出
N02 | nocode | 由上面几行实测推出的判断、建议和估计
```

