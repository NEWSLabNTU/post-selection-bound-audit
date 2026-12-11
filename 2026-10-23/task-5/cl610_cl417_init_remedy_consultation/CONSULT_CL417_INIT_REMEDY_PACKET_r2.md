# Consultation packet CL610 r2: the unmeasured initial weights of the CL417 exposure retraining — is the proposed remedy (CL602) sufficient, and is there a stronger one?

Written 2026-11-23, clock read 19:51 (UTC+08:00), by the reviewer session that took over the CL417 line (not the session that designed the remedy). This revision replaces `cl610_cl417_init_remedy_consultation\CONSULT_CL417_INIT_REMEDY_PACKET.md` (`ea042ffc…`), which was never sent to a consultant; it applies the findings of an independent neutrality check (`NEUTRALITY_CHECK_CL610_CODEX.md`, `2d82ddbe…`; the disposition of each finding is in `DISPOSITION_NEUTRALITY_CHECK_CL610.md` in the same folder). The same packet goes to two consultants, who answer independently.

Every fact carries its source (`file:line`, or a raw output with its SHA-256). Paths are relative to `D:\Codex\2026-10-23\task-5\`. Digests of all cited files are in Appendix B, recomputed on the user's PC at writing. "Executor's reading" marks a number the executing session reported from the server (241); the reviewer does not connect to servers. "Ledger" means the excerpt file named in Appendix B (verbatim entries of the reviewers' hypothesis ledger).

## 1 Context

- The project audits fixed-budget agent selection for trajectory prediction (AutoBot on nuPlan). Three formal AutoBot models (seeds 20261006, 20261007, 20261008) exist and are read-only (design lines 204-212).
- The **exposure test** (frozen design `cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`) retrains AutoBot twice from the formal training pool. **M_X** deletes the training vehicle-days of block X (IDs 12, 16, 17, 26, 38) plus the vehicle-day 2021.06.14_veh-35 on an X dev date; **M_Y** deletes block Y (IDs 35, 47) plus two vehicle-days on Y dev dates (design lines 98-99, 109-112). Both arms are evaluated on the same dev windows and compared by the paired equal-block estimator e = (e_X + e_Y)/2 (design lines 126-135).
- Design line 90 names the identified object ("the fixed-fit comparison of these two joint deletion tables") and lists what may change together with the deletion: "日期、训练录制组成、保留样本、训练顺序与更新步数可随删表一起改变".
- Design line 116 (verbatim): "首对种子同为 20261007，同种子初始化、数据顺序种子、正式 AutoBot 配置、100 epoch 及正式 lineage 规则，取末 epoch。逐键比较配置，列出必需差异（过滤清单、派生样本／步数、run 身份与输出路径），另核实际初始化、软硬件及数据顺序。" Line 250 (P2) lists "比对训练入口、配置、初始化、设备／软件及 lineage". The design does not say how the actual initialisation is to be verified.
- The paper sentence the remedy is meant to support is stated in two reviewer documents (not in the design): CL602 line 11, "the two arms of the exposure test start from the same initial parameters, verified by measurement"; CL526 line 7, that the exposure test compares the models produced by the two deletion tables and presupposes no difference between arms beyond the required differences of design 5.3, initial weights being one of them.
- Constraint from the user (who decides): on 2026-11-23 he refused to accept an inference in place of the measurement of the actual initialisation, and stated that the reviewer's error must be remedied, not paid for with a weaker result or claim (ledger 14:51, 19:10). His target venue is a top ML conference (user's statement; no file).

## 2 History

1. 2026-11-20: the design was frozen with line 116. The reviewer did not check whether the formal flow keeps initial weights (`cl602...:9`).
2. It does not: the registered entry (`cl417_exposure_retraining\checks\20261123_cl574\records\decoded_01\train_entry.py`) writes `initial_model_state.pt` only when `flow == 'segment'` (lines 845-850); the formal runs use the `train` flow.
3. M_X v2, the formal M_X run now training, was sent to 241 on 2026-11-21 at 22:03:52 (`cl581...ADDENDUM_01...:28`); its configuration had been launched twice before (section 3.1). The gap surfaced on 2026-11-22 at 22:33 (ledger 22:39).
4. Steps since then:
   - CL520 (11-22), a derivation from four inputs; voided by CL526 (`cl526_cl417_cpu_rebuild\RULING_CL417_CPU_REBUILD.md:9-16`): `resolve_model_config` passes `exp_name` and `cache_path`, which differ between arms, into the model's config (`train_entry.py:313-321`); and CPU instruction dispatch is a fifth input — on 241, same seed and code, `ATEN_CPU_CAPABILITY=default` gave initial weights `8ee995c7…`, while `avx2` and the default dispatch, with or without CUDA initialisation, gave `d19ee90c…` (`cl117_port_entry\REPORT_CL117.md:79`; seed-20261006 configuration).
   - The `segment` flow was examined and found not usable (section 5).
   - CL526 (11-22): CPU rebuild of the initial model for three configurations (section 3.2).
   - CL587 (11-23): read-only comparison of the existing launches of M_X's configuration (section 3.1).
   - 11-23 19:03: the reviewer proposed reading line 116 as satisfied by the CL587 and CL526 results plus a stated inference; the user refused (ledger 19:10). That release file was never sent.
   - CL602 (11-23 19:10): the remedy under consultation (section 4; full text in Appendix A). Sent to the executor at about 19:2x per the handoff (`cl603_cl417_handoff\HANDOFF_CL417_2026-11-23_1929.md:42-47`); nothing delivered at the time of writing.

## 3 What has been measured

### 3.1 CL587: comparison of three launches of M_X's configuration on 241

Raw output: `cl417_exposure_retraining\checks\20261123_cl587\records\send_01\mx.stdout.txt` (`cfcfe3a2…`). Report: `cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md` (`509c43cc…`).

Launches, all by the registered job and entry on 241, card bus `00000000:04:00.0`: start check **b1** (11-20 20:43, 64 steps), formal **v1** (11-20 21:17, stopped 11-21 about 17:55), formal **v2** (running) (`cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md:11`). v1 and v2 differ in config only in paths and identities (76 entries, `cl417_exposure_retraining\launch\CONFIG_DIFF_restart_r2.json`; `cl589_cl417_cl587_e5_ruling\RULING_CL417_CL587_E5.md:14`) and read the training data from different directories.

| Check (expectation fixed before the run: `cl587...:44-50`; E5 replaced by E5′ before any result: `cl589...:9-15`) | v1 vs v2 | b1 vs v2 |
|---|---|---|
| E1 `seeded` event: seed and Python, NumPy, torch state digests | equal 4/4; torch `38f702ea38370770e84faa1415fb8182ded3aa978afc4c9266a375fc91c93b72` | equal 4/4 |
| E2 `dataset_built` manifest digest and sample count (529,498); `shuffle_trace` NumPy state and calls | equal 4/4 | equal 4/4 |
| E3 step rows: `loss_hex` (the loss tensor's bytes in hex), `lr_hex` (`float(lr).hex()` strings), `scheduler_states`, `indices_count` (`train_entry.py:515-522`) | 16,478 of 16,478 rows equal (epoch 1 batch 0 to epoch 4 batch 4,066) | 64 of 64 |
| E4 exposure rows (sample indices per batch) | 16,478 of 16,478 | 65 of 65 |
| E5′ checkpoints by the registered `deep_compare`, with its `VOLATILE_PATHS` (`cl117_port_entry\rev11\src\compare_runs.py:23`: `run_id`, `branch_id`, `root_id`, `checkpoint_name`, `resume_origin` of `cl89_meta`) | epochs 1, 2, 3: the only difference path is `$.cl89_meta.binding_config_sha256` (excused before the run, `cl589...:12-14`) | not compared: b1 has no checkpoint |

A checkpoint holds `state_dict`, `optimizer_states`, `lr_schedulers`, `epoch`, `global_step`, `cl89_rng` (Python, NumPy, torch CPU, torch CUDA when on CUDA, loader generator) and `cl89_meta` (`entry_checkpoint.py:33, 45-51, 248-254`). The excused hash covers the config minus `BINDING_OUT` (`entry_checkpoint.py:34-38, 336-343`); its v1/v2 inputs that differ are names and directories (`cl589...:14`). Not compared: v2 beyond row 16,478 and its checkpoints of epochs 4-63; the manifest files' bytes (E2 compares the digest the entry recorded); `timing_rank0.jsonl` (`REPORT...:56-60`).

Reading fixed before the run (`cl587...:54-56`, with E5′ for E5 per `cl589...:13`): if E1-E4 and E5′ hold with K at least one epoch and at least one checkpoint compared, "the paper may say M_X's initial parameters are those the registered configuration produces, as a measured fact for these launches"; if E1-E4 hold without a common epoch, the statement is limited to identical losses over the first K steps. The report says the first case occurred for v1-v2 (`REPORT...:18`). The reviewer's later gate (`cl601_cl417_replication_gate_and_my_release\GATE_CL417_CL587_REPLICATION_2026-11-23.md:33-36`) reads the result as two measurements (identity of the launches; their seeded states equal those of the CPU rebuild) plus one inference (M_X's actual initial weights equal the rebuilt weights). Both readings are the reviewer's.

### 3.2 CL526: CPU rebuild of the initial model for three configurations

Verdict: `cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt` (`8d8b53b2…`; line 67 `RESULT PASS part=AB checks=54 failed=0`).

- Program `cl117_port_entry\sandbox\diag_init.py` (`76178c94…`), `nocuda` variant: the entry's order (strict determinism, matmul precision, seeding, `resolve_model_config`, `build_model`), then save and per-parameter digest; no CUDA call, no dataset, no forward pass (`cl526...:25`).
- Environment: `CUDA_VISIBLE_DEVICES=""`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `PYTHONHASHSEED=20261007`, both CPU dispatch variables unset (verdict lines 11-13, 27-29, 43-45).
- Configs: formal seed 20261007 (full pool), M_X v2, M_Y. For each: seeded torch state equal to M_X v2's recorded `38f702ea…` (lines 14, 30, 46); `param_bytes_sha256 b8b01e0d7ce9d9a52f36a9d26d915be77ddb3bd0b0f13e132b301bf4a904679e`, `initial_model_state_sha256 24bee786…`, `torch_state_after_model 5c768ec57c47cd77882b0424a4ae6b99e917aaeca4a02e984e81834b6cea244f`, `cpu_capability AVX2`, `torch 2.11.0+cu128`, `num_threads 24` (lines 16, 32, 48); parameter digest, state digest, capability, torch version and thread count pairwise equal (lines 52-66).
- CL526 classes this as a reconstruction, not the weights the trainings used (`cl526...:43`).

### 3.3 The real M_X run: configuration and what it recorded

- Payload `cl417_exposure_retraining\launch\out_r2\241\00000000_04_00.0\cl417-mx-s20261007-v2\job_payload.json` (`6ea5b9af…`): `accelerator gpu`, `devices [0]`, `gpu_bus_id 00000000:04:00.0`, environment `CUDA_VISIBLE_DEVICES=1`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `PYTHONHASHSEED=20261007`, `PYTHONPATH` (two repository paths); `precision 32-true`; `float32_matmul_precision medium`; batch 128; `drop_last False`; 4 loader workers; `samples 529,498`; `corun.min_free_mib 16384`; `wait.limit 86400`.
- In the real entry, CUDA is initialised before the model is built: `check_gpu_bus` (`train_entry.py:381-394`, called at 693) reads CUDA device properties when `accelerator` is gpu; the model is built at 699.
- M_X's job environment, read 11-23 13:59 (raw output `cl417_exposure_retraining\checks\20261123_cl574\records\send_01\query.stdout.txt`, `ca1880a6…`; reviewer's parse in `cl581...ADDENDUM_01...:38`): no variable with OMP, MKL, BLAS, NUMEXPR, CUDA, PYTHON, LD_, TORCH, KMP, ATEN, NVIDIA, TMP, MALLOC, GOMP, CONDA or VIRTUAL in the job; the entry process adds `CUBLAS_WORKSPACE_CONFIG`, `CUDA_DEVICE_ORDER`, `CUDA_VISIBLE_DEVICES`, `PYTHONHASHSEED`, `PYTHONPATH` and `CL94_LAUNCH_RECORD`. The job drops `ATEN_CPU_CAPABILITY` and `MKL_CBWR` from the entry's environment (`job_formal_local.py:924`, keys at 1014). The CPU dispatch actually used at M_X v2's start was not recorded (`cl417_exposure_retraining\checks\20261122_cl521\report_cl521_body.md:104`; `cl526...:43`).
- Random states the real run recorded around model construction: the `seeded` event, before the model is built (`train_entry.py:690-691`); after the model is built, `build_data` (called at 700) records `numpy_state_before_build` in the `shuffle_trace` event (`train_entry.py:552, 557`), which for M_X equals the seeded NumPy digest `af0b88a4…` (`mx.stdout.txt` B_EVENT lines). No torch random state after model construction is recorded by the real run; the rebuild records one (`torch_state_after_model`, section 3.2).

## 4 The remedy under consultation (CL602)

Full text in Appendix A. It is a proposal; nothing has been built or run. Its procedure, per arm (M_X, then M_Y):
- launch the registered entry once more on 241 under a new run identity, configuration changed only in names and directories (line 17);
- record the parameters after the model is built and before the first training step (digest in the rebuild's format, and the state file), from outside the entry, e.g. by wrapping the module-level `run_fit` (lines 18; `train_entry.py:411, 853`);
- train one epoch and end by the registered controlled stop, so that the replay writes its own epoch-1 checkpoint (line 19);
- compare the replay with the arm's real run by E1-E4 over the epoch and E5′ at epoch 1; the recorded digest with the rebuild's; M_X's replay digest with M_Y's (lines 20-23).

Its own argument for why this measures the real runs, and what it says stays unmeasured, are at line 25; its plan for M_Y (whose real run has not started) at line 27; its constraints at lines 38-43; the items its author lists as unchecked at line 34 (five items; the handoff note says "four"); its proposed timing at line 47 (after M_X v2 ends, before M_Y's installer is released). Approval status: design, build and local test only (line 5).

### 4.1 Code facts bearing on CL602 (checked by this reviewer)

- Entry order (`train_entry.py`): strict determinism and matmul precision (688-689); `seed_all` and the `seeded` event (690-691); allocator limit (692); GPU bus check, which initialises CUDA (693); `resolve_model_config` (695); model built (699, in the branch taken unless `--stop-after trainer`; the other branch, 701-702, builds a model only for an optimiser check); dataset built (700); `dataset_built` event (705); loader generator seeded (714-715); loader built (719); lineage `run_start` row (813-816); the formal branch refuses `max_epochs` other than 100 (823-825) and arms the stop watch (826-829); trainer constructed (837); `assert_strict` (842); segment-only save (845-850); `run_fit` (853), a module-level function (411-413). CL602 line 31 describes 702 as "a second model for the optimiser check"; that line is not reached in a `train` run.
- `run_id` and `branch_id` are generated at start by `uuid4` (`train_entry.py:674-675`).
- How the job starts the entry (`job_formal_local.py:927`): `[interpreter, -B, -I, -S, <deploy dir>/entry_launcher.py, --mode, ..., --config, ..., --config-sha256, ...]`. The launcher (`entry_launcher.py`, `efbefcc9…`) checks the config digest (110-112), the four bound `.pth` files (118), the digest of every entry code file bound in the config's `entry_code_sha256` (92-99, 119) and the required environment (120), then replaces itself with the bound interpreter running the entry script (126, 133). The payload also binds digests of imported library files (`common.bound_import_sha256`).
- Controlled stop (`entry_stop.py`): read only at complete epoch boundaries, after that epoch's checkpoint is saved (docstring 4-8; `at_epoch_boundary` 137-161); effective only if it names this run's `run_identity`, `run_id` and `branch_id` (111-123); a request present at start refuses the start (58-59; also the job, `job_formal_local.py:901-902`). The job maps exit 12 to `controlled_stopped` (`job_formal_local.py:770`).
- Card gate (`job_formal_local.py:288-304, 314-317`): stop states are tested first — query failure, card mismatch, MPS process, compute mode, a process of this account on the target card (`own_process`), unknown owner — and any of them ends the job `stopped_card`; only if none applies is free memory compared with `min_free_mib` (16,384): enough starts the run, short waits (`free_short_wait`, up to `wait.limit`). CL602's constraint at line 39 allows a replay beside M_X v2 if measured numbers show both fit; with M_X v2 on the card under the same account, the registered job's `own_process` state applies first.
- Card binding: both arms' payloads bind `gpu_bus_id 00000000:04:00.0` and `rulings.gpu_bus_allowed [00000000:04:00.0]` (M_Y payload `...\cl417-my-s20261007-v1\job_payload.json`, `b409de77…`); the entry refuses another logical-0 bus (`train_entry.py:393-394`).

### 4.2 Checks already planned at M_Y's launch (independent of CL602)

From CL526 line 45 and the M_Y evidence inventory (`cl574_cl417_my_prelaunch\EVIDENCE_CL417_MY_2026-11-23.md:12-14`): the arm's start script records the two CPU dispatch variables and torch's CPU capability in the entry's interpreter minutes before the start; reruns the CPU rebuild for M_Y's config in the launch environment and stops if its digests differ from the 11-22 values; after the start, M_Y's `seeded` event is compared with M_X v2's. Planned addition (void release file, carried in `cl601...\ADDENDUM_02_WALK_EVIDENCE_CL417_MY_2026-11-23.md:35`): a CL587-type comparison of M_Y's start checks against the first rows of M_Y's formal run.

## 5 Approaches considered so far, and their status

| Approach | Status and reason | Source |
|---|---|---|
| The entry's `segment` flow, which saves `initial_model_state.pt` | Found not usable (executor's analysis; the reviewer checked the cited lines): the formal branch runs only `train`/`resume` (`entry_config.py:35, 616-617`); seed 20261007 needs `first_seed_lineage_sha256`, which a `server_test` config forces to null, so the seed check refuses (`entry_config.py:402-408, 463-468`, called at 508); it would need six keys changed outside the allowed set (`run_phase`, `formal_run_application`, `controlled_stop`, `first_seed_lineage_sha256`, `preregistered_recovery_reasons`, `test_application`), and even with those the seed check still refuses unless the seed itself is changed to 20261006, which defeats the purpose; the save comes after the whole dataset is built (700) and is followed by `run_fit`, and `segment.max_epochs` must be a positive integer (`entry_config.py:109-110`), so at least one step would run. No existing segment record with seed 20261007 was found (0 of 29 run records on 241 and 243; the 241 sweep hit its time limit and is incomplete) | `cl417_exposure_retraining\checks\20261122_cl521\report_cl521_body.md:35-57, 59-98` |
| Derivation from four inputs (CL520) | Voided (two differing config keys reach the model constructor; CPU dispatch is a fifth input) | `cl526...:9-16` |
| Change the entry to save initial weights | Not adopted in CL520: the two arms would run different code | `cl520_cl417_initial_weights\RULING_CL417_INITIAL_WEIGHTS_AND_CONTINUE.md:32` |
| CPU rebuild as the evidence | Done (3.2); classed as a reconstruction | `cl526...:43` |
| CL587 + CL526 + a stated inference | Refused by the user | ledger 19:10 |
| Retrain M_X, capturing initial weights | Not evaluated. It appears once, as "被否的做法", in the ledger entry about a release draft that was never sent and is void; the reviewer found no evaluation of it in the files listed in Appendix B or the ledger excerpt | ledger 14:38 |

## 6 Numbers

| Quantity | Value | Source |
|---|---|---|
| Samples, steps per epoch, total steps | M_X 529,498 → 4,137 per epoch at batch 128 without `drop_last` (ceil(529,498/128)), 413,700 for 100 epochs; M_Y 526,206 → 4,111 per epoch, 411,100 | payloads (3.3); `EVIDENCE...:15` |
| Checkpoint size | 18,228,455 bytes (v1 epochs 1-3; v2 epochs 1-15); 18,228,519 bytes (v2 epochs 16-63) | `mx.stdout.txt` A_CKPT lines |
| Other files of one run | v1: step log 7,580,809 B and exposure log 15,456,960 B for 16,478 rows; `sample_manifest.jsonl` 107,199,991 B | `mx.stdout.txt` A_FILE lines |
| M_X v2 progress | 240,570 steps at 14:19 (executor's reading, ledger 14:28); 264,654 at 18:50:20 (`REPORT...:36`) | |
| M_X v2 estimated end | about 11-24 22:30-22:50 (UTC+08:00). **Estimate**: linear from the two readings above (about 5,330 steps/h; 149,046 steps left), assuming the card's other load stays as it was. M_X v2 will then have run about 3.0 days since it was sent | arithmetic |
| One epoch | about 43-52 min of training at 0.62-0.75 s/step (executor's readings, ledger 11-22 20:49), about 47 min at the 14:19-18:50 average; plus about 6-7 min before the first step (executor's estimate, `report_cl521_body.md:91`). Estimates | |
| GPU 1 (bus 04:00.0, RTX 5090, 32,607 MiB) | 25,065 MiB used at 18:50:20 (executor's reading, `REPORT...:38`); M_X's entry 10,258 MiB in the per-process reading of 13:59 (`REPORT...:66`) and in the nvidia-smi table at 18:45:43 (`mx.stdout.txt`); estimated free once M_X ends about 17,800 MiB against the gate's 16,384, a margin of about 1,400 MiB that depends on other accounts | |
| GPU 0 | 20,915 of 32,607 MiB used at 18:45:43, five compute processes; outside the payloads' bus binding | `mx.stdout.txt` |
| M_Y | not started; its installer (watcher v4 starts M_Y only after M_X ends successfully) is not released | handoff line 23; ledger 11-22 20:49 |

## 7 Constraints on any proposal

- No truth, label or score is read; no step may append to the dev truth access log while another line's run (CL286) is active (handoff line 74).
- M_X v2 is not signalled, slowed or modified (`cl602...:39`; handoff line 74).
- The three formal models and their artefacts are read-only (design 5.8).
- The design is frozen (design line 3); its clauses are not changed after results are seen.

## 8 Questions

Answer each with your reasoning. Where you disagree with a premise of this packet, say which and why.

1. Can what CL602 measures support the sentence "the two arms start from the same initial parameters, verified by measurement"? At which step is its argument weakest?
2. Is there a stronger approach that does not require retraining M_X? Describe it concretely enough to be executed.
3. If you think M_X must be retrained, or that both arms must be (re)started symmetrically with a recording, give the reasons and the cost (use the numbers of section 6).
4. In what ways could an added recording point change training without being detected by E1-E4 and E5′?
5. Is one epoch enough? Should the replay be longer or shorter, and why?
6. How should this item be disclosed in the paper, for each outcome you consider possible?
7. Which facts does this packet lack that you needed?

## Appendix A. CL602, full text (verbatim; its title and statements are the proposer's, under consultation)

~~~~~~~~markdown
# CL602: measure the initial weights in a replay that reproduces M_X bit for bit (and the same for M_Y). Design and build now; no GPU launch yet

Clock read before writing: 2026-11-23 19:10 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md` (`509c43cc6e1837448c25900bc3d5e6eb50616117b8d0969111b7ffa0edebc6ae`).

Sending this file approves sections 3 and 4 only: design, build, local test, deliver, stop. **It approves no launch on 241.** The installer of M_Y is still not released. My file `D:\Codex\2026-10-23\task-5\cl601_cl417_replication_gate_and_my_release\RELEASE_CL417_MY_INSTALLER_r2.md` was never sent and is void.

## 0 Reviewer's error, and what this repairs

On 11-20 I wrote "另核实际初始化" into the frozen design (`D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`, `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, line 116) without checking that the formal flow keeps initial weights. It does not (`train_entry.py:845-850` saves them only in the `segment` flow). The lead does not accept an inference in place of that measurement. Your CL587 result (accepted: E1-E4 and E5′ hold for both pairs; my gate record is in the cl601 folder) makes a real measurement possible, because launches of one configuration on 241 are now shown to be bit-identical.

Paper sentence served: the two arms of the exposure test start from the same initial parameters, verified by measurement.

## 1 The measurement (what, not how)

For each arm's configuration (M_X, then M_Y):

1. Launch the registered entry once more on 241 under a new run identity, with the arm's formal configuration changed only in run names and directories (as v1 → v2 was), through the registered job and entry bytes.
2. In that launch, record the model's parameters after the entry has built the model and before the first training step: the per-parameter digest in the format of the 11-22 rebuild (`param_bytes_sha256`), and the state file itself. The entry's bytes are not changed; the recording is added from outside (for example a launcher that wraps the module-level `run_fit`, `train_entry.py:411, 853`, and calls the original unchanged). You own this pipeline: choose the hook after walking the real code, and say why it cannot change any number the run produces.
3. Let it train exactly one epoch and end by the registered controlled stop at the epoch boundary (`train_entry.py:826`; `entry_stop.py:129-159`; job exit code 12, `job_formal_local.py:770`), so that it publishes its own epoch-1 checkpoint.
4. Compare, read-only, with your CL587 tools:
   - the replay against the arm's real run: E1, E2, E3 and E4 over the replay's whole epoch (4,137 rows for M_X), and E5′ at epoch 1;
   - the recorded parameter digest against the 11-22 rebuild's (`D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`, `8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85`; your script reads the value from that file);
   - M_X's replay digest against M_Y's replay digest.

Why this is a measurement about the real runs: the real run's own records (every step's loss bytes over an epoch, and its own epoch-1 checkpoint with weights, optimiser state and random states) are then shown equal to what the measured initial weights produce under the registered procedure. What stays unmeasured, and will be disclosed: the memory of the real M_X process at its start.

For M_Y the real run does not exist yet: its replay can run before the real launch, and the comparison of step 4 against the real M_Y is made after M_Y's first epoch (it replaces section 4 of the void cl601 file).

## 2 Facts I checked on the PC today, and what I did not

- `train_entry.py` (`a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592`, in `checks\20261123_cl574\records\decoded_01\`): the model is built at line 699, a second model for the optimiser check at 702, `run_fit` is a module-level function (411) called once (853); the formal branch refuses any `max_epochs` other than the fixed one (824-825) and arms the stop watch (826); the entry records a bus check (392).
- `job_formal_local.py` (`a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533`): `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}` (770); a stop request already present at start is refused (901-902).
- GPU 1 at 18:50:20 (your reading): 25,065 MiB used, M_X's entry 10,258 of it; about 7,500 MiB free. A second run of this size does not fit beside M_X.
- Not checked by me: whether the entry's own code-digest checks accept an outside launcher; how the stop request must be written and when the watch reads it; the memory a one-epoch run needs; whether the job's card gate (16,384 MiB) applies to the replay; whether the configuration binds the run to GPU 1's bus. These are yours to establish from the code, with `file:line`.

## 3 Scientific constraints (not negotiable)

- No truth, label or score is read. No dev log is touched.
- M_X v2 is not signalled, slowed or changed. **No replay starts on GPU 1 while M_X v2 is alive** unless you show from measured numbers that both fit with room to spare; my reading is that they do not. No replay on another card or host unless you first show from the code that the configuration allows it; a replay that cannot be compared row for row with the real run is worthless.
- The entry, the job and the configuration fields that affect numbers are the registered bytes and values. The difference list between the arm's formal configuration and its replay is produced by script and contains only names and directories, as `launch\CONFIG_DIFF_restart_r2.json` does for v1 → v2.
- The recording must not consume random numbers, move the model, or change any state: show this by the comparison itself (E1-E4 and E5′ equal), which is the test of the hook.
- Expectations are written before any run; nothing is edited after an output is seen.
- Other users' processes and `nvidia-cuda-mps-server` are not touched; no sudo; `nvidia-smi` first in everything sent.

## 4 What to deliver now, then stop

1. A plan: the hook and its justification; the replay's configuration difference list for M_X and for M_Y; how the one-epoch stop is requested; measured or derived memory and time; **when** the two replays can run (my proposal, for you to check against the watcher: after M_X v2 ends and before the installer is released, M_X's replay then M_Y's, then the installer; say what this costs in hours and whether the watcher v4 package needs any change, which I expect it does not); the disk it writes to and how much.
2. The scripts, frozen by SHA, with a local test whose cases and expected lines are written first (the hook on a stand-in entry: digest recorded, rows unchanged against a run without the hook; a hook that perturbs is caught).
3. The comparison scripts: your CL587 builder with only the run table changed, and the digest comparisons of section 1 step 4, each printing observed beside expected.
4. Anything in sections 1-3 that the code contradicts: say so with `file:line` and propose the nearest thing that still measures the weights in a launch shown bit-identical to the real run. Do not weaken the measurement to make it easier.

I read the plan and every script line by line before any launch is approved. Guard against: starting anything on 241's GPUs under this file; reusing a run identity or directory of v1, v2, b1 or M_Y; a hook that edits registered files.

## 5 Discipline

Check discipline v3 and its three application texts stay in force, unchanged:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

Subagents and workflows are allowed as before; an agent's conclusion enters a delivery only after a saved script re-derives it. If any sentence here does not match what you see, stop and ask.
~~~~~~~~

## Appendix B. Sources (SHA-256 recomputed on the user's PC; paths relative to `D:\Codex\2026-10-23\task-5\`)

```text
bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e  cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md
7c0b32d3e25d584a4525536dfb138c241d9f279e45daff86583480b975203153  cl602_cl417_init_capture_replay/DISPATCH_CL417_INIT_CAPTURE_REPLAY.md
4b41fc01a69fd60616680716b586c744c63964376a629313a50506f8b2fedfed  cl526_cl417_cpu_rebuild/RULING_CL417_CPU_REBUILD.md
7d91026ef9bb4a93d482280bd1dbe5a76db58005d006ecfddc658588bbcf47b4  cl520_cl417_initial_weights/RULING_CL417_INITIAL_WEIGHTS_AND_CONTINUE.md
af822036fdd933629e9961cb1f3f6795c2293e0b3072d71a152e9351eb95fb58  cl587_cl417_mx_replication/DISPATCH_CL417_MX_REPLICATION_CHECK.md
f59a33a5f5433b8f763be4ff5883ab4a26a016d3bab87c0c66939e82110f8255  cl589_cl417_cl587_e5_ruling/RULING_CL417_CL587_E5.md
e27a5f3c4cce3f9d59bfa8e818ea7bc81bd941443faaacdd55fe290a8ff65833  cl601_cl417_replication_gate_and_my_release/GATE_CL417_CL587_REPLICATION_2026-11-23.md
509c43cc6e1837448c25900bc3d5e6eb50616117b8d0969111b7ffa0edebc6ae  cl417_exposure_retraining/REPORT_CL417_CL587_REPLICATION.md
cfcfe3a27dee66b89e35671ed9f5d20aee302c935dd90516bd3e512eb308b567  cl417_exposure_retraining/checks/20261123_cl587/records/send_01/mx.stdout.txt
8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85  cl417_exposure_retraining/checks/20261122_cl526/records/rebuild_01/verdict_AB.txt
051187a225676f7e1fec496418f677478a5891065dd4ef199dbeebbbb1ad2ad0  cl417_exposure_retraining/checks/20261122_cl521/report_cl521_body.md
ca1880a69ecd796541b008a6aa2020329a6edf58275faa3b7caa2ec9e4396525  cl417_exposure_retraining/checks/20261123_cl574/records/send_01/query.stdout.txt
7fff7fcd4fb01a9031580a2108637592562a85a8fd1e9f4ae017da575675fb9f  cl417_exposure_retraining/launch/CONFIG_DIFF_restart_r2.json
6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8  cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/job_payload.json
b409de775348d752051ba3f8bc75b8a7191909f7b46d7a53561851e398a6f4e7  cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/job_payload.json
c41155a2b88cba6f318dd6ca363f520ad4cf325e9586905a7b7a333d7c8f4b20  cl574_cl417_my_prelaunch/EVIDENCE_CL417_MY_2026-11-23.md
ee034b884f305045e8020b6a23d7dc6216a972628f60160ff2a09bb00e986467  cl581_cl417_presend_query_accepted/ADDENDUM_01_WALK_EVIDENCE_CL417_MY_2026-11-23.md
ec250405f81dc7eeb004d3b3b1dfecc1f3126854eb03e286791efa432c18cec3  cl117_port_entry/REPORT_CL117.md
76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930  cl117_port_entry/sandbox/diag_init.py
9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5  cl117_port_entry/rev11/src/compare_runs.py
a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/train_entry.py
a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/job_formal_local.py
c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/entry_checkpoint.py
6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/entry_stop.py
b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/entry_config.py
62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/entry_determinism.py
520cf5732261021861ff63688cbf99b60b8457c79c0837984b11110ac61464b0  cl603_cl417_handoff/HANDOFF_CL417_2026-11-23_1929.md
88324a02fb4cc60b958253a329007ff93844e83b514070257135febbcd03975b  cl601_cl417_replication_gate_and_my_release/ADDENDUM_02_WALK_EVIDENCE_CL417_MY_2026-11-23.md
efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884  cl417_exposure_retraining/checks/20261123_cl574/records/decoded_01/entry_launcher.py
2d82ddbec99674ea2bea4a1ba2e9b5af0e252e00e6f9ca5ff189b73e7b422c57  cl610_cl417_init_remedy_consultation/NEUTRALITY_CHECK_CL610_CODEX.md
ea042ffc11ed7705d24fe63f92397d1a2571c44faaa3e283cf8977046d4dd18b  cl610_cl417_init_remedy_consultation/CONSULT_CL417_INIT_REMEDY_PACKET.md
43f0421e225265af422d3bdd4b4b175efdeadf41f27690c96347ac44e9bf64bc  cl610_cl417_init_remedy_consultation/LEDGER_EXCERPT_CL610.md
```
