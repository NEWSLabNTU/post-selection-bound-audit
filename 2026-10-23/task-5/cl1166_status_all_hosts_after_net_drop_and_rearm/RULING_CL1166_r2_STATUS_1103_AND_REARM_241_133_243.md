# 裁定 CL1166：12-14 11:03 五台机器的只读现状；没有作业是断线弄死的；241 两张卡现在接什么；/mnt/evo 与种子 08 写 /home

Tier 1 - 判错的代价：卡继续空着，或把一个工具缺陷当成断线处理；恢复途径：本件放行的都不读标签、可重做，开标签与带等待程序的起跑仍各自另批 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 11:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件，各看自己那一节：MTR WOMD 执行（第 2 节）；Wayformer WOMD 执行（第 3 节）；读取线（第 4 节）；Wayformer nuPlan 执行（第 5 节）；多对象 WOMD 执行（第 6 节）[N01]。

SUPERSEDED-OK ssh_log.py 241 与 243 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。

取代：同目录的 `RULING_CL1166_STATUS_1103_AND_REARM_241_133_243.md`，那一版没有发出，作废 [N01]。

转发即可执行 [N01]。本件不放行：开任何标签、写总日志、删除任何服务器文件、动别人的进程 [N01]。

## 0 统筹的差错

夜里到的件我到 11:02 才看到：118 的 C-train 设计、A/B/D 结果、/mnt/evo 的读数与种子 08 写 /home 的建议。118 两张卡因此从 06:55 空到现在；241 的 GPU1 从 07:21 空到现在，也没有人接手 [C01][C02][N01]。

又一处：作废的那一版把盘的读数单位写错了，把 GiB 写成了 GB，并据此让 Wayformer WOMD 执行方去查 `/mnt/evo` 少掉的 10 GB。那 10 GB 不存在。本版已改，别的内容没有变 [C02][N01]。

## 1 现状（我自己只读看的，11:00 到 11:04）

这次是我按用户 11:02 的要求直接连的，只读，用的是各线已有的连接工具，原始输出都留了 [C02][C03][C04][C05][C06][C07]。139 我没有连：我手上没有它的连接工具 [N01]。

| 机器、卡 | 卡上是谁 | 我们的作业 | 出处 |
|---|---|---|---|
| 118 两张卡 | 没有进程 | 零幅作业与 A/B/D 都已结束，tmux 里没有会话；C-train 等我批准，已批（CL1167）[C08] | [C06] |
| 241 GPU0 | 别的用户三个进程，共约 8.0 GB | 没有我们的 | [C02] |
| 241 GPU1 | 别的用户两个进程，共约 7.1 GB | 没有我们的 | [C02] |
| 243 | 别的用户一个进程，约 10.2 GB | NDPNet 08 的目录里 04:16 有回执、05:05 有退出文件；没有我们的 GPU 进程，tmux 里没有会话 | [C04][C05] |
| 133 | 别的用户三个 CARLA 进程，共约 18.1 GB | 队列程序都活着（tmux 两个会话），但卡上没有我们的进程 | [C07] |
| 139 | 没看 | 133 上有一条从 139 拉文件的连接是通的 | [C07] |

**死因：没有一项是断线或电脑上的进程造成的。** 五台机器都没有重启过；作业都是在服务器的 tmux 里跑的 [C02][C04][C06][C07]。

- 241 的 Wayformer WOMD 07 噪声链：06:31:43 正常完成，没有重挂过 [C03]。
- 241 的 MTR WOMD 06：等待程序 06:32:54 照条件起了作业；次序账本 07:20:58 做完，退出码 0，148,468 个动作，已核对；下一步 32 窗核验被自己的工具拒绝（退出码 3，原因写的是不认识这个种子），作业 07:21:30 以退出码 4 结束 [C03]。
- 243 的 NDPNet 08：见上表；退出码我没有打开看 [N01]。
- 空卡的原因是三样：等我批准（118），工具缺陷后没有人接（241 GPU1），多对象 WOMD 的起跑脚本在修订（241 GPU0）[N01]。

盘，单位是 GiB（2 的 30 次方字节）：241 的 `/mnt/evo` 可用 115，约合 123.5 GB，`/home` 1,701；243 的 `/mnt/disk1` 2,762；118 的 `/` 33；133 的 `/mnt/p5plus` 63、`/home` 14 [C02][C04][C06][C07]。

## 2 给 MTR WOMD 执行：241 两张卡现在都归你用

1. **06 接着做。** 32 窗核验那一步的拒绝是你自己工具的缺陷，自己修，从这一步接着跑，次序账本不重做 [C03]。约束不变：32 窗与正式账本逐位相同，否则照 CL1150 重算 [C09]。修的地方只限让工具认这个种子；动了别的，先把差异报我 [N01]。差异与新摘要随运行回报交我 [N01]。
2. **08 搬到 241 现在就可以起。** CL1163 已按摘要批准，包在 241 上、演练通过的记录我收到了，摘要相符 [C10][C11]。CL1163 的七个条件照旧 [C10]。06 已经起过并在收尾，条件 1 里“不早于 06 起跑”这一半已满足 [C03]。
3. **GPU0 借给你，到多对象 WOMD 起跑为止。** 多对象照负责人 12-13 23:34 的话可以与别人同卡，只看显存 [C12]。你在 GPU0 上至多一个进程、不超过 12,288 MiB，与你等待程序用的数相同 [C03]。
4. **133 的 80 行。** 队列程序活了 10 个半小时，卡上却没有你的进程，卡被别人的 CARLA 占着约 18 GB [C07]。一小时内报我：队列在等什么；哪些行改到 241 的两张卡上做更快。时间更新我收到了，摘要相符 [C13]。要搬的行，主机逐位核对先行 [C09]。
5. **139：** 一并报 08 加验的状态，和 139 的卡现状 [N01]。
6. 所有作业与等待程序都在服务器的 tmux 里；带等待程序、自己会起的，照旧先交我按摘要批准；你在场直接起、不读标签、可重做的，不用等我 [N01]。

## 3 给 Wayformer WOMD 执行：种子 08 全程写 /home，同意

- 交付收下，摘要相符 [C14]。07 链 06:31:43 完成 [C03]；请交链的收尾回报 [N01]。
- **种子 08 的各集全程写 241 的 `/home/thsxw/wf_p7_cl1020`：同意。** 一颗要 109.49 GB，`/mnt/evo` 放不下 [C15]。
- **短演练现在放行**（写上面那个目录，不读标签）[N01]。四个改过的生成程序我还没有读；演练输出与它们一起交来，我读后按摘要批准，18:00 前给你，赶在 08 训练结束之前 [C16][N01]。
- `/mnt/evo` 11:02 是 115 GiB，约合 123.5 GB，与你估的链结束时的数相差不到 2 GB [C02][C15]。不用查 [N01]。
- 241 上你还有两个 06 的等待程序和一个卡读数记录在跑，都一天多了 [C02]。报我它们还有没有用；没用的由你自己结束，只限你自己起的 [N01]。

## 4 给读取线

- DenseTNT 三颗派生件已到 241，执行方回报我收到了，摘要相符 [C17]。照 CL1157 做到达核对 [C18]。
- **以后接收的文件一律落 241 的 `/home`，不落 `/mnt/evo`。** `/mnt/evo` 只剩约 123.5 GB，多对象 WOMD 的起跑门是 70 GB，约 58 GB 的接收落在那里会压到门下 [C02][C19]。已在 `/mnt/evo` 的 8.01 GB 不动 [C15]。

## 5 给 Wayformer nuPlan 执行

- CL1165 照旧 [C20]。243 上 NDPNet 08 已不在卡上 [C04]。
- 提醒：243 的卡上有别人约 10.2 GB 的进程，空闲约 22 GB，低于脚本的起跑门 [C04]。照 CL1165 第 2 节把预读原样报我，不改门；门高于实际需要的话，把子集实测的显存峰值报我，我再定 [N01]。
- NDPNet 线会在 243 上先跑一个约一小时、占显存很小的重复前向（CL1167）[C08]。两边互不等待，只看显存 [N01]。

## 6 给多对象 WOMD 执行

CL1164 照旧 [C21]。`/mnt/evo` 约 123.5 GB，高于你的 70 GB 门 [C02][C19]。GPU0 暂借 MTR，一个进程、不超过 12,288 MiB，不影响你显存够就起 [N01]。

**停下来报的：** 要删任何文件；要开标签；32 窗不逐位相同；要碰各自已有访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C22]。

```access
READ   | pc  | T5\cl1166_status_all_hosts_after_net_drop_and_rearm
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
WRITE  | 241 | /home/thsxw/wf_p7_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | a13b7153420151831da4f99715f22ba81626a8386b5da60ec3bb382acbdc305c
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7661_10.4.42.241\stdout.txt | 0a36dd0aa0283f319bf331f61e1ba0dd11816549376008363a23e3f48ffbc18d
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7663_10.4.42.241\stdout.txt | d098b1145001a0577d9a1746ea7fd78fe7d8c5a9074b96414c5f54082d46103b
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7662_10.4.42.243\stdout.txt | 95512b71a3633fb92b46012053057008618217ab2a0ef09239a3d6807a067e18
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7664_10.4.42.243\stdout.txt | 9148e378958ae151aa357bab7871d634bbccf8a0f4a9f01bf24b4005eb531be4
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1166_status_118_20261214_1104.txt | 97db73337b2191acf31f9b84b71b34255e9b75e156e6aae50e6ca4e3dcdfbc72
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1166_status_133_20261214_1104.txt | e2e3da672f02bcea491eef7067ef110fc36ac01fd230b1bc1b540836d0b0a836
C08 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C09 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C10 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | e7f7494a2ad86b227c234359f941cf54be7f73dccce96f1ede956e01eaacf282
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\RECORD_CL1163_S08_PACKAGE_ON_241_PREFLIGHT_PASS_20261214.md | 560f2a47cb99b68af306c6fdcdea357cb92e08ce3dbbad833d926bfe14de5876
C12 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\TIME_UPDATE_80_ROWS_20261214_0320.md | 04aee3a891350f0d76e3fd51a1ed6fc50152eaf3d3c05f332250ddebe1e424c2
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | c3aa3d7dfcdce6bd1e97dbe71e9e9aee26300bb3f1b747ffc7468bc361005ac0
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | 10 | contains "One seed takes 109.49 GB"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | 12 | contains "approve the four changed generator files"
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C18 | sha | T5\cl1157_dispatch_reader_arrival_check_densetnt_241\DISPATCH_CL1157_READER_ARRIVAL_CHECK_DENSETNT_241.md | dae6c7f226a76db4fc221948e51744414733bfc5cf5b81b89578f600859fdfe7
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 10 | contains "MIN_EVO_BYTES=70000000000"
C20 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C21 | sha | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md | b9a87c9cf4254d6fc0d19b588e7950d23c00df45d036d08e326fc7f29162c4b4
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C23 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、范围、约束、推断与未核事项；用户 11:02 在本会话里的要求
```
