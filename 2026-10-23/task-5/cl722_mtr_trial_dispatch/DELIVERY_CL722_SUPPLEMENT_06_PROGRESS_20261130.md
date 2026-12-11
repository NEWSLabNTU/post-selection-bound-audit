# CL722 Supplement 06. Build and transfer progress

Tier 1 - the status affects the readout of input readiness. The bound processes, artifact certificates and timing observations can be read again.
Action: none

The Supplement 06 dispatch digest and adjoining eight-claim PASS receipt match. The owner’s build ruling and the fixed numerical settings govern both training lanes. This status records completed checks and live progress. [C01][C02][C03][C28]

## 1. nuPlan training inputs

The 243 preflight found all 69,149 bound scene paths across the 20 accepted Wayformer batches. The scene manifests, mappings and accepted Wayformer reference file lists were bound by digest. Batches 0002–0020 use the exact CL680 build executable and read config. The bound worker was observed under launcher PID 2828105, with worker PID 2828108, nice 19 and idle-class I/O. Receipt 3222 recorded the worker present, batch 0002 in progress, and zero newly certified batches at 00:00 Taipei time on 2026-11-30. The 705,832 figure remains the Wayformer comparator total. [C04][C05][C06][C07][C08]

Batch 0001 reused the prior verified 768-polyline LZF product at 15,772 rows and 6,797,268,088 HDF5 B, with the original manifest and the Supplement 04 record-digest proof. The 243 uncompressed product remains a source artifact. The 142 relay uses exclusive batch directories, fixed 128 MiB chunk offsets, per-chunk receipts, up to four concurrent streams, and source-equal SHA-256 for each landed file. The relay controller compares each write wave's formal Wayformer median step time with the clean baseline and reduces the cap if it rises by more than 10%. The 142 timing file retained its bound device, inode and formal run identity through the observations. [C04][C09][C10][C11][C12]

**Batch 0001 landed on 142 and passed whole-file verification.** The relay sent 6,809,227,703 B in 53 chunks and 14 waves. Transfer and its control calls took 580.141 s (11.74 MB/s), and the final paced whole-file verification brought end-to-end time to 1,122.453 s. The independent 00:05:36 readback confirmed the three exact filenames and sizes, the completion certificate, and formal PID 1040823. The PC relay continues in manifest order as 243 certificates appear. [C25][C26][C27]

| Formal Wayformer step observation | Rows | Step mean, s | Step median, s | Wait mean, s | Wait median, s |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clean baseline | 96 | 0.39320 | 0.39374 | 0.01175 | 0.00945 |
| Transfer window | 1,388 | 0.40446 | 0.39572 | 0.01426 | 0.00946 |
| Final verification window | 1,332 | 0.39569 | 0.39599 | 0.01039 | 0.00936 |

The highest observed wave median was 0.40788 s, below the 10% increase threshold. No rate reduction was triggered in batch 0001. [C25][C27]

## 2. WOMD training inputs

241 verified the converted training metadata for all 100 bound shards and 48,379 scenes. Their existing CL211 identity manifest contains 486,484 rows. The new task directory is `/home/thsxw/cl722_supp06_20261129`. The launch reused the successful Supplement 04 native training route. Its runtime `PYTHONPATH` uses the existing MetaDrive and ScenarioNet paths from that successful request. The numerical settings come from the same CL680 read config as nuPlan. The worker ran with nice 19 and idle-class I/O and CUDA hidden. The initial launches kept one serial build worker per host. [C03][C13][C14][C15]

The 241 readback at 00:00:36 Taipei time certified **7 of 100 training shards**. It counted 33,455 MTR records against 33,438 identity rows for those seven shards, a difference of 17. Their HDF5 files total 65,794,501,333 B before packing and 14,266,676,091 B after LZF. Each completed shard carries its record-digest proof, row counts, compression ratio, timings and file hashes in the attached TSV. Shard 00008 reproduced the Supplement 04 difference of six records, at 4,728 versus 4,722. The next shard was 00073 and the training process remained live in that receipt. [C13][C16][C17]

## 3. WOMD evaluation input — build disposition pending

Receipt 0188 matched the registered window list SHA-256 and found 5,858 unique `scenario_id` keys. The CL250 evaluation input-build precedent and its process-access ledger were located. The published log is `cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md`. The prior entry deserialized designated converted scenes for input construction, immediately cleared the future segments, and stored the history/map inputs. The live precedent `INPUT_PROCESS_ACCESS.jsonl` was present on 241. [C13][C18][C19]

The CL680 raw writer calls native `postprocess`, which adds trajectory difficulty and type. Applying that training path directly to evaluation would conflict with the future-field restriction. The candidate evaluation build follows the CL250 single-ego input route, masks future scene segments immediately, skips native `postprocess`, and fingerprints the history/map fields before writing and on readback. It keeps the dispatched 32 slots, 768 polylines, 21 history frames, 60 future slots and interval 1. It would write a scope-limited continuation access log in the new task directory. The candidate is staged locally for a disposition. No 241 evaluation build was launched and no evaluation scene was deserialized in this task. [C01][C02][C18][C19][C20][C21]

The deployed MTR decoder copies five future-labelled batch entries into memory before its eval branch. The outer `MotionTransformer.forward` subsequently computes loss even in eval mode. The predictions-before-loss entry used in the prior CL722 trial calls the encoder and decoder directly. A future release would need to supply the decoder’s placeholders in memory or bind another permitted predictions-only entry. That later forward is outside the current build dispatch. [C19][C20][C22][C23]

## 4. Preparation record

The first local launch generator stopped at a legacy-encoded ellipsis in the saved Wayformer table. The r2 generator accepts that encoding variation and checks the same ASCII batch IDs, reference row counts and SHA-256 prefixes. The two live launch requests and their manifests were generated and bound after that local correction. Neither remote build was attempted by the first generator. [C03][C05][C14][C24]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_06_MTR_INPUT_BUILDS.md | 11dc278fd55fb59fd2e0cbc0a936115cff4b6b3a4ede51e016ada0610f7a8f8c
C02 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | f446b49b179f4d35958c710b2e9441eeac1dd84c918b148bd7762fb251158437
C03 | sha | T5\cl722_mtr_trial_dispatch\supp06_train_launch_preflight_notes.md | b9393181b724b9e3ef9ee272b1e71084a26587494f1ced09597d7a9e8f121014
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3214_10.4.42.243\stdout.txt | 5f72c19a1adf586b9a2d5dfef7d443e6be43bfee6cd60eec0066f75a178bd168
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\nuplan_bindings.json | 12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036
C06 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_build.py | 88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3218_10.4.42.243\stdout.txt | 6ff5eea3ca4da129f3e805de5948c8389e963fbd8e8f4f166a27cb12775bf5ad
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3222_10.4.42.243\stdout.txt | e5c0dded5a2c602b02709a0dd750be273386e4301ec3b0de1aecbba97cd4ecf9
C09 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C10 | sha | T5\cl722_mtr_trial_dispatch\supp06_relay_142.py | db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91
C11 | sha | T5\cl722_mtr_trial_dispatch\supp06_relay_pc.py | 1f386a34fbbd1afd707172d326adce25dff9d37ac7c7628ffbc6b9c397cfc016
C12 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0171_10.2.15.142\stdout.txt | dc5e7e1ea2f9b6e96302c28e309eebad2672558d63d10cc8d16b03cc520923c0
C13 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0188_10.4.42.241\stdout.txt | 5edb644409a6b26c8db8672efc4c41ec8217593cf07d1398b56c42b907f0ff68
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_launch.sh | 1b97c5a0fe9d7edfbcf490b71a0cd2a07c64c9aac3eb627797d8e7a1026b3f57
C15 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0190_10.4.42.241\stdout.txt | 7849762dd39eefc3b4e21d87c9329027df0a95f0e2457c329c84c577fc85886f
C16 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0195_10.4.42.241\stdout.txt | 5022ebfe5f7abb1f0553ebe9a613ec97fcc7ff6621bc163d590dd469061be16a
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\builds_241_receipt_0195.tsv | c59391dd9a586cb1b51789a9fe7ba3e5c848e222b093febdc011677c138b67f8
C18 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 0b81752d6188024d6f1c6be979a71d838eafa4c27ed35289b895a602a102cbbb
C19 | sha | T5\cl722_mtr_trial_dispatch\SUPP06_WOMD_EVAL_METHOD_20261129.md | 60af86860cfded33a34c6881556b3bd6df82c02dff8397fdd9fd23b998970de6
C20 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0192_10.4.42.241\stdout.txt | 64a65f9b281e17cf42be22e6b5c4b84da4daae72e94b4ce5cb2adf78984a89ba
C21 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a
C22 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0191_10.4.42.241\stdout.txt | 4b00edac5fd759878547637aabe7028303be3a2a9e0814d79ea7102865d9a54a
C23 | sha | T5\cl722_mtr_trial_dispatch\trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C24 | sha | T5\cl722_mtr_trial_dispatch\supp06_prepare_train_launch_r2.py | b847d05eadb177df31e533e04566ff2c01bbc84531ab46e9aeef7d2ff5354b12
C25 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\relay_train-s02-batch-0001_complete.jsonl | 7a39e52994ee3a310a53d6526a323b03ef35497cd13f63b51348475ff2adcfd7
C26 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0173_10.2.15.142\stdout.txt | 9858e233c0342abed9a8bb03bdae7eb8d71d095c25082df5f7ddb37b9789e396
C27 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\first_relay_progress_snapshot.txt | 3bd3c1247c2b138bd053abb4a46df4c1555be36e2ea2ad997cc73ac7d3420a5a
C28 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_DISPATCH_CL722_SUPPLEMENT_06_MTR_INPUT_BUILDS_2.txt | f38ebccc8a35ba2731502e752e50cd0c1d51bd36402cf03262d409b2e2e17be3
```
