# 回报 CL1175 加 CL1179：118 两张卡都起来了；06 那张对比表要读一条访问块外的路径，请先定

Tier 1 - 若写错，06 的对比表会晚出；恢复：改路径重读，不重跑前向。

Action: read-only

时间：2026-12-14 12:53。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 批准 CL1179 [C01]、CL1175 [C02]；118、243 的运行记录。

## 1. 起跑

- **C-train 的 NDPNet 12:37:26 续跑，卡上核对三颗都过，GPU1 在跑全量** [C10][C11]。12:52:15 三颗各做完 20 片，共 100 片 [C12]；照这个速度约 13:50 做完，再算六张表 [N02]。
- **主账本 12:38:09 挂上，GPU0 已在跑 06 的前两片** [C13]。开跑前两窗的 S0 与已收下的逐位相同 [C14]。GPU1 等 NDPNet 的收尾行。次序照你写的，没有反 [C10][C13]。
- DenseTNT 的 C-train 12:37:14 正常结束，三颗各 100 片 [C15][C16]。

## 2. 要你定：06 的对比表从哪里读 133 的行

**我提议读 NAS 上 CL1156 的中转件，不碰 133。** 它就是三颗主账的前 30 帧派生件，逐行齐全，当时与 133 源文件核过摘要 [C20]。118 上同一个 NAS 已挂着 [C21]。

- 路径：118 的 `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay`，只读。
- 读 `densetnt_20261006_first30.bin`（9,676,711,982 字节，摘要 0b6793ba148d…）和同名窗口清单 [C20]。读之前先重算整份摘要。
- 只在处理器上顺序读一遍，不复制到 118 的盘。07、08 以后照用。
- 我估计 06 的 12 片约 17:15 写完 [N02]。**请在那之前放行这条路径**，否则两小时内交不出第 1 样。

## 3. 补项①已有的部分：截断不是同卡不能复现的来源

5,858 窗里有 **1,385 窗（23.6%）碰上限**，最多的一窗 831 个邻居 [C30]。118 同卡两遍的差，分开数：

| 种子 | 碰上限，1,385 窗：超过 1e-5 m 的窗、最大差 | 没碰，4,473 窗：超过 1e-5 m 的窗、最大差 | 出处 |
|---|---|---|---|
| 06 | 39；1.6e-5 m | 60；2.2e-5 m | [C31][C32] |
| 07 | 39；1.6e-5 m | 59；2.3e-5 m | [C33][C34] |
| 08 | 38；2.0e-5 m | 56；2.7e-5 m | [C35][C36] |

没有一窗超过 1e-3 m。照你定的读法，两类窗都在 1e-5 m 上下，是累加次序不同，不是邻居不同 [N02]。碰上限的窗里超过 1e-5 m 的比例高一些（2.8% 对 1.3%），那些窗的地图也更密 [C31][C32][N02]。
数法先用 66 条训练记录对过：名单与模型内部那次搜索相同 [C37]。118 对 243、243 对正式账本两组等 243 跑完。

## 4. 其余进度

- **补项②**：最后一片是 training-00994，处理器参照已做好，66 条里有 16 条碰上限 [C40]。等 GPU1 跑到这一片就核。
- **243**：06 两遍和对正式账本都已做完，07 第一遍在跑 [C41]。07 的回执摘要、字节数都对上 [C42]，收尾的比对已挂在 243 的 tmux 里 [C43]。估计 16:00 前后全部做完 [N02]。

## 5. 风险

- **118 的 `/mnt/renegade` 在变少**：11:14 还有 43.0 GB，12:52 剩 21.3 GB [C50][C51]。我的 C-train 目录一共 0.82 GB，不是我写的 [C52]。程序每片开始前要有 15 GB，不够就停在片的边上，做完的片不丢；空间回来后用批过的等待程序续跑 [N01]。
- 243 的卡上还有同账号另一个会话的任务，占 27 GB [C44]。两边目前都在跑 [C41]。

## 6. 工程差错，逐次列出

- 243 的收尾脚本第一次把慢盘上的读库放在 SSH 会话里，超过时限断开，等待程序没挂上。第二次只挂等待程序，已在跑 [C43]。主作业没有受影响 [C41]。
- 没有读标签，没有删文件，没有打开表的数值 [N01]。

```access
READ   | pc  | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
WRITE  | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/ndp_hours118_20261211
READ   | 118 | /mnt/renegade/thsxw
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
```

```claims
C01 | sha | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md | fe23321163ff5a6f047b495e3c6ba7c1eb778650651e7f9830252037cc97f2e9
C02 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_resumed_full_04 | regex ^START 2026-12-14T12:37:26\+08:00$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_resumed_full_04 | regex ^2026-12-14T12:37:45\+08:00 STEP_EXIT start_check_ndpnet 0 | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_state118_01 | regex ^ndpnet \d+ roots 20 of 100$ | exactly 3
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | regex ^2026-12-14T12:38:37\+08:00 SHARD_START 20261006_s0[01]_ | exactly 2
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | regex ^2026-12-14T12:38:37\+08:00 START_CHECK_OK gpu0$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_wait_end_02 | regex ^2026-12-14T12:37:14\+08:00 LANE_END gpu0 densetnt rc=0$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_wait_end_02 | regex ^densetnt \d+ roots 100$ | exactly 3
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_state118_01 | regex fuse.sshfs /home/thsxw/labdrive_home$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^CAP windows 5858 at_cap 1385 percent 23\.6 most_neighbours_max 831 | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_06 at_cap windows 1385 bitwise_equal 0 first_choice_differs 0 over_1e-5 39 over_1e-3 0 .* max_m 1\.529e-05$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_06 below_cap windows 4473 bitwise_equal 0 first_choice_differs 0 over_1e-5 60 over_1e-3 0 .* max_m 2\.161e-05$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_07 at_cap windows 1385 bitwise_equal 0 first_choice_differs 0 over_1e-5 39 over_1e-3 0 .* max_m 1\.526e-05$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_07 below_cap windows 4473 bitwise_equal 0 first_choice_differs 0 over_1e-5 59 over_1e-3 0 .* max_m 2\.289e-05$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_08 at_cap windows 1385 bitwise_equal 0 first_choice_differs 0 over_1e-5 38 over_1e-3 0 .* max_m 1\.907e-05$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_08 below_cap windows 4473 bitwise_equal 0 first_choice_differs 0 over_1e-5 56 over_1e-3 0 .* max_m 2\.607e-05$ | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_start_cpu_01 | regex ^KNOWN PASS observed | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_read_cpu_01 | regex REFERENCE rc=0 3 seeds; SEARCH NDPNet_map_encoder.py:143 calls 198 calls over the cap 48 | exactly 1
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7806_10.4.42.243\stdout.txt | regex ^2026-12-14T12:48:36\+08:00 RUN_START a_20261007_p1_t1 | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7794_10.4.42.243\stdout.txt | regex ^2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96 | exactly 1
C43 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7804_10.4.42.243\stdout.txt | regex ^2026-12-14T12:47:31\+08:00 AFTER_WAIT$ | exactly 1
C44 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7806_10.4.42.243\stdout.txt | regex ^3715671, 27230 MiB$ | exactly 1
C50 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_full_read_01 | regex ^2026-12-14T11:14:03\+08:00 STEP start_common start 1 free 42961580032$ | exactly 1
C51 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_state118_01 | regex ^21329096704 /mnt/renegade$ | exactly 1
C52 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_space_01 | regex ^820832439\s+/mnt/renegade/thsxw/cl1148_ctrain$ | exactly 1
N01 | nocode | 本会话这次的动作和设定；如实列出
N02 | nocode | 由上面几行实测推出的判断和估计
```

