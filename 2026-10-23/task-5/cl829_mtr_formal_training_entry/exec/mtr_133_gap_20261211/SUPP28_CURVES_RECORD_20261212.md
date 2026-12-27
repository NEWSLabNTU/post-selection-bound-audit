# CL1017-28 回报：三条大振幅曲线已在 133、139 布防，接在 08 的 0.1 m 噪声之后；有两件事请科研（7）裁定

Tier 1 - 若写错，曲线会按错的幅度、次序或位移算法跑；恢复途径：噪声段可补，不读标签，主线账本没有碰 [N01]。
Action: none

写于 2026-12-12 16:02，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（7）。对应补充 CL1017-28 [C01]。139 的时钟比本机慢约 3.5 分钟，服务器时刻都是该机时钟。

## 1 先要裁定的两件事

1. **0.1 m 噪声的位移算法和登记条文不一致。**
   - 登记补充 01 第 3 条写：位移用 float64 加到坐标上，最后只舍入一次，不先把位移舍入到 float32 [C02]。补充说明 04 把这份补充一并继承下来 [C03]。
   - 12-09 的噪声入口先把位移转成 float32 再相加 [C04]。07 已算完的 0.1 m 噪声用的是它，06、08 排好的 0.1 m 噪声也会用它 [C05][C06]。
   - 差别很小：在 32 个窗口上实测（N1b，每窗前 128 次以内），0.1 m 时有 0.660% 的坐标值不同，最大差 3.81e-06 m [C07]。零幅核对查不出这一点，因为零幅时两种算法结果相同 [N01]。
   - 但是读真值之前的核对 T 要求逐位相同 [C08]，照现在的 0.1 m 数据过不了 [N01]。
   - **建议：** 06、08 的 0.1 m 在起跑前换成登记算法，07 的 0.1 m 用登记算法补算一遍，每台约 2.6 小时 [C09][C10]。另一条路是写一份更正，承认现有算法 [N01]。
   - **最晚时间：** 139 或 133 的 08 证书段一结束，06 的 0.1 m 就会自动起跑。按 16:00 的速度外推，约 12-13 06:00 [C44]；按较慢的速度，约 10:40 [C44]。没有裁定之前，我不动现有队列；到时它会照现有算法起跑，损失是可以重算的 0.1 m 段 [N01]。
2. **133 的硬盘放不下全部曲线。** 详见第 5 节。外推大约只放得下 36 段里的前 11 段，也就是 07 的曲线基本跑完 [C45]。到那时空间门槛会让 133 停下来每小时再看一次，不会写满硬盘 [C29]。
   - **建议：** 请负责人写明主机和路径，批准删除 133 上已经在 NAS 核对一致的噪声副本。第一批是 `/var/tmp/thsxw_mtr_womd07_133_20261211/noise` 下的四段 0.1 m 噪声，合 67.6 GB [C47]；四段都有 NAS 核对回执 [C48]。只删这一批不够，后面 06、08 的 0.1 m 和 07 的曲线转进 NAS 后也要同样批准。
   - **不删的办法：** 把 06、08 在 133 上的曲线段改由 139 跑。139 的数据盘放得下 [C49]，代价是 139 多跑约 10 小时，133 在 07 的曲线之后空出来 [N01]。
   - **最晚时间：** 约 12-13 下午到晚上，133 就会停在空间门槛前 [N01]。

## 2 登记核对

| 项 | 条文 | 现有入口 |
|---|---|---|
| 幅度 | N1、N1b 为 0.1、0.3、1.0、3.0 m [C11] | 相同 [C12] |
| 随机编号 | 种子词 20261117、实验号、幅度序号、窗口序号 [C13]；幅度序号从 0 起，所以三条曲线是 1、2、3 [C14] | 相同 [C15] |
| 窗口序号 | 5858 个窗口按标识的字节序排，从 0 起 [C16] | 两台的输入清单里 5858 个全部相同 [C17][C18] |
| 读法 | 更大幅度只作曲线展示 [C19]，没有论文句门槛 [C20] | 不涉及 |

- 附录 W 照此继承第 9、10 项，MTR 每个对象位置取 31 个 [C21]。
- N2 的登记幅度只有 0.01 和 0.1 m [C22]，所以曲线只有 N1、N1b，没有 N2。
- **顺带发现一个缺口：** N2 的 0.01 m 是登记的，而且是重测读法的前提：三颗都要 R(0.01) 不小于 R(0.1) [C23]。裁定记录 CL1018 也写明全部幅度照做 [C43]。现有的 0.1 m 程序不算它 [C24]，补充 28 也没有提到。按行数外推，每颗每台约 0.9 小时 [C25][C26]。要不要排、排在哪里，请一并定；我没有自己加 [N01]。

## 3 排上的顺序

两台相同，都在等待中 [C27][C28]：

1. 等 0.1 m 噪声队列写出"两颗都完成" [C29]。139 还要等 08 证书读回通过，保证主线优先。
2. 种子先 07，再 06，再 08。
3. 每颗先做零幅 32 窗核对，和该种子的正式账本逐位比。全部相同才起段；有不同就停下报告。
4. 每颗依次算 0.3、1.0、3.0 m，每条曲线按 0.1 m 的段计划和领段表跑四段：139 算第 0–2999 窗，从靠前的段开始；133 算第 3000–5857 窗，从靠后的段开始 [C30][C31]。
5. 每段算完先核对，再进 NAS。139 的段由 133 来拉 [C32]。

133 上 DenseTNT 的账本优先：看到它的进程就不起新段，等它结束再接着跑 [C29]。在包目录放一个 `HOLD_CURVES` 文件，队列就会暂停 [C29]。

## 4 预检和演练

曲线程序照登记算法写 [C33]，没有改动 0.1 m 的程序和队列。两台都在 CPU 上跑过，全部通过：

- **预检：** 三颗种子的模型、检查点和输入摘要都对；取 32 个窗口、三个幅度，N1 的全部抽取和 N1b 每窗前 62 次，送进模型的输入与照条文另算的逐位相同 [C34][C35]。
- **幅度读错时拒绝：** 表里写 0.5 m、写成别的序号的幅度、写 0.1 m、表的摘要不对，四种都被拒绝，没有留下段目录 [C36][C37]。程序启动后幅度被改大 0.1%，或用了别的幅度的角度，也在送进模型之前被拒绝 [C38][C39]。
- **队列演练：** 8 个情形全过，包括等主线、零幅不同就停、幅度被拒就停、空间不足时等待 [C40][C41]。拉取演练在 133 上通过 [C42]。
- 真实 GPU 上还没跑过曲线 [N01]。

## 5 每段预计时长和空间

下面是**外推**，不是实测：取 07 的 0.1 m 各段实测时间，按 N1 和 N1b 占的行数折算 [C25][C26]。

| 卡 | 次序 | 窗口 | 每条曲线这一段的预计时长 | 约占空间 |
|---|---|---|---|---|
| 139 | 1 | 0–749 | 36 分钟 [C50] | 13.5 GB |
| 139 | 2 | 750–1499 | 26 分钟 [C51] | 12.5 GB |
| 139 | 3 | 1500–2249 | 21 分钟 [C52] | 12.5 GB |
| 139 | 4 | 2250–2999 | 20 分钟 [C53] | 11.9 GB |
| 133 | 1 | 5250–5857 | 26 分钟 [C54] | 9.6 GB |
| 133 | 2 | 4500–5249 | 31 分钟 [C55] | 11.3 GB |
| 133 | 3 | 3750–4499 | 22 分钟 [C56] | 11.2 GB |
| 133 | 4 | 3000–3749 | 21 分钟 [C57] | 12.2 GB |

三个幅度、三颗种子的行数相同，所以同一张表用 9 次：

- **139：** 一条曲线约 1.73 小时，一颗约 5.2 小时，三颗约 15.6 小时、454 GB [C58]。
- **133：** 一条曲线约 1.67 小时，一颗约 5.0 小时，三颗约 15.0 小时、398 GB [C59]。
- 07 各段的速度不一，最慢的约为最快的六成，原因没有查 [C46]。如果都按最快的速度跑，一条曲线约为 139 上 1.42 小时、133 上 1.25 小时 [C58][C59]。
- **大致时刻：** 08 证书约 12-13 06:00–10:40 算完 [C44]。接着两颗 0.1 m 噪声每台约 5.2 小时，曲线约 12-13 11:00–16:00 开始 [N01]。139 约 12-14 03:00–08:00 跑完；133 要看第 1 节第 2 件事怎么定 [N01]。

**133 的空间账：** 16:00 剩 318.0 GB；扣掉 08 证书 B 段还要写的约 23.0 GB、06 和 08 的 0.1 m 噪声 135.1 GB、给 DenseTNT 08 留的 29.0 GB，剩约 130.8 GB。三颗曲线共要 398.2 GB，缺约 267.4 GB [C45]。如果第 1 节第 1 件事选择补算 07 的 0.1 m，133 还要再多约 67.6 GB [C59]。

**139 的空间：** 曲线放在数据盘 `/mnt/wd`，16:00 剩 2422 GB [C49]，够用。

## 6 没有做的事

- 没有读标签，没有打分，没有删除服务器上的文件，也没有向任何进程发信号 [N01]。
- 补充 28 之外的两个小文件 `fix.awk`、`t07.tmp` 已挪回本会话目录，摘要不变 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_28_MTR_WOMD_CURVES_ARMED.md | b6076283ced91bbf9a3427d33ea6f231cd55021a616bb275ea6346da0e643427
C02 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "不先把位移舍入到 float32"
C03 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 207 | contains "及其补充说明 01（`ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`）"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | 315 | contains "return np.stack([amp * np.cos(theta), amp * np.sin(theta)], axis=-1).astype(np.float32)"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_s07_133.py | 106 | contains "out, side = b.noise_try_window(adapter, kind, meta, arrays, N1_AMP_IDX, budget, rec)"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\noise_s06_s08\noise_s06.py | 106 | contains "out, side = b.noise_try_window(adapter, kind, meta, arrays, N1_AMP_IDX, budget, rec)"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_44_arith.txt | 15 | contains "ARITH n1b amp 0.1 values 2742524 differ 18100 percent 0.660 max_abs_m 3.81e-06"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 16 | contains "等于按第 3 项的算术独立算出的值，逐位相同"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 5 | contains "0.1 m per seed 2.64 h"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 10 | contains "0.1 m per seed 2.55 h"
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "δ ∈ {0.1, 0.3, 1.0, 3.0} m"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | 69 | contains "N1_AMPLITUDES = (0.1, 0.3, 1.0, 3.0)"
C13 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "Generator(PCG64(SeedSequence([20261117, 实验号, 幅度序号, 窗口序号])))"
C14 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "幅度序号按本登记列出的顺序从 0 编号"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | 319 | contains "np.random.SeedSequence([NOISE_SEED, NOISE_EXP[kind], amp_idx, window_idx])"
C16 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_45_folders.txt | 147 | contains "WINDOW_INDEX window_id windows 5858 distinct 5858 index equals byte-order rank 5858"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_45_folders.txt | 94 | contains "WINDOW_INDEX window_id windows 5858 distinct 5858 index equals byte-order rank 5858"
C19 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C20 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "更大幅度的曲线及候选数对齐版（第 4 条）均无论文句门槛"
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 283 | contains "Substitute 31L and √31, N1b U32 prefix 992"
C22 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | contains "ε ∈ {0.01, 0.1} m"
C23 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 246 | contains "each of the three R(0.01) points at least R(0.1)"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\noise_s06_s08\noise_s06.py | 29 | contains "N1_AMP_IDX, N2_AMP_IDX = 0, 1"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_PROJECTION_01.txt | 5 | contains "N2 0.01 m per seed h 0.91"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_PROJECTION_01.txt | 10 | contains "N2 0.01 m per seed h 0.88"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_48_curves_start.txt | 2 | contains "2026-12-12T15:56:44+08:00 CQ_START host 139"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_48_curves_start.txt | 2 | contains "2026-12-12T16:00:31+08:00 CQ_START host 133"
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\curve_queue_r1.sh | 7a25e416ed6cbc451e4d9698daa96551c83149505e1ec82f43d88088ec88c503
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\ALLOT_139_r1.txt | 46397a7679137342fe46da6cbf0da41cc2f2cd4981270c896452e5a5eb8a9318
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\ALLOT_133_r1.txt | 7aafac940861e44504f7c526ab8b3115930b7018ffff4063d961ee1af8a3fe8f
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_48_curves_start.txt | 4 | contains "2026-12-12T16:00:31+08:00 PC_START"
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
C34 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_47_curves_checks.txt | regex ^PFC_ALL_PASS 0[678]$ | exactly 3
C35 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_47_curves_checks.txt | regex ^PFC_ALL_PASS 0[678]$ | exactly 3
C36 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_47_curves_checks.txt | regex ^DRIVER_REHEARSAL_ALL_PASS 0[678]$ | exactly 3
C37 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_47_curves_checks.txt | regex ^DRIVER_REHEARSAL_ALL_PASS 0[678]$ | exactly 3
C38 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_47_curves_checks.txt | regex ^PFC PASS 4_a\S+ refused:  | exactly 9
C39 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_47_curves_checks.txt | regex ^PFC PASS 4_a\S+ refused:  | exactly 9
C40 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_47_curves_checks.txt | regex ^KCASE K[1-8] PASS  | exactly 8
C41 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_47_curves_checks.txt | regex ^KCASE K[1-8] PASS  | exactly 8
C42 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_47_curves_checks.txt | 123 | contains "PULL_REHEARSAL_ALL_PASS"
C43 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 39 | contains "补充说明 04 第 9–10 项及其全部幅度仍然照做"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT08_RATES_01.txt | 1 | contains "13.9 h at these rates, 18.6 h at 28.78 + 14.56"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 11 | contains "130.8 GB for curves; needed 398.2 GB; short 267.4 GB; segments that fit about 11 of 36"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_26_idle_stdout.txt | 47 | contains ""rows_per_s": 380.67368851992927"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 10 | contains "0.1 m per seed 2.55 h 67.6 GB"
C48 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_48_curves_start.txt | regex ^SEG07 seg_\d+_\d+ \d+ nas \{"segment":  | exactly 4
C49 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_48_curves_start.txt | 14 | contains "2422039805952 /mnt/wd"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 1 | contains "TABLE 139 order 1 windows 0-749 minutes 36"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 2 | contains "TABLE 139 order 2 windows 750-1499 minutes 26"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 3 | contains "TABLE 139 order 3 windows 1500-2249 minutes 21"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 4 | contains "TABLE 139 order 4 windows 2250-2999 minutes 20"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 6 | contains "TABLE 133 order 1 windows 5250-5857 minutes 26"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 7 | contains "TABLE 133 order 2 windows 4500-5249 minutes 31"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 8 | contains "TABLE 133 order 3 windows 3750-4499 minutes 22"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 9 | contains "TABLE 133 order 4 windows 3000-3749 minutes 21"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 5 | contains "TOTAL 139 one curve 1.73 h"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 10 | contains "TOTAL 133 one curve 1.67 h"
N01 | nocode | 执行方对风险、恢复途径、时刻与取舍的判断；没有做的事的说明
```
