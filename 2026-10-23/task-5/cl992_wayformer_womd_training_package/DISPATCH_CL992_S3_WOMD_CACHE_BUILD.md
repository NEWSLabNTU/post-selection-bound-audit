# Dispatch CL992-S3: build the Wayformer WOMD training cache on 142 (S3, ahead of S1)

Tier 2 - if this is wrong we lose up to about two days of 142 CPU and disk time and can slow the 08 certificate and the MTR nuPlan training that share 142; recovered by: the build creates new directories, keeps every existing file and can be redone on the same hosts; every check stops before the next step; no training is part of this dispatch.
Action: run [C33][C34]

Written 2026-12-06 15:17, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C01].
Recipient: the session that delivered `T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md` [C02], i.e. the CL462 continuation named in the handoff [C03]. The owner may give it to another executor session that can reach 142 and 241 through the two wrappers in section 8.

- Inputs: the files of section 2. Write targets: section 8 and the access block. Downstream use: the reviewer gates phase A, then phase B; after S1 is signed and the training registration is frozen, the reviewer writes the training dispatch from the phase B delivery. Possible spend: CPU, memory and disk on 142 and 241 for some hours; no GPU.

**Sending condition.** The owner forwarding this dispatch is the S3 signature of package r3 [C04] and constitutes approval of phase A now and of phase B after the reviewer's written acceptance of the phase A delivery. It covers the coexistence of the two WOMD training caches: AutoBot `cache_v2` on 241 is kept, the Wayformer cache is built new on 142 [C05]. This dispatch authorises no permanent deletion of any file.
The owner's words: “S3 不等复核：现在写缓存构建派发交负责人签字放行，与复核并行” [C06].
If the S1 text finally signed changes the cache specification, a cache built under this dispatch does not enter training automatically [C07].

Subagents and workflows are allowed. An agent's conclusion does not enter a delivery as such: a saved script re-derives each point and prints the observed value beside the governing one; the delivery carries a scope record of the agents' tool calls (count, tools, calls outside the named paths); agents are bound by discipline rule 13 and by the server constraints below, like the main session [N01].

## 1 What this serves

The paper's claims must hold across models and datasets: the owner's words “要在5个模型2个数据集上实现” [C08]. This dispatch builds the training input for Wayformer on WOMD from the same 100 training shards, window rule and target rule as AutoBot WOMD, in Wayformer's native format, so that S1's training contract can run as soon as it is signed.

## 2 Basis (verify each digest with your own script; stop on a mismatch)

| Role | Path | SHA-256 |
|---|---|---|
| Package r3 (S1/S3 text; cache spec in section 1.4 items 3–6, steps in section 2.2) | `T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md` | `1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69` [C04] |
| WOMD training registration v1.0, frozen | `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` | `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` [C09] |
| Addendum 01 (conversion without `tracks_to_predict`, hash seed 0) | `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md` | `735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35` [C10] |
| Addendum 02 (AutoBot `cache_v2` counts and identity list digest) | `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md` | `14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549` [C11] |
| Training shard list | `T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt` | `1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4` [C12] |
| CL211 report (AutoBot `cache_v2` build) | `T5\cl211_womd_train_repilot\REPORT_CL211.md` | `61e3335ce009fc6a9a02007304d628ab421a2396ae4a339fb3a3493ae921d83c` [C13] |
| CL211 code digest list (covers the 14 files of `full_code\`) | `T5\cl211_womd_train_repilot\SHA256SUMS_CL211.txt` | `3404f2b29d8f63c73cefcbe8d568a8644d9ab93f0147f613adffa55ec2a2a034` [C14] |
| CL211 config audit | `T5\cl211_womd_train_repilot\full_code\config_pilot.py` | `24939c96e1746175188f3bd50d6445a4386b224b161a01d8c51421308905a912` [C15] |
| CL211 writer wrapper | `T5\cl211_womd_train_repilot\full_code\write_native_pilot.py` | `aac0a3bb9cabe396aaa60e9c0efb7189c3dfad1d8ca07c36f8f9ecfede545456` [C16] |
| CL211 exception classifier | `T5\cl211_womd_train_repilot\full_code\known_exceptions.py` | `3ae622f682e6a365f279c3cc20b3316a1875b9b118554cb5ed1067f93222ed92` [C17] |
| CL211 conversion | `T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py` | `89936d53cfd9d1d3ea303b8bc128effe49ac2bb74dca6fd0e85e283d076788c2` [C18] |
| CL211 shard runner (interpreters, environment variables) | `T5\cl211_womd_train_repilot\full_code\run_shard.sh` | `f7f9da76ca3d29eb47efdc29c6fb27f98ffdec2786eaccb086c3a6b9866b6662` [C19] |
| CL447 final report (Wayformer nuPlan H5 build; four config fields) | `T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md` | `5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f` [C20] |
| CL447 Wayformer native writer | `T5\cl447_wayformer_train_h5_build\code\run_full_wayformer_h5.py` | `10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0` [C21] |
| CL447 native path | `T5\cl447_wayformer_train_h5_build\code\wf_native.py` | `cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db` [C22] |
| CL447 H5 verifier | `T5\cl447_wayformer_train_h5_build\code\verify_full_h5_wf.py` | `4ee245354d878e57c6d6a76362446b16cd86826189aa460f75a5479a5bdf055f` [C23] |
| CL465 lzf repack (reference method) | `T5\cl465_a100_repack\remote\repack_h5.py` | `cea427f39f6def8c90ac568f397322e46f2271fae801f11c390192e4479362d7` [C24] |
| CL465 repack verifier | `T5\cl465_a100_repack\remote\verify_repack.py` | `e091cd6c48574beb944731b507743000c011a6bcb58f00217865258e91671609` [C25] |
| CL465 element comparison | `T5\cl465_a100_repack\remote\ds_compare.py` | `55cca927fe134519c37e1e93cbfa19e3f70a94c6bf083f0f6a06da154752efd8` [C26] |
| CL465 streamed relay (reference method) | `T5\cl465_a100_repack\remote\xfer_batch.sh` | `1e89a2caec8e3ece4b831f7804581059faa89a97ae50e19e68de05aeff888f2c` [C27] |
| Writer baseline config on 142 (Wayformer nuPlan seed 20261008) | 142 `/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json` | prefix `c6c8e65a`; the full digest is on line 7 of the executor's record `T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt` [C28] |
| Check discipline v4 (attached; rules from the line `---` to the end) | `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` | `32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd` [C29] |

The 142 config digest and its `unitraj_root` (`/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch`) are the executor's reading of 2026-11-30 10:13 [C28][C30]; recheck both on 142 at step 1.

## 3 Scientific constraints (unchanged by anything below)

1. Training split only. No evaluation shard, evaluation input or evaluation label is opened, copied or listed, on any host; nothing under 241 `/mnt/evo/thsxw/womd_eval/` [C31]. Evaluation shards do not leave 241 [C32].
2. The sample definition is registration v1.0 section 2.1 with addenda 01–02, as r3 section 1.4 items 3–4 restate it [C04]. Shards: the 100 of `TRAIN_SHARDS_v1.txt` [C65]. Window: one per scene, `starting_frame = 0`, 21 history and 60 future frames, interval 1 [C66]. Targets: every object that passes the frozen `trajectory_filter`, with `only_train_on_ego = False` [C66][N01]. Skips: a scene is skipped for the two registered exceptions and for no other, with function, location, type and message all equal [C40][N01]. Conversion: the registered tool and environment, `PYTHONHASHSEED=0`, metadata without `tracks_to_predict` [C67][N01].
3. The writer configuration differs from its baselines as r3 section 1.4 item 5 lists, and in no other key [C04][C74]. Against the Wayformer nuPlan seed 20261008 config, the original keys that may change are `cache_path`, `exp_name`, `h5_path_map`, `output_dir`, `run_identity`, `train_roots`, `write_domain` [C35][C74]. In the resolved config the keys that may differ are `cache_path`, `train_data_path`, `max_data_num`, `starting_frame`, `exp_name` [C36][C74]. Against the resolved config CL211 used for `cache_v2`, the fields that may differ are the four CL447 changed for Wayformer (`max_num_agents` 15→32, `max_num_roads` 256→384, `max_points_per_lane` 20→30, `model_name`) [C37][C74], plus paths and run names [C74].
4. Counts are reported as observed. Samples are not renumbered, added or dropped, and shards are not redrawn, to make any count or identity match [N01].
5. No training and no GPU: every cache-build process runs with `CUDA_VISIBLE_DEVICES` empty, as CL211 did [C38].
6. Nothing existing is changed or deleted: on 241 `raw/training`, `converted_v2`, `cache_v2` and `cl211_logs`; on 142 everything outside the new directory of section 8 [N01].

## 4 Steps

**Phase A (read-only on the servers; scripts and rehearsals on the PC).**

0. Step 0: verify the digests of section 2 and that the CLAIMS file beside this dispatch ends in `RESULT: PASS` and records the digest of the bytes you received. For each reason in this dispatch and in r3 sections 1.4 and 2.2 [C04], name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output [N01].
1. Step 1, read-only, reported together [N01]:
   - `df -B1` of every mount on 142 and on 241, and of the PC disk if you stage the relay there [N01]; `free -b` on 142 and 241 [N01]; RSS and CPU of the processes of the 08 certificate (and of its audit when that starts) and of MTR nuPlan on 142.
   - Throttle baselines: the MTR nuPlan step-time median and the certificate throughput over the latest window before you start; state the window length.
   - The 142 training environment: the venv, the `unitraj_root` and training entry the s20261008 baseline config names, with their digests; how the OneCycleLR total steps and any training termination condition are derived in that tree (file:line).
   - The CL211 writer flow mapped onto the 142 tree: configuration resolved through the Wayformer formal entry, as `config_pilot.py` does through the AutoBot entry [C39]; the native writer module (CL447's `run_full_wayformer_h5.py` and `wf_native.py` [C21][C22], or what the 142 tree holds instead, with digests); the two exception locations (`common_utils.py:349`, `:197`) and the `base_dataset.py` lines the counting relies on, against the registration [C40]; files on the writer's call path that differ between the 142 tree and the tree CL211 used on 241.
   - On 241: CL211's per-file manifest of `converted_v2` [C41]; the resolved writer config CL211 saved per shard (`womd_resolved.json`, written by `config_pilot.py` [C42] under `cl211_logs/shards/<shard>/` [C43]); the AutoBot identity list whose full SHA-256 is on line 10 of addendum 02, prefix `9ca2b31f` [C44]; the reconversion environment `env_stage0_py39_plan2` [C45].
   - That the new directories of section 8 do not exist yet.
   - From these readings: a peak-space estimate and a pause line for 142 `/tmp3`, 241 `/mnt/evo` and the PC relay disk if used; a memory reserve on 142; the number of writer processes you will start with. Give the basis of each. The 243 limit and the 241 pause line of earlier builds do not carry over [C46].
   - The acceptance plan of section 5, its digest recorded before the first run on any host; your scripts (config audit, writer wrapper, comparisons, identity extraction, transfer, repack check) with digests, rehearsed on stand-ins on the PC where they can be.
   Deliver phase A (section 6) and stop.

**Phase B (after the reviewer's written acceptance of phase A reaches you, not before; that record may add read paths found at step 1).**

2. 241: r3 section 1.4 item 3 [C04]: `TRAIN_SHARDS_v1.txt` by its full digest; the raw hash list `SHA256SUMS_RAW_TRAIN.txt` against the digest recorded in the registration, recomputed for the 100 shards [C47]; `converted_v2` against CL211's per-file manifest; one reconversion of shard 00008 into the new 241 directory with the registered tool and environment, `PYTHONHASHSEED=0`, no `tracks_to_predict`, byte-identical to `converted_v2/00008` [N01].
3. Relay the 100 converted shards from 241 to 142 through the PC: a per-file digest list made on 241, every file checked on 142 [N01].
4. 142: import and one-scene native preprocessing of the verified 00008 in the training environment; if that cannot run, stop [N01].
5. 142: shard 00008 into two empty output roots by two independent processes; `0.h5` byte-identical, `file_list.pkl` identical after unifying the path prefix, not sorted [N01].
6. 142: all 100 roots once; the full run's 00008 equal to the two independent copies [N01].
7. Identity and counts, r3 section 1.4 item 6 [C04]: identity keys from the actual records of both caches; the AutoBot keys extracted on 241 from `cache_v2` (training-split futures are training data); what crosses hosts is key lists, not tensors [C77]; the reference list verified by its full digest first [N01].
8. lzf lossless repack per root, then the formal training entry reads all 100 lzf roots in shard order (r3 section 1.4 items 5 and 6) [C04]. The raw cache is kept until the three seeds finish training [C48].
9. Deliver phase B (section 6) and stop.

Throttle and pauses (phase B, on 142): if the MTR nuPlan step-time median rises more than 10% above its baseline, or the certificate throughput falls more than 10% below its baseline, reduce the number of writer processes or pause; the 10% figure is the one CL722 supplement 06 used for the nuPlan build relayed to 142 [C49]. With no valid baseline, stop and report [N01]. Pause when a disk falls below its accepted line or 142 available memory below the accepted reserve. On 241 a single shard is reconverted and the shards are read and sent; follow 241's current guards there, not the 142 baselines [N01].

Running: long steps run detached with per-root receipts and resume from them after an SSH drop, not from zero. Set `TMPDIR`, `MPLCONFIGDIR`, `XDG_CACHE_HOME` and `TORCH_HOME` under the new directories, as CL211 did [C50]. Write nothing on 142 `/home`, which had 90,847,379,456 B free (100% used) at the executor reading of 2026-11-30 20:49 [C51][C52]. Run reads and writes at nice 19 and ionice best-effort level 7, as the CL465 relay did [C53], not in the idle class; one thread per process for OMP and BLAS, as CL211 did [C54].

CL211's scripts are not run in place: their paths point at `converted_v2`, `cache_v2` and `cl211_logs` [C43]. Reuse them as copies with every write path moved under the new directories, and deliver each copy's diff against the original [N01].

## 5 Acceptance: properties (you write the plan)

| # | Property | Protects | A check of it must fail when [N02] |
|---|---|---|---|
| P1 | The 100 raw shards are the registered ones: shard list by full digest [C70]; raw hash list digest as registered [C70][C47]; per-file recompute equal [C70] | training population | one serial in a copy of the list is changed; one raw file's digest differs |
| P2 | `converted_v2` on 241 equals CL211's per-file manifest [C71] | conversion source | one file digest in a copy of the manifest is altered |
| P3 | 00008 reconverted with the registered tool, environment and hash seed is byte-identical to `converted_v2/00008` [C72] | conversion determinism, target branch | the reconversion runs without `PYTHONHASHSEED=0`, or one byte differs |
| P4 | Every converted file on 142 has the digest listed on 241 [C73] | relay integrity | one chunk or file is truncated |
| P5 | Writer config differences are exactly those of section 3 item 3, against both baselines [C74]; resolved values as section 3 item 2 [C74] | writer config | one extra key changed (for example `max_num_roads` left at 256, or `past_len` changed) |
| P6 | Native writing through the bound tree: `trajectory_filter` called once per scene [C75][N01]; scenes skipped only for the two registered exceptions [C75][C40]; bound-tree locations equal the registration's [C75] | target rule, skip rule | an injected third exception does not stop the run; a moved location is not detected |
| P7 | Two independent 00008 writes identical (`0.h5` bytes; `file_list.pkl` after prefix unification, unsorted); the full run's 00008 equal to them [C76] | write determinism | two entries of `file_list.pkl` swapped (a sorted comparison would hide it) |
| P8 | Per root, the Wayformer identities and their multiplicities equal the AutoBot reference; the reference passes its full digest first [C77][C44]; unmappable keys stop [C77] | comparability gate (owner kept it [C55]) | one target swapped in one root with counts unchanged; one duplicate |
| P9 | lzf repack lossless: per root, element-wise zero difference including shape and dtype, aligned by record key; each lzf `file_list.pkl` equal to its raw root's after root-prefix unification, unsorted [C78] | training input equals the written cache | one element changed; two `file_list.pkl` entries swapped |
| P10 | The formal training entry reads all 100 lzf roots in shard order [C79]; total equals the per-root sum [C79]; no `file_list.pkl` points to a raw root [C79][N01]; no truncation, no missing root [C79] | what training will read | root 100 omitted; one root's list pointing at the raw cache |
| P11 | Isolation: no evaluation path read; no GPU visible to build processes; no write outside the write paths; `converted_v2`, `cache_v2`, `cl211_logs` and `raw/training` unchanged (manifests before and after) [C80] | constraints 1, 5, 6 | a stand-in write outside the write paths is not refused |
| P12 | Resource rules: accepted disk lines, memory reserve and the 10% throttle acted on [C81][C49] | 08 certificate, MTR nuPlan | a stand-in free value below the line does not pause |
| P13 | Counts reported: raw and kept scenes, targets, per-root and total records, steps per epoch at batch 128, updates in 150 epochs, ratios against Wayformer nuPlan (705,832 samples; 5,515 steps per epoch) [C56][C57][C82] | module line 13 [C58] | a total that differs from the per-root sum |

Your acceptance plan has one row per property: the check script (path, SHA-256), the value it compares against and where that value comes from (governing text; observed output may set formats), one case that must pass and one single-field violation that must fail [N02]; its digest recorded before the first run [N01]. Add up to three rows "properties not listed", each naming the loss it prevents [N01].

## 6 Deliverables

- Phase A, under `T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\`: raw step-1 outputs with their SSH log numbers; the proposed lines, reserve and process count with their basis; the acceptance plan and its digest record; the scripts with digests and their rehearsal outputs; a short report whose claims block passes commit_gate. Then stop.
- Phase B, under `T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\`: per-step receipts with start and end clock times (the schedule uses them); manifests of the converted copy, the raw roots and the lzf roots; every comparison receipt; both identity lists with digests; the counts of P13; the entries the training registration will bind (UniTraj tree, training entry, writer scripts, `wayformer.yaml`, `config.yaml`, the ordered list of the 100 lzf roots and its digest); the resource log (df, free, throttle actions); the agents' scope record if agents were used; a report whose claims block passes commit_gate. Stop after delivery. No training follows from this dispatch.

## 7 Authorisation and boundaries

- Engineering problems are solved inside the constraints and logged afterwards. Run `nvidia-smi` first. Do not touch other users' processes, the 08 certificate or its audit, CL807, or MTR processes. No sudo. Stop per the discipline's stop classes, and stop and ask when unsure whether a stop class is touched [N01].
- commit_gate refusals of your own undelivered draft that concern annotation alone (a missing C or N tag, an untagged expectation word or code assertion, a typed time) are engineering, not discipline A class 6. Add the tag, or reword without changing substance or criteria, re-gate, keep the refused receipt and list the changed lines; a MISMATCH still stops.
- Your own build or deploy script failing on a locator or syntax error before writing anything: continue under a new file name and report both runs. A failed check, test or comparison of the thing delivered, or a failure after something was written: stop.
- A failure of your own harness (self-check, smoke test, stand-in, a check script that cannot run) is settled without a ruling when all four hold: the item judges your tooling and nothing else; a diagnostic printing raw values shows the cause (on the target server when read-only, locally when it starts stand-in processes); the fix is a new file with the reason written first, nothing dropped from the comparison, one rerun, all outputs kept; the next delivery lists it. A parser that misreads saved server output is your own tool: fix it, the values it compares against untouched, rerun once on the saved output, send nothing again. It still stops when the item touches a deliverable, remote state, truth, a registered number or a one-shot step, when the cause stays unknown, when the fix changes what an expectation means, or on a second failure.
- Every check prints the observed value beside the value it compares against. Fault-injection tests write the failure they inject, and its category, into the test before the run. Check free space before writing on a disk other users write to.
- Foreseen failures. Class E (handle, log, continue): an SSH drop or a failed relay chunk (bounded retries, resume from the ledger); a locator or syntax error in your own script before any write. Class A (stop): a digest mismatch of a bound file, or of a relayed file after retry; `converted_v2` against the manifest; 00008 reconversion not byte-identical; the preflight cannot run; an exception outside the two classes, or a moved location; a config key or value outside section 3 item 3; the two 00008 writes differ; identity or multiplicity mismatch, or keys that cannot be mapped; an lzf element or `file_list.pkl` mismatch; the formal-entry read fails P10; a disk line or memory reserve that pausing does not restore; the throttle rule without a valid baseline; a new directory already exists; anything that would touch an evaluation path [N01].
- Check discipline v4 is attached by path and digest [C29].

## 8 Executor-needs manifest

- Hosts and wrappers: 142 through `T5\cl471_wayformer_training\remote\ssh142.py` (`03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d`) [C33]; 241 through `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` (`a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2`) [C34]. 142 cannot reach 241 [C59]; data goes through the PC. A streamed relay that cannot go through a wrapper may follow `xfer_batch.sh` (no PC disk, chunked, digests at both ends, resumable) [C27], with every command and the chunk ledger kept in the task folder.
- New directories: 142 `/tmp3/thsxw_wf/womd_v1/`; 241 `/mnt/evo/thsxw/womd_train/cl992_s3/`; PC `T5\cl992_wayformer_womd_training_package\s3_exec\`.
- 142 state at the last executor readings, for orientation: `/tmp3` had 2,659,377,291,264 B free at 2026-12-06 11:02 [C60][C61]; the 08 certificate was launched at 11:10:48 on the MIG instance [C62]; GPU1 belongs to MTR nuPlan [C63]. Read them again at step 1.
- Local search scope: `T5\cl992_wayformer_womd_training_package`, `T5\cl211_womd_train_repilot`, `T5\cl447_wayformer_train_h5_build\code`, `T5\cl465_a100_repack\remote`, `T5\cl205_womd_training_registration`, `T5\cl202_womd_train_shards`, `T5\cl471_wayformer_training\remote`; no content search at the T5 root.
- Reference for the 00008 rehearsal: AutoBot's single-shard run had 472 scenes and skipped 4 (3 TypeError, 1 IndexError) [C64]; Wayformer's counts are observed, not assumed equal.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, which CL989 also binds. Do not send with the variant.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl211_womd_train_repilot
READ   | pc  | T5\cl447_wayformer_train_h5_build\code
READ   | pc  | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md
READ   | pc  | T5\cl465_a100_repack\remote
READ   | pc  | T5\cl205_womd_training_registration
READ   | pc  | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cache_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cl211_logs
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_s3
FORBID | 241 | /mnt/evo/thsxw/womd_eval
FORBID | 243 | *
FORBID | 118 | *
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 908bd45c34bb48d9f309fba43dedf361a119f6520c760ce2fc07dcc10298ff9b
C03 | line | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | 17 | contains "CL462 接续任务 owns CL788 ledger/certificate production"
C04 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C05 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 53 | contains "AutoBot 的 WOMD `cache_v2` 不删，Wayformer 的 WOMD 缓存在 142 另建，两者并存"
C06 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "S3 不等复核：现在写缓存构建派发交负责人签字放行，与复核并行"
C07 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 28 | contains "按 S3 建的缓存不自动进训练"
C08 | ruling | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6991 | contains "要在5个模型2个数据集上实现"
C09 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C10 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35
C11 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549
C12 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C13 | sha | T5\cl211_womd_train_repilot\REPORT_CL211.md | 61e3335ce009fc6a9a02007304d628ab421a2396ae4a339fb3a3493ae921d83c
C14 | sha | T5\cl211_womd_train_repilot\SHA256SUMS_CL211.txt | 3404f2b29d8f63c73cefcbe8d568a8644d9ab93f0147f613adffa55ec2a2a034
C15 | sha | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 24939c96e1746175188f3bd50d6445a4386b224b161a01d8c51421308905a912
C16 | sha | T5\cl211_womd_train_repilot\full_code\write_native_pilot.py | aac0a3bb9cabe396aaa60e9c0efb7189c3dfad1d8ca07c36f8f9ecfede545456
C17 | sha | T5\cl211_womd_train_repilot\full_code\known_exceptions.py | 3ae622f682e6a365f279c3cc20b3316a1875b9b118554cb5ed1067f93222ed92
C18 | sha | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 89936d53cfd9d1d3ea303b8bc128effe49ac2bb74dca6fd0e85e283d076788c2
C19 | sha | T5\cl211_womd_train_repilot\full_code\run_shard.sh | f7f9da76ca3d29eb47efdc29c6fb27f98ffdec2786eaccb086c3a6b9866b6662
C20 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C21 | sha | T5\cl447_wayformer_train_h5_build\code\run_full_wayformer_h5.py | 10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0
C22 | sha | T5\cl447_wayformer_train_h5_build\code\wf_native.py | cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db
C23 | sha | T5\cl447_wayformer_train_h5_build\code\verify_full_h5_wf.py | 4ee245354d878e57c6d6a76362446b16cd86826189aa460f75a5479a5bdf055f
C24 | sha | T5\cl465_a100_repack\remote\repack_h5.py | cea427f39f6def8c90ac568f397322e46f2271fae801f11c390192e4479362d7
C25 | sha | T5\cl465_a100_repack\remote\verify_repack.py | e091cd6c48574beb944731b507743000c011a6bcb58f00217865258e91671609
C26 | sha | T5\cl465_a100_repack\remote\ds_compare.py | 55cca927fe134519c37e1e93cbfa19e3f70a94c6bf083f0f6a06da154752efd8
C27 | sha | T5\cl465_a100_repack\remote\xfer_batch.sh | 1e89a2caec8e3ece4b831f7804581059faa89a97ae50e19e68de05aeff888f2c
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 7 | contains "/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b"
C29 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 7 | contains "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch"
C31 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "/mnt/evo/thsxw/womd_eval/raw/validation/"
C32 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "评估分片不离开 241"
C33 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C34 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C35 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "原始配置逐键仅变更 cache_path、exp_name、h5_path_map、output_dir、run_identity、train_roots、write_domain"
C36 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "差异只限 cache_path、train_data_path、max_data_num、starting_frame、exp_name"
C37 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 200 | contains "`max_num_agents` 15→32（K）、`max_num_roads` 256→384（地图容量）、`max_points_per_lane` 20→30（地图容量）、`model_name`"
C38 | line | T5\cl211_womd_train_repilot\full_code\run_shard.sh | 3 | contains "export CUDA_VISIBLE_DEVICES=''"
C39 | line | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 26 | contains "cfg=E.resolve_model_config(rt,new)"
C40 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "只接受两类已知异常"
C41 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 73 | contains "完整逐文件清单、校验与删除日志留在 241 的 cl211_logs"
C42 | line | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 43 | contains "('womd_resolved.json',b)"
C43 | line | T5\cl211_womd_train_repilot\full_code\paths_cl208.py | 8 | contains "P=LOGROOT/'shards'/SHARD"
C44 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 10 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C45 | line | T5\cl211_womd_train_repilot\full_code\run_shard.sh | 13 | contains "/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B convert_training_pilot.py"
C46 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 59 | contains "两者都不移植到 142"
C47 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 30 | contains "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
C48 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 28 | contains "原文件保留在 142 与 243 直到三颗训练结束"
C49 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3003 | contains "步时中位数升超 10% 就降速"
C50 | line | T5\cl211_womd_train_repilot\full_code\run_shard.sh | 7 | contains "runtime/tmp"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 7 | contains "90847379456 100% /home"
C52 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 8 | contains "2026-11-30T20:49:48+08:00"
C53 | line | T5\cl465_a100_repack\remote\xfer_batch.sh | 29 | contains "nice -n 19 ionice -c2 -n7"
C54 | line | T5\cl211_womd_train_repilot\full_code\run_shard.sh | 4 | contains "export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
C55 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "同意保留训练目标身份闸"
C56 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "nuPlan 为 705,832 个"
C57 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | contains "每个 epoch 3,801 步（nuPlan 5,515 步）"
C58 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 13 | contains "用正式训练入口读取全部根"
C59 | line | T5\cl463_a100_survey\REPORT_CL463.md | 11 | contains "142 连 243、241、139 的 22 端口都超时"
C60 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "2659377291264"
C61 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 6 | contains "2026-12-06T11:02:25.796+08:00"
C62 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 23 | contains "launched at 11:10:48.269"
C63 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3873 | contains "GPU 1 归 MTR 的 nuPlan"
C64 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "单分片实测：4/472 跳过（TypeError 3、IndexError 1）"
C65 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 38 | contains "`TRAIN_SHARDS_v1.txt` 的 100 个分片"
C66 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "`only_train_on_ego = False`"
C67 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 11 | contains "`PYTHONHASHSEED=0`"
C70 | plan | S3.P1
C71 | plan | S3.P2
C72 | plan | S3.P3
C73 | plan | S3.P4
C74 | plan | S3.P5
C75 | plan | S3.P6
C76 | plan | S3.P7
C77 | plan | S3.P8
C78 | plan | S3.P9
C79 | plan | S3.P10
C80 | plan | S3.P11
C81 | plan | S3.P12
C82 | plan | S3.P13
N01 | nocode | a requirement on the executor or the reviewer's plan, not an assertion about what existing code does
N02 | nonacceptance | names the column of must-fail cases or the format of the executor's plan; the cases themselves are written in that plan
```
