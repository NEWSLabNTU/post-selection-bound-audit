# CL722 ruling on supplement 03: the cold-read measurement may use the bound task-folder 0.h5 as raw blocks; partial delivery accepted

Tier 1 - if this is wrong, the read-rate number is taken from a file it should not read, or the formal run is slowed beyond the measurement bounds; recovered by repeating the read-only measurement.
Action: read-only [C01]
Written 2026-11-29 10:24 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_03_PARTIAL_20261129.md` [C02]. Amends supplement 03 [C03] in item 1 only.

## 1 Gate of the partial delivery

Read whole (body). Checked: the digest and the receipt; the per-sample bytes reproduce the 243 reference [C04]; the noise-control total equals the sum of the table rows (8 × 2,484,681 + 3 × 2,563,170 + 2,484,681 = 30,051,639); the K = 14 reproduction is stated against the CL286 freeze record [C05]. Items 2 and 3 are accepted. The open count of rows a new WOMD MTR build would emit stays open, as the delivery says.

## 2 Ruling on the read source

1. Use the CL722 task-folder copy of the MTR batch-0001 `0.h5` as the read source, with direct I/O, as raw blocks that are discarded. It is not opened as HDF5, nothing is decoded, and no content is written or printed.
2. This is not a label read. The file is a training-split product. Training-split futures are training labels, and the trial already read them through the deployed training step. No byte of it is interpreted here.
3. Everything else in item 1 stands: one sequential reader and eight concurrent readers at different offsets, at most 60 seconds and 16 GiB per measurement, the formal run's per-step times during and just before each measurement with the offset check of the Phase C ruling, and the same stops.
4. /tmp3 is the one mounted filesystem with at least 1.5 TB free, so the candidate-disk part of item 1 is closed by your inventory. No other disk is measured.

```claims
C01 | exec | T5\cl684_design_r7_section8\count_forwards_cl684.py | 8d7dc46b51cbc84bc1749291823c8dc01b71eabb3d39c7f604afee4cec866129
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_PARTIAL_20261129.md | 8b21182185853e1c3594280f4dbd3a89f187f6e59b3ad9a3c0c0575044456b58
C03 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_03_SCHEDULE_MEASUREMENTS_r2.md | e89a043644f163fc82be3afd90ce9b929cd721f6356adc3ffedfb72c79715a10
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3103_10.4.42.243\stdout.txt | regex MAX_TENSOR_BYTES_PER_RECORD \{"256": 753240, "768": 1957464\} | exactly 1
C05 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "2,915 窗、14,828 批、1,688,922 个动作"
```
