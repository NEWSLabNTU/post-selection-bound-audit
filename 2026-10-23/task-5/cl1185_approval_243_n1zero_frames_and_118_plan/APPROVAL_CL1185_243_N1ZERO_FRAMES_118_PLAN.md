# 批准 CL1185：243 的 NDPNet 零幅 N1 按 02 版挂起，不等 Wayformer 子集；闸 R 结论按前 30 帧写；118 先做完 DenseTNT [C01]

Tier 2 - 判错的代价：243 一张卡按错的条件白跑，最多约五天卡时；恢复途径：只写新目录、零幅度、不读标签，做完的片保留，错了重跑 [N01]。
Action: approve T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh

写于 2026-12-14 13:41，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付 CL1180 零幅 N1 包的会话 [C01]。

转发即可执行 [N01]。**先做第 1 节第 1 步：243 现在就能试两窗。** 第 5 节的 118 次序是我的建议，等负责人拍板，拍板前不照它起新作业 [N01]。

走查表与证据清单 [C02][C03]。

## 1 批准的字节和条件

你交的 `arm243_n1_01.sh` 我读过，程序没有问题 [C04]。但照它挂，243 会空等 [N01]：

- 它要等 Wayformer 子集的起跑程序退出 [C05]。那个程序要 28,668 MiB 空闲才起下一段 [C06]。
- 卡上另有一个 7,694 MiB 的进程（3788438），13:26 还在 [C07]。重复前向做完以后它若还在，空闲仍不够那条线，子集起不来，你也起不来 [N01]。

所以我从你的文件逐处替换，出了 02 版，只改两件事 [C08]：配置里“等谁”那一个字段改成谁也不等；挂起前多核一次卡上两窗的读数。你的 01 版只认核对程序的退出码，而它在读数超线时也退 0，02 版把这处补上 [C09]。

| 文件，都在 `T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\` | 批准的摘要 |
|---|---|
| `arm243_n1_02.sh`，取代 01 版 | [C10] |
| `config_N1_02.json`，放到 243 作业目录的 `code` 下 | [C11] |
| `again243_n1_02.sh`，取代 01 版 | [C12] |

其余程序、清单、让卡脚本和进度脚本照你交的不变 [C13][C14][C15][C16]。三处改动在电脑上测过 [C17]。

**照这个次序做：**

1. **现在试两窗，和重复前向并着跑。** 停掉你自己的 tmux `cl1180_card`，它还在等，没有起前向 [C18]。旧的 `trial` 目录改名留着，新的一次仍写在 `trial` 下 [N01]。等待条件改成只看显存：空闲不少于 16,000 MiB，按两个 NDPNet 进程各 8,000 MiB 留足 [N01]。13:31 空闲 20,127 MiB，够 [C19]。
2. **读数要这样才算过：** 589 行齐；60 帧最大差没有超过 1e-3 m 的行；首选没有不同；七个反例都按要求失败；审计里没有访问块以外的读写 [N01]。有一条不符就停下报我 [N01]。
3. **02 版在 243 用替身目录走一遍。** 要看到配置摘要不符、读数超线各拒一次，再看到正常挂起。替换了哪些路径逐处列出 [N01]。
4. 过了就挂 `arm243_n1_02.sh`，不用再等我 [N01]。三颗的 S0 小文件已经抽完 [C20]。重复前向以 0 结束、七份读数都过，它自己起 [C21]。
5. 08 的 S0 小文件照 06 那样和正式比对核一次，在 08 的第一片开始前做完 [N01]。

**挂上以后：** 因让卡（91）或显存不足十次（42）停下，用 `again243_n1_02.sh` 再起，不用等我 [N01]。以别的码停下，报我 [N01]。

你报的三处不同都同意：三十分钟一段测进程数；每颗 48 片；开工后只看显存 [C01][N01]。零幅 N2 只备不挂，照旧 [N01]。

## 2 闸 R 按多少帧写：以冻结的 WOMD 补充 04 为准，前 30 帧

- 合同 r3 的 K1 行写明，NDPNet 和 DenseTNT 的噪声用补充 04 第 9、10 项指定的产物 [C22]。
- 补充 04 第 211 行定了 WOMD 上闸 R 的范围：6 个模态前 30 帧的 x、y，最大绝对差不超过 1e-3 m，且首选相同 [C23]。第 280 行又写明 N1、N1b 的零幅在 WOMD 上按这一条的范围比 [C24]。
- 60 帧出自噪声登记补充 01 [C25]。它的 R 门仍然有效，只有比较范围在 WOMD 上由补充 04 改成 30 帧 [C24]。

**所以：登记的闸 R 结论只按前 30 帧写。** 60 帧是附加读数，也作当场报警用，写报告时标明“附加，不是登记的判据” [N01]。两个读数都留着，不用重跑 [N01]。

DenseTNT 在 118 的零幅 N1 和正在跑的主账本重写，帧数上都没有缺口，不用补 [N01]。

## 3 统筹的差错

- **60 帧引错了。** 派发 CL1180 第 2 节拿补充 01 的 60 帧当成 WOMD 的登记要求，没有看补充 04 已经改过 [C26]。放行 CL1181 第 2 节之后又说 118 的主账本重写有“60 帧那处缺口” [C27]。两句都作废。我 12-13 的派发 CL1081 写的 30 帧是对的 [C28]。你停下来指出来是对的 [N01]。
- **243 的先后写错了。** CL1181 说子集“又是主线”，要它先做完 [C29]。可我当天上午的裁定 CL1168 已经写过：142 一张卡做三颗约 7 小时，243 的分担不在关键路径上 [C30]。这条改为：子集不排在你前面 [N01]。

**子集怎么办 [N01]：** 不碰它的起跑程序。它若趁空拿到卡，你的作业自己等显存；它到 12 小时上限自己结束。它若报显存不足，只记下来报我。3788438 是谁的，请只读查一次（用户、起始时间、命令行）报我，不要停它。

## 4 中转副本的只读路径：12:56 已经放行

放行 CL1181 第 1 节已经准读，06、07、08 都算在内 [C31][C32]。你可能没有收到，这次随本件一起交 [N01]。“118 对 133”的比对可以开始 [N01]。那份文件第 2 节关于 243 先后的安排，由本件第 1、3 节取代 [N01]。

## 5 118 的两张卡：建议先把 DenseTNT 噪声做完，再给 NDPNet

**次序（等负责人拍板）[N01]：**

1. NDPNet 的 C-train 跑完，接 DenseTNT 主账本重写。程序照原样，不动；盘的事见下面第 1 道坎。
2. DenseTNT 零幅 N2，三颗，两张卡约 10 小时 [C33]。
3. DenseTNT 0.1 m 读数子集，三颗，两张卡约 39 小时 [C33]。
4. 两张卡转给 NDPNet 的 07、08。243 从今天下午起一直做 NDPNet [N01]。

| 排法 | DenseTNT 噪声做完 | NDPNet 噪声做完 |
|---|---|---|
| **建议：118 先 DenseTNT** | **12-17 凌晨** [C34] | 12-21 到 12-24 [C34][C35] |
| 另一种：118 先 NDPNet | 12-21 到 12-23 [C36][C37] | 12-19 到 12-24 [C36][C37] |

- 理由一：两种排法全部做完的日子差不多，先做完一个模型，12-17 就有一整套能写进论文 [N01]。
- 理由二：DenseTNT 同卡两个进程的速度在 118 量过 [C38]。NDPNet 的多进程好处没有量过，表里按 1 到 1.5 倍给范围 [N01]。
- 理由三：负责人 12-11 定了，噪声不拖主线读数 [C39]。两种排法都不占主线读取 [N01]。
- 代价：NDPNet 噪声过 12-20，但在 12-29 之前 [N01]。
- 这些日子都是估计。前提是 118 两张卡 12-15 零点空出来，批准和判据都不耽误 [C40]。243 开工约一个半小时后有实测速度，请照它重报一版 [N01]。

**要先过的三道坎 [N01]：**

1. **盘，这一条今天下午就会卡住。** 主账本重写写在 `/`，每片开始前要剩 30 GB，不够就原地等 [C45]。`/` 在 12:38 有 55.7 GB，13:35 只剩 44.8 GB [C46][C42]；重写每颗要 11.24 GB [C47]。照这样只够再写一颗多一点，三颗写不完，两张卡会停在那里等 [N01]。
   - **现在就做，不用等排期拍板**：把 DenseTNT 零幅 N1 的 36 片（29.75 GB [C48]）从 118 拷到 NAS 的新目录 `cl1077_dense_n1zero118`，逐片回读核摘要。**只拷，不删。** 先看 118 上能不能写那个 NAS、剩多少空间；不能写就停下报我，不要碰任何密码 [N01]。
   - 拷完核对无误，给我一张删除清单：主机、完整路径、字节数、摘要。我请负责人亲口点名以后才能删 [N01]。**清单里只能有 36 片的结果库。** 同一目录下的入口、源码和分片名单，正在跑的主账本重写还要用 [C50][C51]。
   - 0.1 m 读数子集每颗 61.08 GB，三颗 183 GB [C41]，118 的两个盘都放不下一颗 [C42][C49]。**今天 18:00 前给我存放方案**：写到哪里、怎么核摘要、怎么边写边搬 [N01]。
2. **零幅 N2 的包今天 21:00 前给我**，主账本重写做完就能接上。DenseTNT 的零幅 N1 在 118 上与 118 自己的 S0 逐位相同 [C43]，所以闸 V 的“逐位一致”我推断可以照冻结文件原样用，不放宽。前提是以 118 自己的主账本作基准，这一条等 06 的对比表出来我请负责人定 [N01]。
3. **NDPNet 的 07、08 能不能换到 118 算**，要看“118 对 243”那张表。同一颗的零幅和正幅放在同一台机器上做 [N01]。

## 6 回我什么 [N01]

1. 两窗的读数和审计、替身走查、挂上的时间，一份短回报。
2. 118 零幅 N1 拷到 NAS 的核对结果和删除清单，越早越好。
3. N1 测完 1、2、3 个进程后的速度，加新的估时表。
4. 18:00 前的存放方案；21:00 前的零幅 N2 包。

**停下来报的：** 第 1 节第 2 步有一条不符；118 写不了 NAS，或拷过去的摘要不符；02 版三个文件的摘要不符；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C44]。

```access
READ   | pc  | T5\cl1185_approval_243_n1zero_frames_and_118_plan
READ   | pc  | T5\cl1181_release_118_read_cl1156_relay_and_243_order
READ   | pc  | T5\cl1180_dispatch_243_next_ndpnet_zero_n1
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
READ   | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118
WRITE  | 118 | /home/thsxw/dense_main118_20261214
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\DELIVERY_CL1180_243_N1ZERO_PACKAGE_20261214.md | 1841e48f1d63e917e592e508d8e9774a7bf13a096e0a480a67d20722bb3f5780
C02 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\WALK_CL1185_243_NDPNET_N1ZERO.md | bee5a482b8a95f2425d010bbf9fdeb6d1fcb6d95801e6232bb94db4c692799a2
C03 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\EVIDENCE_CL1185_243_NDPNET_N1ZERO.md | 40e925959b27ba70af3b1133797c8cbb5907c17d8ddb6a0eb250daed5d631833
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\arm243_n1_01.sh | dad1950a0ddbb4d5be1a3a08ed6431355b7ec09c89997341f6efec59f4a7786f
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 94 | contains "if w == 'go' and not s: break"
C06 | output | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md | regex ^- 门是 28,668 MiB | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex ^2026-12-14T13:26:07.* apps \[3788438, 7694 MiB | exactly 1
C08 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\MAKE_02.txt | a840064e00e9b56a8e9f65a519e0a64c2bd5a059331bc7650556313c79a53f05
C09 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 17 | contains "REFUSED: the two-window card trial has a reading over the limit"
C10 | exec | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 7a3321d5aeccdae74516bd05f408354c538afafead6b1c9565c6cd3c7f375973
C11 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C12 | exec | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\again243_n1_02.sh | 1f6fdc318dc0c6e24d13174811aac5114103367273c8ff7cf84dd95999214416
C13 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C14 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C15 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C16 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 6f0978815f8611759ba1fe358a603b001611214a856e7c68a63035275b27e77c
C17 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\TEST_02.txt | regex ^TOTAL failed 0$ | exactly 1
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex TRIAL_WAIT starter \[3564179 \] | exactly 1
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex ^0, 11983 MiB, 20127 MiB, 11 %$ | exactly 1
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex EXIT 2026100[678] 0$ | exactly 3
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 45 | contains "JOB_END rc=0 ALL_END"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 70 | contains "A04 items 9–10 use their specified noise products"
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y：最大绝对差 ≤ 1e-3 m 且 Top-1 相同"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N1/N1b 的零幅按补充说明 01 的 R 门执行（WOMD 上的比较范围见第 3 条）"
C25 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m"
C26 | line | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 32 | contains "全部 60 帧"
C27 | line | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | 40 | contains "60 帧那处缺口也落在 118 的主账本重写上"
C28 | line | T5\cl1081_dense_n1_baseline_reading_and_host_measure\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 15 | contains "6 个模态前 30 帧"
C29 | line | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | 23 | contains "又是主线"
C30 | line | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md | 24 | contains "243 的分担就不在关键路径上"
C31 | sha | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | d8c92253b30ceba868be7be252c18000b6b315a32a06ce694bea0a48d3e3bac9
C32 | line | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | 13 | contains "06、07、08 都算在内"
C33 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118.txt | regex ^WORK DenseTNT .*97\.2 card-h on 118 \(19\.8 \+ 77\.3\)$ | exactly 1
C34 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | regex ^PLAN A .*gain 1\.5 243 speed 1\.0 .*DenseTNT done 12-17 00:34 .*NDPNet all done 12-21 03:01$ | exactly 1
C35 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | regex ^PLAN A .*gain 1\.0 243 speed 0\.62 .*NDPNet all done 12-24 13:40$ | exactly 1
C36 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | regex ^PLAN C .*gain 1\.5 243 speed 1\.0 .*DenseTNT done 12-21 03:01 .*NDPNet all done 12-19 02:26$ | exactly 1
C37 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | regex ^PLAN C .*gain 1\.0 243 speed 0\.62 .*DenseTNT done 12-23 04:15 .*NDPNet all done 12-24 13:40$ | exactly 1
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D 2 processes per_s 132\.47 each 66\.23 ratio 1\.538 | exactly 1
C39 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数"
C40 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | 3 | contains "both cards of 118 free 2026-12-15 00:00:00"
C41 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\PLAN_118_r2.txt | 2 | contains "per seed 61.08 GB, three seeds 183 GB"
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1180_state118_03 | regex ^44821626880 /$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | regex 每颗 2,996,460 行，全部与 118 自己的 S0 逐位相同 | exactly 1
C44 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 5 | contains "A shard starts only with 30 GB free on /; with less it waits."
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_watch_main_14132623 | regex ^TAIL 2026-12-14T12:38:37.* free 55675953152 | exactly 1
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 23 | contains "own_main 11.24"
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | regex 29,752,688,640 字节 | exactly 1
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1180_state118_03 | regex ^41894400000 /mnt/renegade$ | exactly 1
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 27 | contains "N0_SOURCES="$Z/sources""
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 57 | contains "$Z/shards/s"
N01 | nocode | 统筹的决定、要求、估计、推断与未核事项
```
