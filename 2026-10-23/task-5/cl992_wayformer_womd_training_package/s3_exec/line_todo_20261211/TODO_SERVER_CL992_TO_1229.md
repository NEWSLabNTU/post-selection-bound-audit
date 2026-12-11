# CL992 Wayformer WOMD: server work left on this line until 12-29, and seed training state

Tier 1 - if this is wrong the coordinator plans cards, transfers or signatures on a wrong date or misses a step; recovered by: rereading the stored status outputs and recomputing from them; nothing here starts, stops or changes a run [C01].
Action: read-only [C02][C03][C04]

Written 2026-12-11 15:12, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（6）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05].
How this list was made: two read-only SSH calls on 142 (#2608 15:07:48, #2609 15:08:07: lineage tails, checkpoint file times, GPU process list, waiter events) [C06][C07]; local files of this line. No card was used, no truth or sealed file was opened, 241 was not contacted.
Estimate kinds: **measured** (a stored output of this line), **inferred** (computed from measured values with a stated assumption), **guessed** (no basis on this line beyond a comparable), **cannot estimate** (what is missing is named).

## 1 Seed training state (read 12-11 15:07:48 on 142)

| seed | device | state | last checkpoint | estimated end (inferred) |
|---|---|---|---|---|
| 06 (20261006) | 142 GPU1, whole card, PID 1359 [C08] | training, epoch 132 batch 1469 of 3801, 131 of 150 epochs done [C09] | epoch 131 at 12-11 14:56 [C10] | 12-11 23:44 to 12-12 02:25; middle 12-11 23:58 to 12-12 00:09 [C11] |
| 07 (20261007) | 142 GPU0 MIG instance, PID 1798374 [C08] | training, epoch 53 batch 675, 52 of 150 done [C12] | epoch 52 at 12-11 15:02 [C13] | 12-13 13:01 to 12-14 02:37; middle 12-13 15:00 to 16:08 [C14] |
| 08 (20261008) | 142 GPU1 after 06 | not started; no lineage on 142 [C15]; the CL1008 waiter (armed 14:46:30) is in W1, last P1 call 15:07:35 returned WAIT 131 [C16] | none | 12-14 23:35 to 12-15 03:40, plus any side-A time and read-check time beyond 10 min (see below) |

Basis of the end estimates: checkpoint file modification times; steps per epoch 3801 (global_step = epoch x 3801 in the lineage) and 150 epochs [C17]. Per-epoch seconds over the last 24 epochs: 06 from 1639 to 2176, mean of epochs 2-131 1712; 07 from 1640 to 2189, mean of epochs 2-52 1804 [C18][C19]. Each range runs from the last-5-epoch pace to the slowest single epoch of the last 24, applied to every remaining epoch. The slow epochs (06 117-124, 07 38-45) fall in the same clock hours on both seeds [C07], so a host-wide cause is likely; that cause is not established.
08: start = 06 end + W2 (at least 180 s; if side A's `launch_a1` appears, until its `t_release_unix`, which follows a GPU stage with a 2670 s timeout [C20]) + read check (07's took more than 600 s: #2558 timed out at 600 s; upper end not measured [C21]) + launch. First epoch including start-up on 06 was 48 min (submitted 00:20:08 [C22], checkpoint 1 at 01:08:21 [C23]) against a steady 28-29 min. 150 epochs at 06's mean 1712 s = 71 h 20 min; at 1744 s (06 last 10) = 72 h 40 min. Lower end 12-11 23:44 + about 33 min (3 min W2, 10 min read check, 20 min extra start-up as on 06) + 71 h 20 min = 12-14 23:37; upper end 12-12 02:25 + about 33 min + 72 h 40 min = 12-15 03:38, without side A and without a read check over 10 min. 06's pace was measured while 07 shared the host (07 from 12-10 13:29 [C24]); whether 08 runs faster after 07 ends is uncertain.

## 2 Server work until 12-29

Columns: what; where (host, card); precondition; time and basis; truth read; owner signature.

| # | what | where | precondition | time and basis | truth | signature |
|---|---|---|---|---|---|---|
| 1 | Morning read-back of the 08 waiter: events, stop/abandon record, /proc, GPU1, 08 status | 142, no card | none; once on 12-12 morning, as agreed [C25] | seconds per call; measured: the D01 read-back #2601 printed 14:15:14 as its first and its last clock line [C26] | no | no (agreed) |
| 2 | Waiter W1-W6, unattended: 06 P1 terminal check every 30 s, W2, 08 read check, 08 launch, one 08 status read | 142; W1-W3 no card (whether the read check opens CUDA on GPU1 is uncertain); W4 starts 08 on GPU1 | 06 run_end with P1_TERMINAL_CKPT_VERIFIED; GPU1 free; deadline 12-13 00:00 [C27] | W1 until 06 ends (section 1); W2 3 min to about 45 min+ (inferred from the 180 s window and side A's 2670 s timeout); W3 more than 10 min (measured lower bound on 07), upper end cannot estimate | no | already given: owner pre-signed 13:41 and the coordinator forwarded the release [C28] |
| 3 | Status reads of 06/07/08 during training (read-only, no signals) | 142, no card | none | seconds per read (measured, #2608) [C06]; how often is not set: coordinator to say | no | no |
| 4 | P1 per seed: terminal checkpoint check + training receipt + checkpoint archive | 142 (archive destination not set), no card | that seed's run_end_record [C43]; 06 about 12-12 00:00, 07 about 12-13 afternoon, 08 about 12-15 | check: seconds (measured: the waiter's first 06 P1 call and its return both at 14:46:30 [C42]); archive: cannot estimate, the archive method is left to a dispatch [C29]. The P1 script exists for 06 only (hard-bound to the 06 root [C30]); 07 and 08 need their own copies [N01] | no | archive dispatch needed; signature uncertain |
| 5 | P2 (module item 1): per-record ego native error and displacement on the training side, privately sealed; counts, distribution and SHA handed over [C31] | 142; whether it needs a card is uncertain (it implies a forward pass over training records) | P1 of that seed | cannot estimate: no WOMD forward timing for this model [C31] | training-side future frames are training data, not evaluation truth [C32]; sealing makes it a sealed artifact | yes, uncertain which form (no dispatch located) |
| 6 | P4: port the analysis code to Wayformer WOMD, stand-in tests | 241 (and PC) | none | cannot estimate [C33] | no | no (unless a dispatch says so) |
| 7 | P5: build the Wayformer evaluation inputs (32 slots) from the 20 locked validation shards | 241 CPU and disk | dispatch and release; can run during training [C33] | cannot estimate: no 241 disk reading for this line, no timing record of the AutoBot evaluation cache [C33]. The shard list and digest were checked on 241 on 12-10 (metadata only) [C34] | the registration forbids reading evaluation futures before all three seeds finish [C35]; whether the build touches future frames is uncertain, so it needs a ruling before it starts | yes (dispatch and release) |
| 8 | P6 per seed: terminal checkpoint, config and code 142 -> PC -> 241, digests on both ends | 142, PC, 241; no card | P1 of that seed [C36] | 142 to PC guessed from CL463 PC-to-142 rates 9.3-21.9 MiB/s: about 8-19 s for one 182,661,120 B checkpoint [C37][C38]; PC to 241 not measured | no | yes: the sole approved terminal artifact, release per seed [C36] |
| 9 | P7 (module item 3): producer and positive-amplitude sealing, 30 sets for three seeds | 241, one card (which card is not decided; 12-10 GPU0 shared, GPU1 running MTR 08 [C39]) | P5, P6; a free 241 card; separate release | cannot estimate: forward cost of this model on WOMD not measured, 241 card availability unknown, producer not located [C33][C39] | no evaluation truth; outputs are sealed | yes |
| 10 | P9 (module item 5): one truth read per seed and the joint computation | 241 | P8 (final freeze, cross-family review, push, on the PC), all three seeds trained, receipts complete [C40] | cannot estimate [C40]. With 08 ending about 12-15 and P5/P7 not scheduled, whether this falls before 12-29 is uncertain | **yes** | **yes** |
| 11 | P10: publish and open the permitted results | 241 | P9 | cannot estimate; only the opening step has an AutoBot comparable (16 min) [C41] | reads published results | yes |

Not on a server and so not listed as rows: P3 (scientific freeze, PC) and P8 (final freeze, PC) [C33][C40].

## 3 Points the coordinator may want to settle

- Rows 4 and 8: the 07 and 08 P1 scripts and the archive destination; 07 ends around 12-13 afternoon.
- Row 7: whether P5 reads future frames of the validation shards; if it does, it cannot run before 08 ends (about 12-15).
- Row 9: no 241 card is assigned; this is the step most likely to push P9 past 12-29.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_line_status_142.sh | 2 | contains "(read-only)"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_line_status_142.sh | 2d6af51a85e826db93a4a3f20cf5c09e74e532f7ac606f58df13487f2320b27d
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_ckpt_times_142.sh | 22e414eaf62be98e333fdd668f19623eb260b472ae6a8dddfbfd35448f5e5bf1
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\tools\epoch_pace_cl992.py | 048ef279bad638bade5c7c0ccb7082436586334aee4c696b30ab34ecbce4f9d0
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 1 | contains "2026-12-11T15:07:48+08:00"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2609_stdout.txt | 1 | contains "2026-12-11T15:08:07+08:00"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 5 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 1359, 33060 MiB"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 7 | contains "epoch 132 batch 1469 global 499401"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 1 | contains "SEED 06 last_ck_epoch 131 at 12-11 14:56 remaining_epochs 19"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 6 | contains "end at max pace: 12-12 02:25"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 14 | contains "epoch 53 batch 675 global 198328"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 8 | contains "SEED 07 last_ck_epoch 52 at 12-11 15:02 remaining_epochs 98"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 13 | contains "end at max pace: 12-14 02:37"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 31 | contains "LINEAGE_ABSENT /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 35 | contains ""tail": "WAIT_FINAL_RECEIPT 131\n", "time": "2026-12-11T15:07:35+08:00""
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 16 | contains ""epoch": 131, "global_step": 497931"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 2 | contains "per-epoch s: mean(2..131) 1712, last10 1744, last5 1665, min 1639, max 2176 over last 24"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\EPOCH_PACE_CL992_20261211.txt | 9 | contains "per-epoch s: mean(2..52) 1804, last10 1762, last5 1689, min 1640, max 2189 over last 24"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 138 | contains "t_release_unix"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\DIFF_WAYFORMER_WOMD_S08_VS_S07_20261211.md | 62 | contains "#2558 ended `timeout` while 142 kept loading"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\RECORD_CL992_FORMAL_S06_SUBMISSION.md | 9 | contains "142 submission #2498: 00:20:08 Taipei"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2609_stdout.txt | 5 | contains "1796749701 2026-12-09 01:08:21"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2609_stdout.txt | 36 | contains "1796880547 2026-12-10 13:29:07"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\MESSAGE_2026-12-11_SCIENCE6_CL1008_R2_RELEASE.txt | 5 | contains "明早只读跑回读脚本交回"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2601_stdout.txt | 1 | contains "2026-12-11T14:15:14+08:00"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 18 | contains "DEADLINE_DEFAULT = datetime.datetime(2026, 12, 12, 16, 0, 0, tzinfo=datetime.timezone.utc).timestamp()"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\MESSAGE_2026-12-11_SCIENCE6_CL1008_R2_RELEASE.txt | 2 | contains "负责人转发本条即放行挂起"
C29 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 76 | contains "估不了：归档方式由派发定"
C30 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 7 | contains "/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1"
C31 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 77 | contains "估不了：本模型在 WOMD 上没有先例"
C32 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 28 | contains "训练分片的未来帧属训练数据"
C33 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 80 | contains "估不了：241 盘没有读数，AutoBot 评估缓存的耗时记录没有找到"
C34 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 9 | contains "241 SSH #6725"
C35 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 117 | contains "任何评估窗口的未来真值在三颗种子全部训练结束前不读"
C36 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 10 | contains "Sole approved 06 terminal artifact"
C37 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 39 | contains "CL463 本机到 142 两次实测 9.3 与 21.9 MiB/s"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 10 | contains ""allocated_bytes": 182661120"
C39 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 11 | contains "GPU0 had other users and about 18.6 GB free, GPU1 running MTR 08"
C40 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 84 | contains "P8；三颗全部完训、回执齐"
C41 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 85 | contains "打开读数的派发 12:42 发出"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2606_stdout.txt | 11 | contains ""rc": 0, "step": "W1", "tail": "WAIT_FINAL_RECEIPT 130\n", "time": "2026-12-11T14:46:30+08:00""
C43 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 8 | contains "DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh follows existing RUN_LINEAGE and run_end_record"
N01 | nocode | absence, not a code property: listings of the line folder and of s3_exec\dot_cl992_t1_20261208 on 12-11 show a P1 read script for seed 06 only
```
