# Consultation packet CL610: is the remedy for the unmeasured initial weights of the CL417 exposure retraining sufficient, and is there a stronger one?

Written 2026-11-23, clock read 19:37 (UTC+08:00), by the reviewer session that took over the CL417 line (not the session that designed the remedy). One packet, sent unchanged to two independent consultants (Codex, Fable). Please answer independently; you will not see each other's answers before you answer.

Every fact below carries its source (`file:line`, or a raw output with its SHA-256). Paths are relative to the task root `D:\Codex\2026-10-23\task-5\` unless written in full. The digests of all cited files are in Appendix B and were recomputed on the user's PC at the time of writing. "Executor's reading" marks a number reported by the executing session from the server (241) that the reviewer cannot verify (the reviewer does not connect to servers). Where a fact comes from a reviewer record rather than from code or raw output, it says so.

## 1 The research context, in brief

- The project audits fixed-budget agent selection for trajectory prediction (AutoBot on nuPlan). Three formal AutoBot models (seeds 20261006, 20261007, 20261008) exist and are protected.
- The **exposure test** (frozen design `cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`) retrains AutoBot twice from the formal training pool, each time deleting one block of vehicle IDs together with that block's dev dates: **M_X** deletes block X (IDs 12, 16, 17, 26, 38, plus the training vehicle-day 2021.06.14_veh-35 that falls on an X dev date), **M_Y** deletes block Y (IDs 35, 47, plus two training vehicle-days on Y dev dates) (design lines 98-99, 109-112). The two models are evaluated on the same dev windows and compared with a paired, equal-block estimator e = (e_X + e_Y)/2 (design lines 126-135).
- The identified object is "the fixed-fit comparison of these two joint deletion tables" (design line 90). Line 90 also lists what may change together with the deletion: "日期、训练录制组成、保留样本、训练顺序与更新步数可随删表一起改变" (dates, training-recording composition, retained samples, training order and number of updates). Initialisation is not in that list.
- **Design line 116**, the clause at issue: "首对种子同为 20261007，同种子初始化、数据顺序种子、正式 AutoBot 配置、100 epoch 及正式 lineage 规则，取末 epoch。逐键比较配置，列出必需差异（过滤清单、派生样本／步数、run 身份与输出路径），另核实际初始化、软硬件及数据顺序。" (both arms seed 20261007, same-seed initialisation, data-order seed, formal config, 100 epochs; compare configs key by key, list the required differences, **and separately verify the actual initialisation**, software/hardware and data order). Design line 250 (P2) repeats: "比对训练入口、配置、初始化、设备／软件及 lineage".
- **The paper sentence this serves**, as the reviewer files state it: "the two arms of the exposure test start from the same initial parameters, verified by measurement" (`cl602_cl417_init_capture_replay\DISPATCH_CL417_INIT_CAPTURE_REPLAY.md:11`); and, more broadly, "暴露检验比较'两份具体删表产生的模型'；前提是两臂除设计第 5.3 节列的必需差异外没有别的差异，初始权重是其中一项" (`cl526_cl417_cpu_rebuild\RULING_CL417_CPU_REBUILD.md:7`).
- The paper targets a top ML venue. The user (who decides) stated on 2026-11-23: he wants stronger experimental conclusions, not concessions; he will not let the reviewer's errors be paid for by weaker results or weaker paper claims; the error must be remedied (hypothesis ledger, entries 14:51 and 19:10 of 2026-11-23; reviewer record).

## 2 History: how the gap arose (reviewer's error)

1. 2026-11-20: the design was frozen with line 116. The reviewer wrote "另核实际初始化" without checking whether the formal training flow keeps the initial weights (`cl602...:9`).
2. It does not. The registered entry (`cl417_exposure_retraining\checks\20261123_cl574\records\decoded_01\train_entry.py`) saves `initial_model_state.pt` only when `flow == 'segment'` (lines 845-850); the formal runs use the `train` flow. So the actual initial weights of the real runs were never written to disk.
3. 2026-11-21 22:03:52: M_X v2 (the formal M_X run now training) started (`cl581_cl417_presend_query_accepted\ADDENDUM_01_WALK_EVIDENCE_CL417_MY_2026-11-23.md:28`). The gap surfaced on 2026-11-22 22:33 (ledger 22:39 entry), after M_X had trained for about a day.
4. Attempts since then, in order:
   - **CL520 (11-22 22:35), a derivation**: "weights are determined by RNG state, model config, code, torch version". Voided by CL526 (`cl526...RULING...:9-16`) because (a) `resolve_model_config` puts `exp_name` and `cache_path`, which differ between arms, into the config passed to the model constructor (`train_entry.py:313-321`), and (b) CPU instruction dispatch is a fifth input: on 241, same seed and code, `ATEN_CPU_CAPABILITY=default` gave initial weights `8ee995c7…` instead of `d19ee90c…`; with and without CUDA initialisation, and with `avx2`, the result was `d19ee90c…` (`cl117_port_entry\REPORT_CL117.md:79`; that measurement used the seed-20261006 configuration).
   - **The `segment` flow (excluded)**, see section 5.
   - **CL526 (11-22), CPU rebuild**: the CL117 diagnostic `cl117_port_entry\sandbox\diag_init.py` was run on 241 three times, `nocuda` variant, with the configs of formal seed 20261007, M_X v2 and M_Y. Result in section 3.2. The ruling itself calls this "a reconstruction, not the weights the trainings used" (`cl526...RULING...:43`).
   - **CL587 (11-23), replication check of real launches**: section 3.1.
   - **19:03 (11-23)**: the reviewer proposed to the user to read design 116 as satisfied by "two measurements plus one stated inference" (`cl601_cl417_replication_gate_and_my_release\GATE_CL417_CL587_REPLICATION_2026-11-23.md:33-36`). **The user refused** an inference in place of the measurement (19:05-19:07; ledger 19:10). That release file was never sent and is void.
   - **CL602 (11-23 19:10)**: the remedy under consultation (section 4; full text in Appendix A). The user sent it to the executor at about 19:2x; nothing has been delivered yet.

## 3 What has been measured so far

### 3.1 CL587: three independent launches of M_X's configuration on 241 are bit-identical

Raw output from 241: `cl417_exposure_retraining\checks\20261123_cl587\records\send_01\mx.stdout.txt` (`cfcfe3a2…`, 171 lines). Report: `cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md` (`509c43cc…`). Reviewer's gate: `cl601...\GATE_CL417_CL587_REPLICATION_2026-11-23.md` (`e27a5f3c…`).

The three launches, all by the registered entry and job on 241, GPU at bus `00000000:04:00.0`: start check **b1** (11-20 20:43, 64 steps), formal **v1** (11-20 21:17, stopped 11-21 about 17:55), formal **v2** (11-21 22:03, running) (`cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md:11`). v1 and v2 differ in config only in paths and identities (76 entries, `cl417_exposure_retraining\launch\CONFIG_DIFF_restart_r2.json`, counted in `cl587...:20` and `cl589_cl417_cl587_e5_ruling\RULING_CL417_CL587_E5.md:14`); v1 and v2 read the training data from different directories.

| Check (expectation written before the run, `cl587...:44-50`, amended for E5 before any result by `cl589...:9-15`) | v1 vs v2 | b1 vs v2 |
|---|---|---|
| E1 `seeded` event: seed, Python, NumPy, torch state digests | equal 4/4; torch `38f702ea38370770e84faa1415fb8182ded3aa978afc4c9266a375fc91c93b72` (stdout B_EVENT lines) | equal 4/4 |
| E2 `dataset_built` manifest digest and sample count (529,498); `shuffle_trace` NumPy state and calls | equal 4/4 | equal 4/4 |
| E3 step rows (`loss_hex` raw bytes, `lr_hex`, `scheduler_states`, `indices_count`; written at each batch end, `train_entry.py:515-522`) | 16,478 of 16,478 equal (epoch 1 batch 0 to epoch 4 batch 4,066) | 64 of 64 |
| E4 exposure rows (sample indices per batch) | 16,478 of 16,478 equal | 65 of 65 |
| E5′ checkpoints, registered `deep_compare` with its `VOLATILE_PATHS` (`cl117_port_entry\rev11\src\compare_runs.py:23`: run_id, branch_id, root_id, checkpoint_name, resume_origin of `cl89_meta`) | epochs 1, 2, 3: the only difference path is `$.cl89_meta.binding_config_sha256` (excused in advance, `cl589...:12-14`) | b1 has no checkpoint |

What a checkpoint holds (`entry_checkpoint.py:33, 45-50, 248-254`): `state_dict`, `optimizer_states`, `lr_schedulers`, `epoch`, `global_step`, `cl89_rng` (Python, NumPy, torch CPU, torch CUDA when on CUDA, the loader generator), `cl89_meta`. Why the one path differs: `binding_config_sha256` hashes the config minus the keys in `BINDING_OUT` (`entry_checkpoint.py:34-38, 336-343`); its v1/v2 inputs that differ are names and directories only (`cl589...:14`). The other three binding keys (manifest, source, seed) were required equal.

Not compared (`REPORT_CL417_CL587_REPLICATION.md:56-60`): v2 beyond row 16,478 and its checkpoints of epochs 4-63; the manifest files' bytes (E2 compares the digest the entry recorded); `timing_rank0.jsonl`.

### 3.2 CL526: CPU rebuild of the initial model for three configurations

Raw verdict: `cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt` (`8d8b53b2…`, 67 lines, `RESULT PASS part=AB checks=54 failed=0`, line 67).

- Program: `diag_init.py` (`76178c94…`), following the entry's order: strict determinism, matmul precision, seeding, `resolve_model_config`, `build_model`, save, per-parameter digest; the `nocuda` variant calls no CUDA interface; no dataset, no forward pass (`cl526...RULING...:25`).
- Environment: `CUDA_VISIBLE_DEVICES=""`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `PYTHONHASHSEED=20261007`, both CPU dispatch variables unset (verdict lines 11-13, 27-29, 43-45).
- For all three configs: seeded torch state = M_X v2's recorded `38f702ea…` (lines 14, 30, 46); `param_bytes_sha256 = b8b01e0d7ce9d9a52f36a9d26d915be77ddb3bd0b0f13e132b301bf4a904679e`, `initial_model_state_sha256 = 24bee786…`, `cpu_capability=AVX2`, `torch=2.11.0+cu128`, `num_threads=24` (lines 16, 32, 48), pairwise equal (lines 52-66).

### 3.3 Environment of the real M_X run, as far as recorded

- M_X v2's payload (`cl417_exposure_retraining\launch\out_r2\241\00000000_04_00.0\cl417-mx-s20261007-v2\job_payload.json`, `6ea5b9af…`): `accelerator gpu`, `devices [0]`, `gpu_bus_id 00000000:04:00.0`, `CUDA_VISIBLE_DEVICES=1`, `CUDA_DEVICE_ORDER=PCI_BUS_ID`, `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `PYTHONHASHSEED=20261007`, `precision 32-true`, `float32_matmul_precision medium`, batch 128, `drop_last False`, 4 loader workers, `samples 529,498`, card gate `corun.min_free_mib 16384`.
- In the real entry, CUDA is initialised before the model is built: the bus check `check_gpu_bus` (`train_entry.py:381-394`, called at line 693) queries CUDA device properties when `accelerator` is gpu; the model is built at line 699.
- M_X's job process environment was read on 11-23 13:59 (executor's query; reviewer's own parse of the raw output `checks\20261123_cl574\records\send_01\query.stdout.txt`, `ca1880a6…`): no variable with OMP, MKL, BLAS, NUMEXPR, CUDA, PYTHON, LD_, TORCH, KMP, ATEN, NVIDIA, … in the job; the entry adds the five bound variables listed above plus a launch-record variable (`cl581...ADDENDUM_01...:38`). The job removes the two CPU dispatch keys from the environment it passes to the entry (`job_formal_local.py:924`; the keys are `CPU_NUMERICS_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')`, line 1014). The CPU dispatch actually used by M_X v2's process at its start was not recorded (`cl521 report_cl521_body.md:104`; `cl526...RULING...:43`).
- No event in the real run records any random state after the model is built: the `seeded` event (`train_entry.py:690-691`) is written before model construction, and the only state digests the entry emits are those of `seed_all` (`entry_determinism.py:78-88`).

### 3.4 What the reviewer's files say these measurements support (for your assessment, not as a conclusion)

`GATE_CL417_CL587_REPLICATION_2026-11-23.md:33-36`: measured — the three launches are bit-identical in seeded states, data, every step's loss/LR bytes over 16,478 steps, sample order and full state at epochs 1-3; measured — their seeded states equal those of the CPU rebuild, which gives identical parameter bytes for the three configs; **inferred, not measured** — M_X's actual initial weights equal the rebuilt weights; scope: one machine, one environment. The user refused this reading as satisfying design line 116 (section 2, item 4).

## 4 The remedy under consultation (CL602)

Full text in Appendix A. Summary of its own sections (`cl602...`):
- For each arm (M_X, then M_Y): launch the registered entry once more on 241 under a new run identity, config changed only in names and directories (as v1 → v2), through the registered job and entry bytes (line 17).
- In that launch, record the parameters after the entry has built the model and before the first training step: per-parameter digest in the rebuild's format (`param_bytes_sha256`) and the state file. The entry's bytes are not changed; the recording is added from outside, e.g. a launcher wrapping the module-level `run_fit` (`train_entry.py:411, 853`) and calling the original. The executor chooses the hook after walking the code and must say why it cannot change any number (line 18).
- Train exactly one epoch and end by the registered controlled stop at the epoch boundary, so that the replay publishes its own epoch-1 checkpoint (line 19).
- Compare read-only: replay vs the arm's real run by E1-E4 over the whole epoch (4,137 rows for M_X) and E5′ at epoch 1; the recorded digest vs the 11-22 rebuild's; M_X's replay digest vs M_Y's (lines 20-23).
- Its argument (line 25): the real run's own records (every step's loss bytes over an epoch, its own epoch-1 checkpoint with weights, optimiser state and random states) are shown equal to what the measured initial weights produce under the registered procedure. Stated as unmeasured and to be disclosed: the memory of the real M_X process at its start.
- For M_Y the real run does not exist yet; its replay can run before the real launch and be compared after M_Y's first epoch (line 27).
- Constraints (lines 38-43): no truth/label/score read; M_X v2 not signalled or slowed; no replay on GPU 1 while M_X v2 lives unless measured numbers show both fit; no other card or host unless the code allows it; numeric config fields unchanged, difference list by script; the hook must not consume random numbers, move the model or change state, shown by E1-E4 and E5′ themselves; expectations written before any run.
- Status: design, build and local test only; no launch on 241 is approved (line 5). Proposed timing (line 47): after M_X v2 ends and before M_Y's installer is released: M_X's replay, then M_Y's, then the installer.
- Items the CL602 author lists as not checked (line 34): whether the entry's own code-digest checks accept an outside launcher; how the stop request must be written and when it is read; the memory a one-epoch run needs; whether the job's card gate (16,384 MiB) applies to the replay; whether the config binds the run to GPU 1's bus. (The handoff note says "four"; the dispatch line lists five.)

### 4.1 Code facts bearing on CL602's feasibility (checked by this reviewer in the registered code)

- Order inside the entry (`train_entry.py`): strict determinism and matmul precision (688-689), `seed_all` and the `seeded` event (690-691), allocator limit (692), GPU bus check, which initialises CUDA (693), `resolve_model_config` (695), **model built (699)**, dataset built (700), `dataset_built` event (705), loader generator seeded with the seed (714-715) and loader built (719), lineage `run_start` row (813-816), formal branch refuses any `max_epochs` other than 100 (823-825) and arms the stop watch (826-829), trainer constructed (837), `assert_strict` (842), segment-only save of the initial state (845-850), **`run_fit` (853)**, module-level function defined at 411-413.
- `run_id` and `branch_id` are generated at start (`train_entry.py:674-675`, `uuid4`).
- Controlled stop (`entry_stop.py`): the request file is read only at complete epoch boundaries, after that epoch's checkpoint is saved (docstring lines 4-8, `at_epoch_boundary` 137-161); a request is effective only if it names this run's `run_identity`, `run_id` and `branch_id` (lines 111-123); a request present at start refuses the start (lines 58-59; also the job, `job_formal_local.py:901-902`). The job maps exit 12 to `controlled_stopped` (`job_formal_local.py:770`).
- Card gate (`job_formal_local.py:288-303, 316-317`): any process of this account on the target card before the start ends the job `stopped_card` (`own_process`); otherwise the job starts only if free memory ≥ `min_free_mib` (16,384), and waits (`free_short_wait`, up to `wait.limit` 86,400 s) if not.
- GPU binding: both arms' payloads bind `gpu_bus_id 00000000:04:00.0` and `rulings.gpu_bus_allowed [00000000:04:00.0]` (payloads in section 3.3 and `...\cl417-my-s20261007-v1\job_payload.json`, `b409de77…`); the entry refuses a different logical-0 bus (`train_entry.py:393-394`).

## 5 Excluded or voided approaches, and why

| Approach | Status and reason | Source |
|---|---|---|
| Use the entry's `segment` flow, which saves `initial_model_state.pt` | Excluded (executor's analysis, checked by this reviewer at the cited lines): the formal branch runs only `train`/`resume` (`entry_config.py:35, 616-617`); seed 20261007 needs `first_seed_lineage_sha256`, which a `server_test` config forces to null (`entry_config.py:402-408, 463-468`, called at 508), so the seed check refuses; it would need six keys changed outside the allowed set (`run_phase`, `formal_run_application`, `controlled_stop`, `first_seed_lineage_sha256`, `preregistered_recovery_reasons`, `test_application`); the save comes after the whole dataset is built (line 700) and is followed directly by `run_fit`, so at least one training step would run (`segment.max_epochs` must be a positive int, `entry_config.py:109-110`). Also: no existing segment record with seed 20261007 was found (0 of 29 on 241 and 243; the 241 sweep hit its time limit and is incomplete) | `cl417_exposure_retraining\checks\20261122_cl521\report_cl521_body.md:59-98, 35-57` |
| Derivation from four inputs (CL520) | Voided: two differing config keys reach the model constructor; CPU dispatch is a fifth input | `cl526...RULING...:9-16` |
| Change the entry to save initial weights | Not adopted: the two arms would run different code | `cl520_cl417_initial_weights\RULING_CL417_INITIAL_WEIGHTS_AND_CONTINUE.md:32` |
| Rebuild alone as the evidence | Done (section 3.2); classed as a reconstruction, not the weights used | `cl526...RULING...:43` |
| Two measurements + one inference, disclosed | Refused by the user (11-23 19:05-19:07) | ledger 19:10 |
| Retrain M_X with initial-weight capture | Listed as "rejected" in a draft that was never sent and is void (ledger 14:38, `cl585`); no valid file has evaluated it | ledger 14:38 |

## 6 Numbers you may need

| Quantity | Value | Source |
|---|---|---|
| Samples, steps per epoch, total steps | M_X 529,498 → 4,137 per epoch (batch 128, no `drop_last`), 413,700 for 100 epochs; M_Y 526,206 → 4,111 per epoch, 411,100 | payloads (section 3.3); `EVIDENCE_CL417_MY_2026-11-23.md:15`; arithmetic |
| Checkpoint size | 18,228,455 bytes (v1 epochs 1-3; v2 epochs 1-15); 18,228,519 bytes (v2 epochs 16-63) | `mx.stdout.txt` A_CKPT lines |
| Other files of one run | step log 7,580,809 B and exposure log 15,456,960 B for 16,478 rows (v1); `sample_manifest.jsonl` 107,199,991 B | `mx.stdout.txt` A_FILE lines |
| M_X v2 progress | 240,570 steps at 14:19 (executor's reading, ledger 14:28); 264,654 at 18:50:20 (`REPORT_CL417_CL587_REPLICATION.md:36`) | |
| M_X v2 estimated end | about 11-24 22:30-22:50 (UTC+08:00): **estimate**, linear from the two readings above (about 5,330 steps/h; 149,046 steps left), assuming the card's other load stays as it was. M_X v2 will then have run about 3.0 days | arithmetic |
| One epoch's duration | about 43-52 min of training at the observed 0.62-0.75 s/step (executor's readings, ledger 11-22 20:49), or about 47 min at the 14:19-18:50 average rate; plus about 6-7 min of start-up before the first step (executor's estimate, `report_cl521_body.md:91`) | estimates |
| GPU 1 (bus 04:00.0, RTX 5090, 32,607 MiB) | 25,065 MiB used at 18:50:20 (executor's reading); M_X's entry 10,258 MiB of it (13:59 reading); estimated free after M_X ends about 17,800 MiB against the gate's 16,384, a margin of about 1,400 MiB that depends on other accounts' processes | `REPORT_CL417_CL587_REPLICATION.md:38, 66`; `mx.stdout.txt` nvidia-smi |
| GPU 0 | 20,915 of 32,607 MiB used at 18:45:43, five compute processes; not allowed by the payloads' bus binding | `mx.stdout.txt` nvidia-smi |
| M_Y | not started; its installer (watcher v4 starts M_Y only after M_X ends successfully) is not released | handoff; ledger 20:49 (11-22), 14:20 (11-23) |

## 7 Constraints that hold for any proposal

- No truth, label or score is read; no step may append to the dev truth access log while another line's run (CL286) is active (handoff `cl603_cl417_handoff\HANDOFF_CL417_2026-11-23_1929.md:74`).
- M_X v2 is not signalled, slowed or modified.
- The three formal models and their artefacts are read-only (design 5.8).
- Frozen design clauses are not changed after results are seen.
- The user's standing goals: go as fast as possible, with results and conclusions strong enough for a top-venue submission; speed is not bought with weaker conclusions. He does not accept a weaker claim as the price of the reviewer's error (section 1).

## 8 Questions

Please answer each, with your reasoning. Where you disagree with a premise of this packet, say which and why.

1. Can what CL602 measures support the sentence "the two arms start from the same initial parameters, verified by measurement"? At which step is its argument weakest?
2. Is there a stronger approach that does not require retraining M_X? Describe it concretely enough to be executed.
3. If you think M_X must be retrained, or that both arms must be (re)started symmetrically with a recording, give the reasons and the cost (use the numbers of section 6).
4. In what ways could an added recording point change training without being detected by E1-E4 and E5′?
5. Is one epoch enough? Should the replay be longer or shorter, and why?
6. How should this item be disclosed in the paper, for each outcome you consider possible?
7. Which facts does this packet lack that you needed?

## Appendix A. CL602, full text

(Inserted verbatim by script from the file named in Appendix B.)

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

## Appendix B. Sources (SHA-256, recomputed on the user's PC at writing; paths relative to `D:\Codex\2026-10-23\task-5\`)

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
```

The hypothesis ledger cited as "ledger" is a Google Doc kept by the user's reviewer sessions (entries dated 2026-11-22 and 2026-11-23); it is quoted only for times, user statements and executor readings, each labelled as such.
