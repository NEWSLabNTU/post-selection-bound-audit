# CL722 Supplement 06. WOMD evaluation input on 241

Tier 1 - the per-window keys, recorded history-only storage and build-access accounting determine whether the result is ready for later evaluation checks. The receipts retain the evidence for this determination.
Action: none

The released script ran once on 241. Its Python child PID was 2095355, with CPU nice 19, idle I/O and an empty CUDA visibility setting. The synthetic rehearsal first checked one generated record through write and readback and refused a deliberately mismatched center key. The production build completed and reported its result in receipt 0203. [C01][C02][C03][C04][C05][C06][C07]

## 1 Evaluation output

The verified output at `/home/thsxw/cl722_supp06_20261129/eval_history_map` matches the registered set of **5,858 MTR windows**. It stores the 14 released history, map and identity fields and **0 future fields**. All 5,858 stored record digests matched the in-memory payload digests on builder readback. The independent check compared the keys, full field inventory, sizes, file SHA-256 values and observed dtype/shape counts. The history and map tensors are `(32, 21, 39)` and `(768, 20, 29)`, respectively. Array fields use one LZF chunk per field. [C01][C07][C08][C09][C11]

| Quantity | Observed |
| --- | ---: |
| Native input build and write | 506.395 s |
| Elapsed through LZF readback and file digest receipts | 570.485 s |
| HDF5 after LZF | 2,211,934,135 B |
| Logical uncompressed field bytes | 11,249,589,403 B |
| Logical field bytes / stored HDF5 | 5.0859× |
| Manifest | 152,002 B |
| Per-window digest proof | 661,540 B |

The byte ratio uses the logical fields before packing. The build wrote LZF directly. The evaluation shards, HDF5, manifest and per-window proof remain on 241. The PC holds the receipt with the file digests and the access-event metadata. The first independent read-only check reached its six-minute limit. The retry hashed the files before inspecting HDF5 metadata and passed in about 97 seconds. [C01][C07][C08][C09][C11][C17]

## 2 Published WOMD evaluation access log

The entries appended to `cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md` reproduce the continuation log's start and end events, with the requested accounting label **build, not a read**. The start was 00:14:20.893529 and end was 00:22:47.870398 Taipei time on 2026-11-30. The end event records 5,858 scene deserializations, 5,858 stored records, and 0 stored future fields. The continuation-log SHA-256 appears in the appended section. The append check preserved the exact earlier log bytes and verified the new suffix and resulting log SHA-256. [C01][C09][C10][C15]

The published start and end events are on lines 35 and 36. The exact appended section is in `records/supp06_20261129/womd_eval_published_access_append_20261130.md`. The four output file digests and the published-log prefix, suffix and final digests are in `records/supp06_20261129/womd_eval_published_access_append_receipt_20261130.json`. [C09][C10]

## 3 Carry-forward

The five synthetic decoder inputs are a later predictions-only release check. At 00:29 Taipei time, 17 of 100 WOMD training shards were certified, with 83,211 MTR records and 83,134 CL211 identity rows. The per-key CL211 skip disclosure is due after all 100 shards are built. A source check found named legacy preprocess warnings and corresponding accepted skip counts for two sample shards, including the resumed console for 00953. The prepared comparison joins on scenario and center identity and records the CL211 skip disposition for each extra MTR key. [C01][C12][C13][C14][C16]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2.md | 77894ca9f0c4f4eb8e1d57deb7167a43ee7b8a7fe70b630e96fb3b1ae609839e
C02 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2_2.txt | 2439fb4fcc3e26e112fa4350e6790eba938473ce245d894b96b33980c33793d6
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a
C04 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0196_10.4.42.241\stdout.txt | d67ee3680c8bf45a1aa2d2a0a428705a0e6c882afd8fd4f3f91ebe13887747ba
C05 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0197_10.4.42.241\stdout.txt | 040f67eaa7867443d75de8181a3b8d04a62e87baf589bae268730f6b81964b22
C06 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0198_10.4.42.241\stdout.txt | 7e9a4aa2deb7f78b35562ecafd1dd4c0f70f2a08970ae55d55bfa27db408a2f9
C07 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0203_10.4.42.241\stdout.txt | 7974aa045b0fe5b2e83757bfd2733326bd0359bfbb42bfebbeb0e8c6efb79523
C08 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0206_10.4.42.241\stdout.txt | df4be009c8147e93d35609d2474e988ca42eedd1f767ab5b936f2c2cd8202b88
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_receipt_20261130.json | 564f57b00c5ee3e60523e351934c04b94e024a8b62efa69634c226e10db4edef
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | e48f1810531f18a183f110ec2022d662b22b6b2c1aeeee41eb80dcb240ecbb59
C11 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_eval_postcheck_r2_241.sh | 25a1bd2f901e7b422317a0151a138fae35e7b0a7c3e144bb200311c8afd24c89
C12 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md | 8e9d8e961054a9cbf6bf850945c61a3abaf64292d00f315049b1245f7612a91a
C13 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0200_10.4.42.241\stdout.txt | e057cff7b87278ae31ed213d05dbce97f20552e325901e7422d45e3495892122
C14 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
C15 | sha | T5\cl722_mtr_trial_dispatch\supp06_append_eval_access_log.py | dafd6a688df8dce058323a4b69e38dbd04181b7b593bb83e1a39e9461ebe4845
C16 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0205_10.4.42.241\stdout.txt | 427fd7710b03efb62dfcf0261f9376ba09c9604bb740223d84825efd24da9898
C17 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0204_10.4.42.241\meta.json | 46b9a44d2f55db151498f4596c232162ed7b872cb52d21bd66b3df0980aba030
```
