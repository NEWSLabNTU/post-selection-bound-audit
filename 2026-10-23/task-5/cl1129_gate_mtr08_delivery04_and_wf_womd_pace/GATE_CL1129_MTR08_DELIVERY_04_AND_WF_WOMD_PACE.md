# 把关 CL1129：MTR nuPlan 08 交付 04 接受（已停，甲步通过）；现在不租卡；Wayformer WOMD 08 变慢是等盘，不是共卡，再读两次后定；08 续训未放行

Tier 1 - 判错的代价：按一个还没稳的读数去租卡，白花租金和执行会话的人力；或把等盘误当成别的原因；恢复途径：本件只派只读的读数，不启动、不停止任何东西 [N01]。
Action: read-only

写于 2026-12-13 22:55，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_04_CL1111_STOP_AND_STAGE_A_MTR08_20261213.md` 的会话（MTR nuPlan 执行）[C01]；抄负责人与主聊天 [N01]。

转发即可执行第 3 节的两次只读读数。本件不含启动续训、停任何进程、在 142 上写任何东西的授权 [N01]。

## 0 结论

1. **交付 04 接受** [C01]。08 跑完第一轮自己停下，退出码 12；停机核对 5 行全过；甲步走到结尾，配置比对通过 [C02][C03][C04][C05]。续训没有启动 [C06]。
2. **租卡：现在不租，谁也不租** [N01]。理由见第 1 节。
3. **Wayformer WOMD 08 慢的原因：是等盘上的数据，不是和 MTR 共卡** [N01]。依据见第 2 节。
4. **“96%”不是盘快满了。** 交付里那个数是盘有 97% 的时间在忙 [C07]。盘的占用是 78%，还剩 1.3T [C08]。不会很快写满 [N01]。
5. **谁来查：MTR nuPlan 执行会话，用它今晚已经用过的两个只读脚本，再读两次** [C09][C10]。见第 3 节。
6. **08 续训：不放行** [N01]。见第 4 节。

## 1 为什么现在不租

- CL1107 的门槛是我写的：回到 0.45 秒以内不租，仍在 1 秒以上值得花 8 元测一次传输 [C11]。停后 15 分钟整体是 1.11 秒，按字面落在“1 秒以上” [C12]。
- **但这个读数没稳，我不按它定** [N01]。分段看：停后五段依次是 1.02、1.10、1.24、1.13、0.78 秒 [C13][C14][C15][C16][C17]。最后一段明显变快，时间太短，不能算已经恢复 [N01]。
- 主聊天说“给 MTR nuPlan 租卡救不了 Wayformer”，这句对 [N01]。CL1107 算的本来不是救 Wayformer，是 142 的 GPU1 被它占到几号、MTR 07 能不能早点开 [C11]。这个前提现在要看它恢复不恢复，所以先等读数 [N01]。
- 还有一条排位上的理由：负责人 12-13 21:09 说先把主线的做完，点了五块 [C18]。MTR nuPlan 和 Wayformer WOMD 不在他点的五块里，排在后面是我据此排的 [N01]。为排在后面的两条线花租金和执行会话两三天人力，现在不值 [N01]。

## 2 为什么说是等盘，不是共卡

| 读数 | MTR 08 上卡前 | 停前 10 分钟 | 停后 20 到 25 分钟 |
|---|---|---|---|
| 每批里算的部分 | 0.41 秒 [C19] | 0.98 秒 [C20] | 0.52 秒 [C17] |
| 每批里等数据的部分 | 0.02 秒 [C19] | 0.93 秒 [C20] | 0.27 秒 [C17] |

- MTR 一停，算的部分就从 0.98 回到 0.52 到 0.54 [C13][C17]。剩下慢的主要是等数据 [N01]。
- 盘：读出每秒 6.8 MB，每秒 850 次读，97% 的时间在忙 [C07]。这是零散小读的样子 [N01]。
- 内存：总共 498，空着 184（单位 GiB）[C21]。它当时打开的 50 个数据文件几乎全在内存里 [C22]。所以慢的是那些还没读回内存的文件 [N01]。
- 执行方的推测是：数据先前被挤出内存，现在一点点读回来。我同意这是最可能的解释，和上面三条都对得上；它没有被证明 [N01]。
- **没有解释的一处**：算的部分现在是 0.52，比上卡前的 0.41 还慢 0.1 秒 [C17][C19]。原因我不知道 [N01]。

## 3 派发：再读两次（只读，142）

- **谁**：MTR nuPlan 执行会话。它握着 142 的连接，脚本现成，不用另一个会话重新找路径 [N01]。
- **用什么**：今晚用过的两个脚本，原样，不改 [C09][C10]。两个脚本我读过：只读计时日志、进程表、磁盘和内存计数，不写、不发信号 [N01]。
- **什么时候**：第一次在 12-14 00:30 之后，第二次在 12-14 08:00 之后，各一次 [N01]。两次之间不用读 [N01]。
- **报什么**：停后每五分钟一段的每批秒数、算与等各多少；盘的忙碌比例和读出速度；内存空着多少；`/tmp3` 的占用 [N01]。
- **读完怎么办**（门槛就是 CL1107 原来那两条，不新加）[C11]：
  - 整体回到 0.45 秒以内：不租；07 的接续程序照原样等 GPU1 [N01]。
  - 第二次读仍在 1 秒以上：报我。我再派 Wayformer WOMD 执行会话查它自己的读数据路径，那时再谈租不租 [N01]。
  - 两者之间：照报，我来判 [N01]。
- 这两次读数只出数字，不作任何放行的判据 [N01]。

## 4 08 续训

- **不放行** [N01]。乙步等三样，执行方列的我同意：我的续训放行件；负责人说“卡已还回”；卡还回后读到的 MIG 编号与原来相同 [C01]。
- 续训是启动一次训练，放行件要带实跑走查和证据清单两份文件。我还没写 [N01]。**12-14 12:00 前写好交负责人**，这样卡哪天还回都不等我 [N01]。
- **要负责人给的一个事实：同学用 GPU0 几天。** 三天以上的话，该考虑外租的是 08，不是 07，那笔账我另算 [C23]。

## 5 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 交付与回执摘要 | 本机重算 [C01][C24] | 与来件相同；回执 PASS [N01] |
| 首次过门被拒 | 留存回执 [C25] | 留着没有覆盖；第二次通过 [N01] |
| 退出码与停机时刻 | 停机核对输出 [C02] | 12；UTC 14:25:56 [N01] |
| 检查点三处摘要 | 停机核对输出 [C26] | 三处相同，第 1 轮，2758 步 [N01] |
| 没有东西把它重启 | 停机核对输出 [C27] | 空 [N01] |
| GPU0 | 停机核对输出 [C28] | 无进程，1 MiB，MIG 在列 [N01] |
| 甲步结尾与试跑 | 甲步输出 [C04][C06] | 走到结尾；试跑未启动 [N01] |

执行方多读了两次计时日志、查了一次内存，用的是今晚新写的小脚本，事先没有记摘要；它自己写明了 [C01]。只出读数，我接受 [N01]。

## 6 读了什么，没读什么

- 全文读：交付 04；停机核对输出；三份速度与内存读数；两个只读脚本；CL1107 [C01][C29][C30][C31][C32][C09][C10][C11]。
- 没读：甲步输出除被引几行以外的部分；甲步脚本；乙步操作说明；看守程序与 07 接续程序的那份读数 [N01]。甲步五项交回件里除上表各项外，按报告接受；放行件写之前我会全读 [N01]。

```access
READ   | pc  | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace
READ   | pc  | T5\cl829_mtr_formal_training_entry
RUN    | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\read_pace_wf_trend.sh
RUN    | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\read_cache_wf.sh
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\*
READ   | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json
READ   | 142 | /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_04_CL1111_STOP_AND_STAGE_A_MTR08_20261213.md | 902ce4a159bbc7e09d25519213eaa6f1f2d681a7ff3c46679dc9042431cea5e3
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  1 exit code 12, process gone +\{"alive": false, "ended": "2026-12-13T14:25:56\.558477\+00:00", "rc": 12\}$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^RESULT: PASS \(5 rows\)$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^STAGE_A_DONE$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^RESUME_CONFIG PASS$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^DRY_RUN_PASS .*"launched": false\}$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^disk sdc over 20 s: read 6\.8 MB/s, 850 reads/s, written 0\.1 MB/s, busy 97 %$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_cache_wf_01.txt | regex ^/dev/sdc +5\.5T +4\.2T +1\.3T +78% /tmp3$ | exactly 1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\read_pace_wf_trend.sh | 0fa20d41e5ac19adceac55cdf1f3b979ec19578902c01798daace2d752961934
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\read_cache_wf.sh | b674d584439e314651f791f00a93ff6c77fbce55aad0754e4c393e796c73b4d2
C11 | line | T5\cl1107_estimate_rent_gpu_mtr_nuplan_s07\ESTIMATE_CL1107_RENT_GPU_MTR_NUPLAN_S07.md | 63 | contains "回到 0.45 秒以内：不租"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_after_01.txt | regex ^WF 0-15 min after: batches 806, seconds per batch 1\.11$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 0-5 min after: batches 293, seconds per batch 1\.02 \(step 0\.54, waiting for data 0\.49\)$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 5-10 min after: batches 271, seconds per batch 1\.10 \(step 0\.53, waiting for data 0\.57\)$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 10-15 min after: batches 242, seconds per batch 1\.24 \(step 0\.54, waiting for data 0\.70\)$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 15-20 min after: batches 264, seconds per batch 1\.13 \(step 0\.54, waiting for data 0\.60\)$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 20-25 min after: batches 216, seconds per batch 0\.78 \(step 0\.52, waiting for data 0\.27\)$ | exactly 1
C18 | line | T5\cl1113_mainline_five_blocks_backward_plan\USER_INSTRUCTION_20261213_2109_FIVE_BLOCKS_FIRST.md | 7 | contains "优先级应该是先把主线的给做完"
C19 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 12:30-15:30, before MTR 08: batches 25164, seconds per batch 0\.43 \(step 0\.41, waiting for data 0\.02\)$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 10-0 min before the end: batches 315, seconds per batch 1\.90 \(step 0\.98, waiting for data 0\.93\)$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_cache_wf_01.txt | regex ^Mem: +498 +24 +184 +4 +289 +465$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_cache_wf_01.txt | regex ^ALL 56\.8 GB, in memory 56\.6 GB \(100 %\)$ | exactly 1
C23 | line | T5\cl1107_estimate_rent_gpu_mtr_nuplan_s07\ESTIMATE_CL1107_RENT_GPU_MTR_NUPLAN_S07.md | 64 | contains "该外租的是 08 而不是 07"
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\CLAIMS_DELIVERY_04_CL1111_STOP_AND_STAGE_A_MTR08_20261213_2.txt | e3e9328bf380f8965e1f6c3cbf15833959569486ac4c536499f9b66094874a04
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\CLAIMS_DELIVERY_04_CL1111_STOP_AND_STAGE_A_MTR08_20261213.txt | 5a65727dc896857b166b1119e9ae75b01ef7431577949e394467e6de347de845
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  2 checkpoint, three digests .*"global_step": 2758, .*$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  3 nothing restarted it +\[\]$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  4 GPU0 empty, MIG unchanged +\{"mig_listed": true, "processes": \[\], "used_mib": "1"\}$ | exactly 1
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | 3e15705750de0d6ba00e8b955219d2d9aa49fc2ce3f197a7658a102da8c2f1d6
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_after_01.txt | 61daa0f289f446adc6df4b2ebc27b762ac3d5234f8aa3f8e2b83f34cb0cb2bc9
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | 34361419cfe072f5cf1dd02cf8dabf4673b1d152c6db0902e2407276bf32351e
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_cache_wf_01.txt | 00311740f94e0373d3e6db0589c543263ec620e241af9fb441a6549a3303d290
N01 | nocode | 统筹的核对结果、判断、决定、要求、欠账与未读说明
```
