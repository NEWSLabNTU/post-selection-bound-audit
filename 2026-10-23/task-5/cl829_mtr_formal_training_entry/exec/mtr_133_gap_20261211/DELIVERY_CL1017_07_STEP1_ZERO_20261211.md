# CL1017-07 第一步交付：133 GPU0 上零幅 N2 与 07 正式账本 32 窗全部逐位相同

Tier 1 - 若写错，第二步会在与正式账本不同的数值环境里算噪声账本；恢复途径：第一步一分钟可重做，第二步还没开始 [N01]。
Action: none

写于 2026-12-11 22:54，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（7）。

## 1 依据

- 补充 07 [C01]：第一步的判法是全部窗逐行逐位相同。
- 补充 08 [C02]：第一步不必等 06 中段，现在就跑，判法不变 [C03]。

## 2 怎么跑的

- 启动器用 `tools/zero_launch_133_r2.sh` [C04]。照补充 08 第 2 节，比 r1 改了两处 [C05]：
  - 06 中段在跑时只记下它的进程，不拒绝；
  - 卡上空闲不到 12,288 MiB 时就等，每 60 s 看一次，最多等 120 min，而不是拒绝。
- r1 一次也没发出过 [C06]。
- 起跑 22:48:04，那时卡上空闲 14,288 MiB [C07]。
- 起跑前、跑完后各记了一次卡上进程 [C08]。前后都是三个：
  - 本账号的 06 证书段，1,018 MiB；
  - 其他账号的两个，起跑前 7,257 和 9,424 MiB，跑完后 7,156 和 9,424 MiB。
- 代码：
  - 零幅脚本 8457db5a…，调用的是 12-09 入口 `womd_throughput_gpu0.py`，进程启动时记下的摘要是 f46d41d7… [C09]；
  - 139 上算 07 正式账本的进程，启动时记下的入口摘要也是 f46d41d7… [C10]。
- 参照窗：照事先写定的规则，从 07 正式账本清单里取第 k × 5858 // 32 个（k = 0…31），共 32 窗 [C11]。
- 参照分片：这 32 个正式分片从 139 拷来，摘要与 139 的 `LEDGER.jsonl`（3fb6de34…）逐个一致 [C12][C13]。

## 3 结果

- **32 窗、11,603 个动作全部逐位相同** [C14][C15][C16]。
  - 七个键（traj、probs、kept_ids、top1、a_type、o_slot、i_index）的差异行数都是 0 [C17]；
  - 最大差 0，首选翻转 0 [C18][C19]。
- **两个负控都按要求查出不同** [C20]：
  - 参照数组的一行 traj 翻一个比特，比较器正好查出 1 行，只在 traj 上 [C21]。
  - 用登记幅度 0.01 m 跑第 0 窗（931 个动作）[C22]：
    - traj、probs 931 行全不同，kept_ids 135 行不同 [C23]；
    - 最大 |Δtraj| 0.5585… m，最大 |Δprobs| 4.008…×10⁻⁴ [C24]；
    - 首选翻转 0 [C25]。
- 退出码 0，22:48:04–22:48:53 [C26]。共用 47.1 s，其中初始化 8.6 s [C27][C28]。
- 结果文件 `zero_n2_01/ZERO_N2_RESULT.json`：
  - 133 上的摘要 0be9558e… [C29]；
  - 拷到本机 `records/step1/` 的副本也是这个摘要 [C30]。
  - 日志副本 `records/step1/zero_n2_01.log` [C31]。

**判定：** 照补充 07 第一步，第一步通过，可以进第二步 [N01]。

## 4 第二步还在等什么（补充 08 第 1、3 节）

- 两个条件：06 中段的进程退出，两个标记都在 [C32][C33]。
- 本机每 30 分钟只读一次 133 的进程表。
  - 22:39 第一次读：06 中段的 `run_middle.py`（1501879）与 `segment.py`（2156234）都在 [C34][C54]。
- 两个标记的检查写进了第二步启动器 `tools/noise_launch_133_r2.sh` [C35]，这是比 r1 新加的 [C36]。只查有无：
  - 数 06 `run.log` 里 `S06_MIDDLE_DONE` 有几行 [C35]；
  - 看 `MIDDLE_VERIFIED.json` 在不在 [C35]；
  - 看每个已完成段的 `ARCHIVE_VERIFIED.json` 在不在 [C35]；
  - 看有没有留下 `.inprogress` [C35]。
  
  文件内容一概不打印 [C35]。
- 这几样都是 06 运行器在全部段核完之后才写的 [C37][C38][C39]。
- 进程一退出就跑这个启动器。标记不齐，它就拒绝，不起噪声 [C35]。

## 5 /mnt/p5plus：第一次读（补充 08 第 4 节）

- 22:48:45 读到可用 38,194,937,856 B [C40]。
- 06 中段的目录在这块盘上，共 8,723,999,378 B [C41]。
  - 其中 8,723,986,887 B 是 12-10 拷进来的输入 [C42]；
  - 近 30 分钟里只有 `run.log` 一个文件变过，现在 4,798 B [C43][C44]。
- 06 中段的输出不写这块盘：
  - 运行器把每段结果写到第二个参数下的 `computed` [C45]；
  - 第二个参数是 NAS 上的路径 [C46]；
  - NAS 上 `s06_133_middle_stage_20261210/computed` 确实存在 [C47]。
- 可用量四次读数：

  | 时间 | 可用字节 |
  |---|---|
  | 22:21:52 | 41,832,566,784 [C48] |
  | 22:34:03 | 39,699,222,528 [C49] |
  | 22:36:29 | 39,611,252,736 [C50] |
  | 22:48:45 | 38,194,937,856 [C40] |

  - 头尾 26 分 53 秒少了 3,637,628,928 B，约 8.1 GB/h。这是本机按表中读数算的，属推断 [N01]。
  - 照这个速度，可用量约在 23:57 前后低于 29,016,860,839 B [N01]。这是 DenseTNT 08 开跑前要核的数 [C51]。
- 本线在这块盘上一个字节也没写：133 上的东西都在 `/var/tmp` [C52]。
- **暂时的看法：** 在写的不是 06 中段，它在这块盘上只追加 `run.log` [N01]。
- **第二次读：** 23:19 前后。到时看 06 的三个目录变不变大，结果记下后另报 [N01]。
- 照补充 08：如果写的是别人，记下即可，不去管 [C53]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 5656e0af18949b1495e6f09c34115371eb563885c9cff687e1741e23efd5a856
C02 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 8ed097a2a0d0e16e909c3c1ab6a0f1c8c285105ec469dc59f02c2bea55f85fc8
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 22 | contains "第一步的判法不变：结果全部逐位相同才算过"
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r2.sh | 26395acce2ef12ef4414117a0e78af3cfa25b01b5e2992c5168f75d7355ccdd4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\DIFF_ZERO_LAUNCH_R1_R2.txt | 8bb554a9d6ca73c759c4664a4196c70b23df1c5401c78b1dbaa0f748d5df6351
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PRE_RUN_SHA_20261211.txt | 20 | contains "r1 71232a47 never sent"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 1 | contains "ZERO_RUN_START 2026-12-11T22:48:04+08:00 gpu GPU-d009f623-6933-aef3-659f-46d609b322b8 free_mib 14288"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | regex ^(APPS_BEFORE 2156234, 1018 MiB,own\|APPS_BEFORE 1758885, 7257 MiB,other\|APPS_BEFORE 1759132, 9424 MiB,other\|APPS_AFTER 2156234, 1018 MiB,own\|APPS_AFTER 1758885, 7156 MiB,other\|APPS_AFTER 1759132, 9424 MiB,other)$ | exactly 6
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 7 | contains ""womd_throughput_gpu0.py": "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2", "zero_n2_s07_133.py": "8457db5acce6e4bf2bc462c9af9ced00e10db458081036771d39665fe8779115""
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_01_stdout.txt | 18 | contains ""production_s07.py": "102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0", "womd_throughput_gpu0.py": "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2""
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ref\ZERO_N2_WINDOWS_32.json | 48aab957bea83998df2474baa466f941f53720237af1f33ad866544aff7982aa
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ref\S07_FORMAL_LEDGER_139.jsonl | 3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CHECK_REF_SHARDS_01.txt | 1 | contains "REF_SHARDS_MATCH 32"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""actions": 11603, "all_windows_bitwise_equal": true"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""windows": 32, "windows_pass": 32"
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | regex ^ZERO_N2_WINDOW .*"pass": true | exactly 32
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""rows_differing_total": {"a_type": 0, "i_index": 0, "kept_ids": 0, "o_slot": 0, "probs": 0, "top1": 0, "traj": 0}"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""max_abs_diff_overall": {"probs": 0.0, "traj": 0.0}"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""argmax_probs_flips_total": 0"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""controls_failed_as_required": true"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 40 | contains ""comparator_one_bit": {"must_fail_and_did": true, "row": 465, "rows_differing": {"a_type": 0, "i_index": 0, "kept_ids": 0, "o_slot": 0, "probs": 0, "top1": 0, "traj": 1}"
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | regex ^ZERO_N2_WINDOW \{"argmax_probs_flips": 0, "n_actions": 931, "ordinal": 0, "pass": true, | exactly 1
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 40 | contains ""epsilon_m": 0.01, "max_abs_diff": {"probs": 0.00040084123611450195, "traj": 0.5585384368896484}, "must_fail_and_did": true, "rows_differing": {"a_type": 0, "i_index": 0, "kept_ids": 135, "o_slot": 0, "probs": 931, "top1": 0, "traj": 931}"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 40 | contains ""max_abs_diff": {"probs": 0.00040084123611450195, "traj": 0.5585384368896484}"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 40 | contains ""live_eps_0_01": {"argmax_probs_flips": 0,"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 42 | contains "ZERO_EXIT 0 2026-12-11T22:48:53+08:00"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 41 | contains ""seconds": 47.14721284795087"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 7 | contains ""init_s": 8.622735689976253, "mode": "real""
C29 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_11_zero_result_stdout.txt | regex ^0be9558ee5a95cb8dda6219c705f8783948e4eb74792bf1f217ca72b60ea3c20  zero_n2_01/ZERO_N2_RESULT\.json$ | exactly 1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\ZERO_N2_RESULT.json | 0be9558ee5a95cb8dda6219c705f8783948e4eb74792bf1f217ca72b60ea3c20
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\step1\zero_n2_01.log | 68c31cccaa5b5227d99f1c4431b3118b0aae5c212001434a5950fc93fb9a3b87
C32 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 27 | contains "06 中段的进程退出"
C33 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 28 | contains "第 1 节的两个标记都在"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\WATCH_133_MIDDLE_LOG.txt | 1 | contains "MIDDLE_PIDS=1501879"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\WATCH_133_MIDDLE_LOG.txt | 1 | contains "SEGMENT_PIDS=2156234"
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_launch_133_r2.sh | 55c5991d3d72584a4f1b98bf4c6bb2ad54850719de7b799392cea92d38df9833
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PRE_RUN_SHA_20261211.txt | 23 | contains "r1 dd13edb1 never sent"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | 111 | contains "commit(p/"ARCHIVE_VERIFIED.json",receipt)"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | 115 | contains "commit(out/"MIDDLE_VERIFIED.json""
C39 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | 116 | contains "print("S06_MIDDLE_DONE""
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_10_p5plus_01_stdout.txt | 4 | contains "DF /mnt/p5plus 38194937856"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_10_p5plus_01_stdout.txt | 5 | contains "DU_TOTAL 8723999378 mtr_womd06_certificate_middle_20261210"
C42 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_10_p5plus_01_stdout.txt | regex ^DU_SUB 8723986887 inputs files 4401$ | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_10_p5plus_01_stdout.txt | regex ^NEWER_30MIN_COUNT 1$ | exactly 1
C44 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_10_p5plus_01_stdout.txt | regex ^2026-12-11_22:38 4798 run\.log$ | exactly 1
C45 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | 93 | contains "out=q/"computed""
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_01_stdout.txt | 11 | contains "run_middle.py /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210 /home/thsxw/labdrive_home/mtr_formal/womd_241_202612"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | 132 | contains "s06_133_middle_stage_20261210/computed:"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_01_stdout.txt | 15 | contains "/mnt/p5plus  41832566784"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_05_status_stdout.txt | 22 | contains "/mnt/p5plus  39699222528"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_06_status_stdout.txt | 27 | contains "/mnt/p5plus  39611252736"
C51 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 45 | contains "即 29,016,860,839 B [C17]。这是 DenseTNT 08 开跑前核的一项"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 37 | contains "不写 `/mnt/p5plus`"
C53 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_08_MTR_133_START.md | 38 | contains "写的是别人：记下就行，不必管"
N01 | nocode | 执行方对第一步结果的判定、对 /mnt/p5plus 读数的推算与暂时看法；第二次读的时间安排
```
