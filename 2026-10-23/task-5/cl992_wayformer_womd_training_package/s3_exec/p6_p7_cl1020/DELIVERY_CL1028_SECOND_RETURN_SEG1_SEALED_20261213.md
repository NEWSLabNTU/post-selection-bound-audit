# CL1028 second return: seed 06's segment 1 is sealed, the later chain runs [C01]

Tier 0 - if this is wrong a number in the record is wrong; recovered by: the sealed files on 241 and the saved consoles.
Action: none

Written 2026-12-13 10:42, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1028 r2 section 5 item 2 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Segment 1 ran once and is sealed; status completed [C02]. The hand-over formed the threshold, made the release file and started the chain of 12 segments without anyone [C03][C04]. At the reading of 10:39 three of the 12 were sealed, the zero gates among them, and the fourth was running [C05].

Nothing here needs a ruling [N01].

**For your gate of CL1055:** both of its scripts are for seed 06's segment 1 and seed 06's ledger. Both are sealed now [C02][C28], so neither script has anything left to do, and I ask for no release of them [N01]. I will not send them.

## 1 What section 5 item 2 asks for

| Item | Value |
|---|---|
| The fit | ended 03:20:13, returncode 0 [C06] |
| Gap from the fit's end to the launch | 27 s [C07] |
| Card at launch, as the waiter saw it | 24,397 MiB free, two processes of another user, none of ours [C08] |
| Pass 1, batch 128 | 25.2 s, 232.5 rows per second [C09] |
| Pass 2, the same batches again | 22.5 s, 260.4 rows per second [C10] |
| Pass 3, one window per batch | 178.6 s, 32.8 rows per second [C11] |
| Launch to seal | 234 s [C12] |
| peak_allocated_bytes | 22,905,305,088, which is 21,844.2 MiB [C13] |
| peak_reserved_bytes | 23,093,837,824, which is 22,024.0 MiB [C14] |
| Threshold formed by the hand-over | 22,944 MiB [C15] |
| Digest of RELEASE_P7_S06_LATER.json | 31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f [C16][C48] |
| ALLOCATOR line of arm_console.txt | `ALLOCATOR PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` [C17] |
| Seal to launch of the later chain | 33 s [C18] |

One row is one window here; 5,858 windows per pass. A pass time is that of the forward loop only.

**Repeat checks in the header.** The same batches again gave identical trajectories [C19]. One window per batch differs by at most 3.62e-5 m in the first 30 steps, with no change of Top-1 [C20][C21].

**The threshold.** 22,024 + 652 + 256 is 22,932; release CL1020-32 then rounds up to a multiple of 16, which gives 22,944 [C22][C23]. The recomputation agrees with the record [C24]. My first recomputation left out the rounding and said DIFFERENT; that was a fault of my script, the earlier version is kept [C25].

**Memory was close.** While segment 1 ran, the lowest free reading was 174 MiB, when the other user had grown from 7,718 to 9,266 MiB [C26][C27]. Our process stood at 22,670 MiB or less [C26]. It did not fail. This is the case CL1055 was prepared for. It does not cover the positive sets still to come and seed 07's two main segments [N02]: a failure for lack of memory there stops, and I report it. A re-arm for seed 07's two segments could be made from the same program; I make it if you want it [N01].

## 2 The later chain so far (release section 5 items 3 and 5)

| Segment | Start to end, 12-13 | Result |
|---|---|---|
| 0 action ledger | 03:25:07 to 05:09:23 | sealed [C28] |
| 1 zero gates | 05:09:39 to 08:24:14 | sealed [C29]; gate R over 2,996,460 rows: largest difference 1.53e-5 m in the 30 judged steps [C30], no Top-1 change [C31] |
| 2 N1, amplitude 0 | 09:19:43 to 10:07:20 | sealed [C32]; 1,058 rows per second [C33] |
| 3 N1b, amplitude 0 | since 10:07:35 | running at 10:39 [C05] |

- **Allocator in a later segment** (item 3): read from the process of segment 0, `expandable_segments:True` [C34].
- **Between segments 1 and 2** the chain waited 55 minutes, because another user's work kept the free memory under the threshold [C35][C47]. That is the released rule.
- **Time.** A positive set took 48 minutes [C32]. Nine were still to be sealed at 10:39; at that speed that is a little over 7 hours of card time, without waits and without the pause for seed 07 [N03].
- **Disk.** 332 GB free [C36]. The ledger takes 23.2 GB [C37], a positive set 4.8 GB [C38].

## 3 How the chain is watched

- The PC restarted by itself at about 03:29 [N04]. The chain on 241 was not touched by it: it runs in tmux. My 30-minute reading from the PC stopped, so there is no reading of mine between 03:28 and 10:39; the times above are from the waiter's own events.
- The reading now runs on 241 itself, in tmux session `wfobs_s06_later` [C39]: one reading every 30 minutes and within a minute of each new event, into `observer_s06_later_a01/readings.log` under the task folder. It starts nothing on the card and sends no signal. The PC fetches the log.

## 4 Next

Seed 07's training should end at about 13:38 [N05]. Then P1, P6, the checks of release CL1058 r4 section 2, and its three steps if all four conditions hold. Any stop or failure I report at once.

## 5 Where the raw text is

- `records\OBSERVE_SEG1X_console_LF.txt` [C40]: console of ssh_log #7254 from line 94 on, with the waiter's events, HEADER.json, arm_console.txt and the release file. This is a copy with plain line ends of `OBSERVE_SEG1X_console.txt`; the text is the same.
- `records\READ_AFTER_SEG1X_241.txt` [C41]: #7256. `records\READING1_LATER_S06_241_LF.txt` [C42]: #7257. `records\READ_LATER_S06_AFTER_REBOOT.txt` [C43]: #7258. `records\START_CHAIN_RECORDER_241.txt` [C44]: #7259.
- The script of the numbers is `scripts\seg1_numbers.py` [C45], its output `records\SEG1_NUMBERS.txt` [C46].

```claims
C01 | sha | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 6786557508614f863abb8ef2e08b111941dd615422565868c72c25f20bbb7b8f
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 197 | contains "2026-12-13T03:24:34"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 282 | contains ""min_free_mib": 22944"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 646 | contains ""kind": "launch""
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 15 | contains "SEALED_COUNT 3"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 33 | contains ""returncode": 0"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 6 | contains "27 s"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 100 | contains ""free_mib": 24397, "ours": []"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 1 | contains "seconds 25.2 windows_per_second 232.5"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 2 | contains "seconds 22.5 windows_per_second 260.4"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 3 | contains "seconds 178.6 windows_per_second 32.8"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 7 | contains "234 s"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 4 | contains "22905305088 MiB 21844.2"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 5 | contains "23093837824 MiB 22024.0"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 282 | contains ""min_free_mib": 22944"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 36 | contains "31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 78 | contains "ALLOCATOR PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 8 | contains "33 s"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 235 | contains "true"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 228 | contains "3.62396240234375e-05"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 229 | contains "0"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 11 | contains "22932, up to a multiple of 16 22944"
C23 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 40 | contains "向上取整到 16 的倍数"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 12 | contains "22944 recorded 22944 equal"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\superseded\seg1_numbers_v2\SEG1_NUMBERS.txt | 11 | contains "DIFFERENT"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 9 | contains "lowest free 174 MiB highest of ours 22670 MiB"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 10 | contains "7718 MiB highest 9266 MiB"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 9 | contains ""sealed": true, "segment": "actions", "time": "2026-12-13T05:09:23"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 11 | contains ""sealed": true, "segment": "zero_gates", "time": "2026-12-13T08:24:14"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 61 | contains "1.52587890625e-05"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 64 | contains "0"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 13 | contains ""time": "2026-12-13T10:07:20+08:00", "wall_seconds": 2856.7"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 179 | contains "1058.25"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READING1_LATER_S06_241_LF.txt | 8 | contains "expandable_segments:True"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 12 | contains "2026-12-13T09:19:43"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 12 | contains "332216782848"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 19 | contains "23243599872"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 20 | contains "4844032000"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 14 | contains "wfobs_s06_later"
C40 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | c559364f4a6e743930437777fb3265dfe203b8f321d854215c14d68dd6b393ea
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 62812f70404848073651de6e3de671bd3c1ebba9e77659dbd4ecd9ec5c14305d
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READING1_LATER_S06_241_LF.txt | 75b77c56e0241debcd6e90c2ddc674f44a7c536900adf8d2a96a233d6ad0c4cc
C43 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 73da8bd432a2d4693b9fe4c89bea57204528ef300eb7c4d31b0203f7006e0dc1
C44 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8
C45 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\seg1_numbers.py | c2422ba3fd99598487957b8a6a3e7f1feb684897d4c775b502ac6a093d9b0eaf
C46 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 0cd62d60d6fff4298b50b18aca721423c51efdf54eb30128a8e9044be8d0cb54
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 249 | contains ""free_mib": 19795, "ours": 0, "release": "ok", "result": "wait""
C48 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RELEASE_P7_S06_LATER_from_241.json | 31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f
N01 | nocode | my statement at writing
N02 | nocode | scope of my own CL1055 delivery, its section on what is not covered
N03 | nocode | 9 times 2856.7 s; the fourth segment was already part done
N04 | nocode | told to me by the coordinator session at 10:39; the last line of my own observer is from 03:28
N05 | nocode | estimate from the earlier checkpoint times on 142, not read again today
```
