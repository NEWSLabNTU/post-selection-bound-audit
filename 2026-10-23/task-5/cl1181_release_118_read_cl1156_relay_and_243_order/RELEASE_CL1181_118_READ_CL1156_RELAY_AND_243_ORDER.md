# 放行 CL1181：118 可以只读 NAS 上的 CL1156 中转件；243 上让 Wayformer 子集先做完，NDPNet 再接 [C01]

Tier 1 - 判错的代价：对比表读错字节，或 243 上两个任务抢显存、有一个白跑；恢复途径：都不读标签，可重读、可重跑 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh

写于 2026-12-14 12:56，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付起跑回报的会话 [C01]。

转发即可执行 [N01]。**先看第 2 节，243 那件急。**

## 1 中转件：准读

- 准在 118 上只读 `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay`。06、07、08 都算在内，不用再报 [N01]。
- 依据：这三份是 133 主账本的前 30 帧派生件，每份 5,858 窗、3,299,254 行，不含标签 [C02][C03]。06 的摘要以下面这条为准 [C04]，07、08 见 [C05][C06]。
- **整份摘要和逐行比较在同一遍里做**，不要先整读一遍再读第二遍 [N01]。读完摘要不符，这一遍的数全部作废，报我 [N01]。
- 同一时间只开一个读取。133 的 MTR 队列也在写这个 NAS，NAS 慢它就会自己停 [N01]。
- 不复制到 118 的盘，不改、不删中转件 [N01]。

## 2 243：两边撞在一起，请马上看一眼

- 12:48:36（243 时间）你的 07 第一遍在空卡上起跑 [C07]。同一段空当里，Wayformer 子集也起了一段前向 [C08]。到 12:49:39，整张卡只剩 276 MiB [C09]。再大一点，两边就有一个会爆显存 [N01]。
- 子集做完 06 的 A 段，07 的 A 段做到 31 窗里的 17 窗 [C10][C08]。后面的段要等卡上有 28,668 MiB 空闲才起 [C11]。你的四遍连着跑，它就要等到你全部跑完 [N01]。
- **定：Wayformer 子集先做完。** 它剩下的段很短，又是主线；我估计占卡十几分钟，加上装载会更久一些 [N01]。

做法 [N01]：

1. 先只读看一次：你的 07 第一遍、子集的起跑程序，各自还在不在，有没有报显存不足。
2. 子集的起跑程序还在：在你自己的目录放让卡文件 `YIELD`。作业会做完手上这一遍，在下一遍之前停下，不会丢结果 [C12]。
3. 子集的起跑程序退出以后，把让卡文件**改名移开，不删**，再起同一个 `job243.sh`。做完的遍会跳过 [C13]。写个等待脚本自动接，别让卡空着；等待脚本是你自己的工具，测过就用，不用等我批。
4. 子集已经自己结束：不用让，照跑。
5. 你的那一遍若因显存不足停了：等子集退出后原样再起，不用问我。子集若失败：只记下来报我，不要替它重起。

**让卡会误触发你的收尾比对。** `after243.sh` 见到日志里任何一行 `JOB_END` 就开始 [C14]，让卡停下时也会写这一行 [C12]。放让卡文件之前，先停掉你自己的 `cl1179_after`；改成只认 `JOB_END rc=0 ALL_END`，再重新挂，输出用新目录 [N01]。CL1180 第 4 节第一条也照此认，别认成让卡那一行 [C15]。

## 3 你回报里的其余几件

- **截断那张表收下。** 碰上限的 1,385 窗和没碰的 4,473 窗，118 同卡两遍的最大差都在 1e-5 m 上下，首选都没变 [C16][C17]。所以 118 同卡不能逐位重复，不能归到截断上。“累加次序不同”是合理的解释，但没有直接测过，写报告时标成推断 [N01]。碰上限的窗超过 1e-5 m 的比例高一些，原因也没有测，同样标明 [N01]。
- 118 对 243、243 对正式账本两组，等 243 跑完照原计划交 [N01]。
- `/mnt/renegade` 若低于 15 GB 停下：空间回来就用批过的等待程序续跑，不用等我 [C18][N01]。
- **60 帧那处缺口也落在 118 的主账本重写上**，它用的同样是只存 30 帧的入口 [C19]。现在不停、不改，继续跑；要不要补由我定，我会和零幅 N1 一起处理 [N01]。06 的对比表里写明只比了前 30 帧 [N01]。

**停下来报的：** 中转件摘要不符；子集或你的作业报显存以外的错；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C20]。

```access
READ   | pc  | T5\cl1181_release_118_read_cl1156_relay_and_243_order
READ   | pc  | T5\cl1180_dispatch_243_next_ndpnet_zero_n1
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
WRITE  | 118 | /home/thsxw/dense_main118_20261214
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\REPORT_CL1175_CL1179_STARTED_20261214.md | 6ddd88be54a857fe13f9254fd8bfd63bd9c714faabfbbfbb9f2088cd17be6fdc
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1153_watch_10.txt | regex ^VERIFY PASS .*windows.: 5858, .rows.: 3299254, .file_bytes.: 9676711982,  | exactly 3
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261006_first30\.bin 9676711982 0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d  | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261007_first30\.bin 9676711982 35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52  | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1156_final241_01.txt | regex  LANDED densetnt_20261008_first30\.bin 9676711982 64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9  | exactly 1
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7806_10.4.42.243\stdout.txt | 5 | contains "2026-12-14T12:48:36+08:00 RUN_START a_20261007_p1_t1 free card MiB 32085"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7807_10.4.42.243\stdout.txt | 7 | contains "20261007 A saved 17 statistics"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7807_10.4.42.243\stdout.txt | 1 | contains "GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb, 276"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7807_10.4.42.243\stdout.txt | 6 | contains "20261006 A saved 31 statistics"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 20 | contains "s['free']>=PEAK+MARGIN"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 18 | contains "YIELD before $tag"
C13 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 8ca0d834843d95a7169d55e03e3dfeda98f4409d947ab748f7ccc26c97cfbc1b
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\after243.sh | 9 | contains "until grep -q ' JOB_END '"
C15 | sha | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 375cdb490de0605ec562b301a8c2229af6c2af819d82fe7882dd98ac45a6b688
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_0[678] at_cap windows 1385 bitwise_equal 0 first_choice_differs 0 .* max_m 1\.\d+e-05$ | exactly 3
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_0[678] below_cap windows 4473 bitwise_equal 0 first_choice_differs 0 .* max_m 2\.\d+e-05$ | exactly 3
C18 | sha | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md | fe23321163ff5a6f047b495e3c6ba7c1eb778650651e7f9830252037cc97f2e9
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 5 | contains "VALUES    6 x 30 x 2"
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、估计、推断与未核事项
```
