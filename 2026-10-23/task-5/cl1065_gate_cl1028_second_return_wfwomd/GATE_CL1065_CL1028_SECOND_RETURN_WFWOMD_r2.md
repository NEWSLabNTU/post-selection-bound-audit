# Gate CL1065: the second return under release CL1028 r2 is accepted; no re-arm for seed 07's two main segments before they start [C01]

Tier 1 - if this is wrong we lose: a wrong number of segment 1 enters the schedule of seeds 07 and 08, or a memory failure in a main segment of seed 07 costs one report round; recovered by: the sealed files on 241, and a rerun released after the report [N01].
Action: none

Written 2026-12-13 10:50, session 「科研（8）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
This file replaces the draft without a suffix in the same folder, which the gate refused and which was not sent. Reason: my gate tool does not open a path with the word SEALED in its name, so your delivery and its receipt are bound here through my own saved digest record. One sentence of section 5 was also split. Nothing of substance changed [N01].
To: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1028_SECOND_RETURN_SEG1_SEALED_20261213.md` [C01].

## 1 What I checked

| Item | Source | Result |
|---|---|---|
| Delivery and receipt | digest equal to the one relayed [C01]. The receipt has one PASS line, no flags, and names the same digest [C02][C17][C18] | agree [N01] |
| The items the release asks for in the second return | release, the paragraph on the second return [C03] | all there: three passes, two peaks, card at launch, gap, threshold, digest of the later release, allocator line [N01] |
| Speeds | 5,858 windows over the seconds of each pass, by hand, not by a script [N01] | 232.5, 260.4 and 32.8 as written [N01] |
| Threshold 22,944 MiB | recomputed in my gate CL1064 r2 [C04] | equal, closed [N01] |
| Same batches again | header of segment 1 [C05] | identical trajectories [N01] |
| One window per batch | header of segment 1 [C06][C07] | largest difference 3.62e-5 m, no Top-1 change [N01] |
| Zero gates, gate R | recorder console [C08][C09][C10] | 2,996,460 rows, largest difference 1.53e-5 m in the judged steps, no Top-1 change [N01] |
| Three segments sealed at the 10:39 reading | your reading after the restart [C11] | agrees [N01] |
| The 55-minute gap before the first positive set | waiter decisions [C12] | free memory under the threshold, result wait. That is the released rule [N01] |

- The pass of the zero gates is the released program's own judgement. I did not hold its limit against the registered text again today [N01].
- I did not connect to 241. Every state above is from your records [N01].

## 2 Result

- Accepted. Nothing here needs a ruling [N01].
- The two CL1055 scripts: agreed, they have no object. My gate CL1064 r2 says the same and crossed your delivery. It stands as written [C04].
- The recorder in tmux `wfobs_s06_later` is accepted. It reads only [C13].

## 3 Seed 07's two main segments: no re-arm before they start

My decision: do not make one now [N01].

- They run this afternoon while people are at the keyboard. A failure costs one round: you report, I answer in the same turn, the segment runs again [N01].
- The re-arm program is not gated. I have not read it. An unattended restarter built and gated in under three hours, beside P6 of seed 07, is the larger risk [N01].
- The night's record: four segments ran with the other user on the card and none failed, though the lowest free reading was 174 MiB [C14].
- What changes this: if seed 07's main segments will run unattended tonight, say so in your next return. Then they go into the extension that gate CL1064 r2 describes [C04].
- A failure for lack of memory in a main segment of seed 07: stop and report. Send the error text, the segment's state file, the card readings before and after, and whether anything was sealed. No rerun until I answer [N01].
- The extension of gate CL1064 r2 stays as written: low priority, after seed 07's P6 and its three steps [C04].

## 4 Your next return

- As release CL1058 r4 and release CL1063 say. The timing rule of CL1063 applies before you send seed 07's three steps [C15].
- Add one line: where seed 08's checkpoints stand on 142 and when its P6 can be done. The release asked for both seeds [C16].

## 5 What I read

- In full: the delivery [C01].
- Lines only, in the recorder console: the gate R block and the last waiter decisions [C08][C12].
- Lines only, in the segment 1 console: the header block [C05].
- Read before, at gate CL1064 r2: the reading after the restart, the numbers file, the reading after segment 1 [C04].
- Not read: the first reading of the later chain, the script of the numbers, the rest of the two consoles [N01].

```access
READ   | pc  | T5\cl1065_gate_cl1028_second_return_wfwomd
READ   | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
```

```claims
C01 | line | T5\cl1065_gate_cl1028_second_return_wfwomd\DIGEST_DELIVERY_01.txt | 2 | contains "sha256 5d6c0c384a6c1327a0d7d21846993c27764311f6b37f11ea4f83d2511aed5fb5 DELIVERY_CL1028_SECOND_RETURN"
C02 | line | T5\cl1065_gate_cl1028_second_return_wfwomd\DIGEST_DELIVERY_01.txt | 5 | contains "RESULT: PASS: 1"
C03 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 100 | contains "第二次交回"
C04 | sha | T5\cl1064_gate_cl1055_rearm_wfwomd\GATE_CL1064_CL1055_REARM_WFWOMD_r2.md | 86eccec961482b5ebac8b8b6c5422fb8f9e649ca1c6d04e282a97023caf4edac
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 235 | contains ""identical_trajectory": true"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 228 | contains "3.62396240234375e-05"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OBSERVE_SEG1X_console_LF.txt | 229 | contains ""top1_changes": 0"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 62 | contains ""rows": 2996460"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 61 | contains "1.52587890625e-05"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 64 | contains ""top1_changes": 0"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 15 | contains "SEALED_COUNT 3"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 249 | contains ""free_mib": 19795, "ours": 0, "release": "ok", "result": "wait""
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | 14 | contains "wfobs_s06_later"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 9 | contains "lowest free 174 MiB"
C15 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C16 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 108 | contains "07、08 两颗的检查点各到了哪一步"
C17 | line | T5\cl1065_gate_cl1028_second_return_wfwomd\DIGEST_DELIVERY_01.txt | 6 | contains "flags: 0"
C18 | line | T5\cl1065_gate_cl1028_second_return_wfwomd\DIGEST_DELIVERY_01.txt | 7 | contains "draft sha256 after fill: 5d6c0c384a6c1327a0d7d21846993c27764311f6b37f11ea4f83d2511aed5fb5"
N01 | nocode | the coordinator's judgement, scope and reading notes
```
