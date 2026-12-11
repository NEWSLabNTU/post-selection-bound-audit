# CL992-S3 acceptance plan, revision r2 (executor): rows P1–P13, X1–X3, and the rows that acceptance 7ff9cd05 added

Written 2026-12-06 by the executor session 「Wayformer WOMD 建缓存执行」. It revises `s3_exec\phase_a\ACCEPTANCE_PLAN_S3.md` (digest dc0b6b17…, recorded 16:49:49), which stays as delivered, for `ACCEPTANCE_CL992_S3_PHASE_A.md` (7ff9cd05…) section 3: S1 readers, S2 manifest step, S5 and S6 rules, and the producers of P5, P6, P7 and P10. Its digest is recorded in `records\PLAN_DIGEST_RECORD_r2.txt` before the first run of any check or producer below. The first runs after that record are the read-only P5 run on 142 (`make_p5_print_142.py` output; it writes nothing on 142) and `scripts\rehearse_s3_r2.py` on the PC.

Script digests: `records\PRE_RUN_SHA_r2.txt` (taken 18:58:26). The only script there that had run before is `s3checks_r2.py`, whose `keyset` subcommand was smoke-run once on the `base_dataset.py` copy; `b0_241_a.sh` was sent twice and never reached 241 (#6133, #6134, SSH timeout).

## 1 What changes against phase A

| Item | Phase A | r2 |
|---|---|---|
| check script | `s3checks.py` 52eec094… | `s3checks_r2.py` 2bd635a0…, a copy; changed subcommands `p5` (key set file), `p6` (CL211 receipt field names), `p10` (membership, shuffle and path-map problems), `decide`/`p12` (S1 objects), new `keyset` (S6). P1–P4, P7–P9, P11, P13, X1–X3 subcommands are unchanged; their phase A rehearsal (49 of 49) stands for them. The diff is delivered with phase B. |
| throttle objects | 08 certificate and MTR (placeholder readers) | MTR nuPlan seed 20261006 and CL807 seed 20261007/08 (ruling S1): `s3_throttle.py` d5f23585…, `s3_controller_wf.py` 5d37080f… |
| conversion source | P2 blocked | P2 = `p2agg` (ruling S2); step 2 writes a per-file SHA-256 manifest of `converted_v2` on 241 under `cl992_s3`, and P4 checks each relayed shard against it |
| P5 producer | blocked (S3) | `s3_config_wf.py` 07ae2f6f…, copy of CL211 `config_pilot.py` 24939c96… |
| P6/P7 producer | blocked (S4) | `s3_write_wf.py` f6d80ea3…, copy of CL211 `write_native_pilot.py` aac0a3bb…, with `s3_paths_wf.py` 7afe3883… and `s3_run_shard.sh` 052ca3e0… (copy of CL211 `run_shard.sh` f7f9da76…) |
| P9 producer | not written | `s3_repack_all.sh` 3b76aa85… (CL465 `repack_h5.py` cea427f3… and `verify_repack.py` e091cd6c… unchanged) and `s3_relist.py` 0425b428… |
| P10 producer | blocked (S3) | `s3_read_all_wf.py` a1dddf0d… with `s3_read_all.sh` e9f2e380…, copy of CL211 `final_reader.py` 0af9fed0…; proposed in prep report 01 section 2 and run only after the reviewer's ruling on it |
| code to 142 | – | `make_deploy_142.py` a150add1… (ruling S4: every file checked on the PC and on 142); `writer_bindings_142.json` 20365c36… = CL211 `writer_bindings.json` 68c04b68… with `e_dir` moved to `womd_v1/code/E` |

## 2 Rows

A must-pass case is satisfied by exit 0 (or the stated action); a must-fail case by exit 3, or by the stated stop reason or action. Case outputs: `records\rehearsal_r2_out\<case>.txt`; summary `records\REHEARSAL_S3_r2.txt`.

| Row | Property | Check (r2) | Compared against, and where it comes from | Must-pass | Must-fail (single field) | Status |
|---|---|---|---|---|---|---|
| P1 | raw shards registered | `p1` on 241 | as phase A | phase A P1-pass | phase A P1-fail-serial, P1-fail-rawbyte | rehearsed in phase A |
| P2 | conversion source (S2: substitute) | `p2agg` on 241; a FAIL is a Class A stop | CL211 `final_aggregate.json` conversion entries | phase A P2agg-pass | phase A P2agg-fail-size, P2agg-fail-identity | rehearsed in phase A; blind spot accepted (S2) |
| P2m | S2 manifest step | `mkmanifest --root converted_v2 --out cl992_s3/manifests/converted_v2.sha256` on 241 at step 2 | – (producer) | phase A P4-pass uses the same pair of subcommands | phase A P4-fail-trunc | rehearsed in phase A |
| P3 | 00008 reconversion (S5 rule) | `s3_reconvert_00008.sh`, then `p3` | as phase A, rule of report section 3 accepted in S5 | phase A P3-pass | phase A P3-fail-hashseed, P3-fail-byte | rehearsed in phase A |
| P4 | relay integrity | `manifest --row P4` on 142, per shard, against the S2 list; output `womd_v1/receipts/P4/<shard>.txt`, whose last line `RESULT P4 PASS` the writer requires | 241 manifest lines of that shard | phase A P4-pass | phase A P4-fail-trunc | rehearsed in phase A |
| S4 | code identity on both ends | 241: `b0_241_a.sh` prints the digests on 241, `extract_b64tar.py` on the PC; 142: the deploy script's `sha256sum -c` | `writer_bindings.json` (E files), `write_native_pilot.py:16` (e7f999e0…), the digests named in this plan for the other files | DEPLOY-pass | DEPLOY-fail-sha (one expected digest altered: the builder refuses) | builder rehearsed; 142 side first run at deploy |
| P5 | writer config (with S6) | producer `s3_config_wf.py` (its asserts: raw differences within CL211's seven keys, resolved differences within CL211's five against the nuPlan baseline, past 21, future 60, 32 agents, 384 roads, 30 points, model wayformer, `only_train_on_ego` and `remove_outliers` False); check `p5` with the S6 key set | nuPlan baseline config `formal-s20261008-v1.json` c6c8e65a…; CL211's resolved config of 00008 (48e87fe5…, #6112); allowed differences: the four Wayformer fields and `cache_path`, `train_data_path` | P5-pass on the documents the producer printed in its read-only 142 run | P5-fail-roads (`max_num_roads` 256), P5-fail-pastlen (`past_len` 22) | producer: read-only run on 142 before the rehearsal; check rehearsed |
| S6 | writer-path key set | `keyset --out` on 142 after step 4 from the bound `base_dataset.py`, `wayformer_dataset.py`, the E writer (`run_dynamic_autobot_sample.py`, root `CONFIG`) and the `W.CONFIG` dump `w_config.json` that step 4 saves; then `keyset --check`; its digest goes to `p5 --prep-keys-sha` | every key the AST finds read off `config`/`self.config`/`CONFIG` in those files, and every leaf of `W.CONFIG` | S6-pass | S6-fail-omit (`past_len`, read by `base_dataset.py`, left out) | rehearsed with a stand-in `W.CONFIG` (CL447 `wayformer_read_config.json` with the four AutoBot values) |
| P6 | native writing through the bound tree | producer `s3_write_wf.py` (CL211 tracing: line 124 scene reads, 132 exceptions classified by CL211 `known_exceptions.py` 3ae622f6… with a stop on any other, 135 records; `trajectory_filter` calls); step 4 = `S3_RUN=pre`, one scene; check `p6` on `pilot_result.json`, `locations` | registration locations (phase A row) | P6-names-pass (CL211 field names); phase A P6loc-pass, P6-pass | P6-names-fail-third; phase A P6loc-fail-moved, P6-fail-third, P6-fail-filter | check rehearsed; producer first run at step 4 on 142 |
| P7 | write determinism | `S3_RUN=p7a` and `p7b` as two concurrent processes into `womd_v1/p7/{a,b}`; `p7`; then in step 6 the controller compares the full run's 00008 with both copies before any other root starts | `0.h5` bytes; `file_list.pkl` after prefix unification, not sorted | phase A P7-pass; CTL-pass | phase A P7-fail-swap; CTL-fail-determinism (one byte of copy a: stop, only 00008 started) | rehearsed |
| P8 | identity multisets | as phase A | as phase A | phase A P8-pass | phase A P8-fail-swap, -dup, -unmappable | rehearsed in phase A |
| P9 | lzf lossless | producer `s3_repack_all.sh`: `repack_h5.py`, `s3_relist.py` (the lzf list = the raw list with each `h5_path` moved to the lzf root; refuses an entry not at `<raw>/0.h5`), then `p9 --format h5` and `verify_repack.py` | element-wise with shape and dtype by record key; list after root-prefix unification, not sorted | RELIST-pass (relist, then `p9` pickle format) | RELIST-fail-foreign (refused); P9-fail-swap (two lzf list entries swapped after relist); phase A P9-fail-element, -dtype | rehearsed; H5 adapter first run on 142 |
| P10 | what training will read | producer `s3_read_all.sh` → `s3_read_all_wf.py` (entry functions in `build_data` order, `check_membership` against identity rows read from each lzf `0.h5` with h5py, per-root digests in place of `check_read_binding`); check `p10` | 100 roots in shard-list order (`TRAIN_SHARDS_v1.txt` 1965287e…); per-root read = written (`pilot_result.json` samples); no path under `cache_raw/`; membership, shuffle and path-map problems empty | P10-pass | P10-fail-membership, P10-fail-raw, P10-fail-omit | check rehearsed; producer runs only after the ruling |
| P11 | isolation | as phase A; every producer installs `s3_guard` (writes only under `womd_v1`, the reader only under `womd_v1/logs/p10`); `CUDA_VISIBLE_DEVICES` empty in every runner | as phase A | phase A P11 cases | phase A P11-guard-fail, P11-meta-fail | rehearsed in phase A |
| P12 | resource rules (with S1) | readers `s3_throttle.py mtr`, `cl807`, `cl807-s06`; actions by `decide`; step 6 under `s3_controller_wf.py`; step 8 one reading per 1800 s (`--gate-once`); audit `p12` over `throttle.jsonl` | lines 510,000,000,000 B and 90,000,000,000 B, four processes, one fewer per breach window, pause at 0 (acceptance section 1); 10% (dispatch section 4); objects and baselines of ruling S1 | S1-mtr-pass, S1-cl807-pass, S1-s06-baseline, CTL-pass, CTL-recover, CTL-gate-once-pass, P12-audit-pass | S1-mtr-fail-supply20 (supply wait +20%, `batch_s` unchanged: REDUCE), S1-cl807-fail-rate20 (−20%: REDUCE), S1-mtr-nobase, S1-cl807-hold, S1-name-rule, CTL-fail-reduce, CTL-fail-space, CTL-fail-nobase, CTL-hold-cl807, CTL-gate-once-fail, P12-audit-fail-action | rehearsed |
| P13 | counts | as phase A | as phase A | phase A P13-pass | phase A P13-fail-total | rehearsed in phase A |
| X1 | bound tree unchanged, nothing on `/home` | as phase A | as phase A | phase A X1-pass | phase A X1-fail-pycache | rehearsed in phase A |
| X2 | relayed input pinned | as phase A | as phase A | phase A X2-pass | phase A X2-fail-writable | rehearsed in phase A |
| X3 | resume integrity | as phase A, and in step 6 the controller: a run directory without `DONE.json` stops it, unless that run finished (exit 0, receipt PASS, digests equal), in which case `DONE.json` is written from the receipt | as phase A | phase A X3-pass; CTL-recover | phase A X3-fail-partial; CTL-fail-partial; CTL-fail-shard (a failed run stops all new starts) | rehearsed |

## 3 Throttle procedure (S1)

- Every 1800 s during steps 6 and 8 one reading: `/tmp3` available bytes, `MemAvailable`, the MTR median step interval over the trailing 60 minutes of its timing file (consecutive `end_s` within an epoch, supply wait included), and the CL807 commit rate of the current share over the trailing hour. Steps 3 to 5 are short; one reading is taken by hand before each launch.
- MTR baseline: the median step interval of the latest complete hour before step 3, read with `s3_throttle.py mtr --hours 1` just before step 3, written to `code/baselines.json` on 142 and to `records\MTR_BASELINE_STEP3.txt`. It is a reading taken after the go record is written, so it is recorded in a go supplement under a new file name before step 3 starts.
- The MTR rule lapses when `run_end_record.json` exists or PID 632320 no longer runs the MTR config.
- CL807: while no seed-07/08 folder exists under `/tmp3/thsxw_wf/cl807`, nothing is compared. When one appears, the controller starts nothing new and lets running roots finish (HOLD). The executor then reads the seed-07 release. If it binds the seed-06 entry digest (prefix a0df1c7c), the baseline is seed 06's windows per hour for the same share kind (`cl807-s06`). Otherwise it is the first complete hour of that method's commits with no phase B process on 142. The baseline goes to `control/cl807_baseline.json`, and the controller resumes under the 10% rule.
- Response: REDUCE takes one process off N and never puts it back; a running root is never killed; at N = 0 the controller exits once its runs have finished, for the executor to report. PAUSE starts nothing until a reading is clear; pausing that does not restore stops. A missing MTR baseline while MTR is active stops.

## 4 Order of phase B after 241 is reachable again

1. Fetch the E files and `run_full_autobot_h5.py` (`b0_241_a.sh`); compare the digests on both ends; compare `wf_native.native_write` with `W.native_write` line by line.
2. Read `df -B1` and `free -b` on 142 and 241. Write `s3_exec\phase_a\GO_PHASE_B.md` with them, this plan's digest and the rehearsal outputs.
3. Deploy the code to 142 (first write; `womd_v1` must not exist). Step 2 on 241: P1, P2agg, P2m, reconversion and P3, with P11 manifests before and after.
4. MTR baseline (go supplement); step 3 relay and P4 per shard; X2.
5. Step 4 (`pre`), then S6 key set and the P5 check; step 5 (P7); step 6 under the controller; steps 7 (P8) and 8 (P9). P10 waits for the ruling on prep report 01 section 2.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15; this plan names only the general 241 wrapper ssh_log.py.

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\ACCEPTANCE_PLAN_S3.md | dc0b6b17dad1ce815a1a7c7ad82d4aa18ec2e97de7a0ce7e46d615531c355ff4
```
