# CL722 Supplement 08 relay release discrepancy and replacement candidate

Tier 2 - the released byte stream could exceed the signed 12 MiB/s limit, or stop when the third seed finishes normally. The old 142 prefix is preserved and the replacement is staged locally for review.
Action: none

## 1 Live readback and disposition

- The two dispatch digests and receipts match [C01][C02]. On 142 at 11:06 Taipei time, batches 0001–0008 had completion receipts, batch 0009 retained 22 chunk receipts, and `/tmp3` had 3,300,547,637,248 B available. The third seed was active under PID 1040823 on GPU1. [C07]
- The released PC controller sets `LIMIT = 16 * 2**20` and starts each batch at that value [C03][C04]. Supplement 08 sets 12 MiB/s [C01]. The old receiver calls the active-only Wayformer guard and writes successful ranges into the existing data filename [C05][C06]. The new instructions require support for normal completion and fresh continuation filenames [C01]. The relay is held at step 0 for a matching executable release. [C01][C02][C07]

## 2 Candidate for replacement binding

The three pinned artifacts are in `records/supp08_09_20261201`. The Windows controller reuses the prior pinned SSH and source-certificate route, starts at 12 MiB/s, records Wayformer windows, and verifies source and still-retained destination ranges before resuming. The 142 receiver recognizes the same owned active trainer or the daemon's normal-finish record. It uses separate new attempt files and then assembles and reads back each complete payload. The restart keeps the old batch 0009 and previously landed batches 0001–0008. The old prefix's successful ranges enter assembly after the source and receiver SHA-256 comparison. The extra assembly pass is part of the new transfer cost. [C08][C09][C10][C11][C12]

| Artifact | SHA-256 |
| --- | --- |
| `relay_pc_08_candidate.py` | `0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b` [C08] |
| `relay_receipt_142_candidate.py` | `bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d` [C09] |
| `stage_relay_receiver_142_candidate.sh` | `5fb42fa70a3f8d2692fa96f14cb2590b97ece33b4a566876ed2a34524c9feeb6` [C10] |

The local synthetic rehearsal covered 12 MiB/s initialization, the +10% reduction and floor, healthy versus interrupted trainer state, a short-stream retry under a new name, retained old bytes, and the final three-file verification. The first rehearsal exposed Windows path serialization in the toy receipt. The candidate serializes relative names with POSIX separators and the corrected rehearsal passed. Production prefix comparison and candidate deployment are pending the replacement binding. [C08][C09][C11]

The owner-mounted WOMD route proceeds independently. Its small file write/read test passed, and the transfer's quiet-slot guard uses the separate 241 process readback. [C13][C14]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | a897290b63bb8bd45f73c404bcf084ca24bc905ccb4fa913c4ca94b87f83476d
C02 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
C03 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | 24 | contains "LIMIT = 16 * 2**20"
C04 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | 132 | contains "cap = LIMIT"
C05 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 39 | contains "return active_wayformer(), w, snapshot(w)"
C06 | line | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | 128 | contains "os.pwrite(fd, data, start + count)"
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\142_stdout.txt | a6249339659bc50a101a55855b7383b429ed4bbf4a651e63e064f4d5c9383da5
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_pc_08_candidate.py | 0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\stage_relay_receiver_142_candidate.sh | 5fb42fa70a3f8d2692fa96f14cb2590b97ece33b4a566876ed2a34524c9feeb6
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_candidate_selftest.json | 64df850a16b73b1256bfe2bb95acef4655972956ec0d7e92ae319f0d0aaa6ea7
C12 | line | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 339 | contains "if res.get('status') == 'finished' and res.get('exit_code') == 0:"
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_mount_probe_stdout.txt | b3279d7f00408d65758a5b8c0e93c4746221c7cd7dbfce4d75e1d4a6ffd45911
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_timing_preflight_stdout.txt | 85097c57cf767f3780302c7fdd77403144d87fc48ac21f6b111e13c75c53b0b6
```
