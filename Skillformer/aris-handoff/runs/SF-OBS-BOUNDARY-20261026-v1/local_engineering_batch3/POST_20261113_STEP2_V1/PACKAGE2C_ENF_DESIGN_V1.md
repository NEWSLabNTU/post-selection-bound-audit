# Package 2c: E-nf (C10) server path, design addendum v1 (2026-11-14)

中文摘要：
- **这是什么：** 第 2b 包延续事项第 1 条（P2B_CARRY_FORWARD_V1）要求补齐的部分，即 E-nf 在服务器上的执行路径。2b 只交付了计数核心 enf_count_v1。本文件只有设计：不写代码，不改任何冻结文件，不授权服务器动作。
- **E-nf 要做的事：** 批次 E 全部跑完、证据读回之后，在 V0 上加载各 run 的 checkpoint，统计含非有限预测坐标的记录比例。规则见 DD5 D3 和 FORMAL_GRID_CHAIN_DESIGN_V5 第 2 节第 5 条，2b 设计 V3 第 8 节已经细化。
- **核心设计：**
  1. **只读 V0 的授权：** 沿用数据加载器认可的 calibration_pilot 键，但授权的角色只有 V0，用途写明 enf_readonly_eval。加载器会拒绝读取 D0。训练闸门要求 D0 加 V0，所以这份授权永远不能被当作训练授权。
  2. **新入口 formal_enf_eval_v1：**
     - 闸门：核对授权和请求；
     - 工作进程：逐个 checkpoint 先核对 SHA 再加载，用计数核心统计非有限记录；
     - 父进程验收：写完成回执，回执里嵌入完整报告。
     它只写自己的输出目录，不碰训练产物和账本。
  3. **stage v21：** 在 v20 的基础上加一个 E-nf 用途（单条作业，并行 1）。
  4. **执行链 v27：**
     - 第一段读回原样取回完成回执（报告就在回执里），不需要证据读回（C7）；
     - accept 增加 E-nf 回执的验收分支；
     - gate 对 E-nf 不动账本，结果写进独立的条目目录。
  5. **本地工具 prepare_enf_v1：** 从账本、第一段条目和证据条目生成目标清单（产品 checkpoint、前缀 checkpoint、无法评估），生成后不再人工改动。
- **不变：** 2b 冻结字节、E 的执行链（v26、stage v20）照常；E-nf 的统计口径和分类不变。

Basis:
- **Rules:**
  - DD5 D3 (E-nf);
  - FORMAL_GRID_CHAIN_DESIGN_V5 section 2.5;
  - PACKAGE2B_DESIGN_ADDENDUM_V3 section 8 (design PASS CODEX_REVIEW_ATTEMPT20; counting loop from review round 1 B1);
  - P2B_CARRY_FORWARD_V1 item 1;
  - code review CODEX_REVIEW_ATTEMPT22 NB5.
- **Frozen interfaces reused unchanged:**
  - enf_count_v1;
  - formal_data_load_v5: authenticated_manifest accepts the keys formal_data_extraction, formal_training, calibration_pilot and input_only_K, and requires the role to be in auth["roles"];
  - formal_training_boundary_v17: read_training_controls, load_codec_checkpoint, registered_constants;
  - formal_native_model_v4 / formal_native_model_v2: native_types, SceneModel, pack_inputs;
  - formal_s6_train_v8: EVAL_BATCH;
  - formal_training_run_v17's GPU observation helpers;
  - attempt_ledger_v2, step2_entries_v1, stabilization_artifacts_v8.

## 1. When E-nf runs and what it evaluates
- **When:** after the last E batch of the locked path has finished, and every row's evidence readback (C7) is closed (no PENDING class remains). One E-nf action per plan, separately approved.
- **Targets** (from 2b design V3 section 8; categories unchanged), over every E row of the locked path (Q1, Q1c, the locked Q2 segment, the locked E-det segment):
  - **PRODUCT:** rows whose last attempt is COMPLETE_ACCEPTED. The file is `<E task root>/runs/<run_id>/training/checkpoint.pt`; its bytes and SHA are the stage-1 checkpoint observation of that attempt (step2_entries_v1 stage-1 summary), which accept v17 bound to the completion receipt.
  - **CALIBRATION_PREFIX_ONLY:** rows whose last attempt is FAILED_ACCEPTED and whose accepted C7 evidence includes a prefix curve. The file is `<E task root>/runs/<run_id>/training/prefix/<curve.checkpoint.name>`; name, bytes and SHA come from that accepted prefix curve (artifacts v8 validates {name, sha256, bytes, best_update}).
  - **Unevaluable**, listed with a reason and never in a denominator:
    - a failed row without a prefix product (UNEVALUABLE_NO_CHECKPOINT);
    - a never-started row (UNEVALUABLE_NOT_STARTED);
    - a row in any other final class (UNEVALUABLE_NO_CHECKPOINT, with its class).
  - Rows of the path not taken are not E rows and are not listed.

## 2. Authorization: V0 only (no new loader key)
- **Policy entry:** under the existing key `calibration_pilot` (the frozen loader accepts no new key), with:
  - `purpose: "enf_readonly_eval"`;
  - `roles: ["V0"]`;
  - `authorized: true`, `request_sha256`, `control_sha256` {freeze, parents, contract}, `preregistration_sha256`, `old_assets_sha256`, `expires_at`, `limits`, `device: "cuda:0"`, `gpu_startup_queries_and_run_authorized: true`, `tool_sha256` (data tools), `enf_tool_sha256` (section 3 files).
- **Why this cannot authorize anything else:**
  - boundary v17's training common_gate requires `auth.roles == ["D0","V0"]` and `data_artifacts == {D0, V0}`, so an E-nf authorization never passes a training gate;
  - the loader refuses D0 inputs and targets because D0 is not in roles;
  - A and B are refused by the loader's own role rule;
  - no target file of any role other than V0 is opened.
- **Request** (canonical bytes, exact keys):
  {contract_id, allocation_id "run03", attempt_id `s2n_k1_enf`, kind "enf_readonly_eval", not_confirmatory true, engineering_only true, e_plan {path, sha256}, e_plan_lock_sha256, targets [...], unevaluable {...}, data_artifacts {"V0": {inputs, targets}} (the same evo V0 artifacts the E requests pin), code_sha256 (data tools), enf_code_sha256, model_sources (the E batches' four sources, bundle paths), codec (the codec-1 reference the E requests pin), limits {seconds, output_bytes, gpu_memory_cap_mib}, output_dir, device "cuda:0", status}.
- **Each target:** {run_id, category, segment, q, head, attention "qk_rms", checkpoint {path, sha256, bytes}, e_attempt_id, e_request_sha256}.

## 3. Entry formal_enf_eval_v1 (new; gate, worker, parent acceptance)
**enf_gate(data, hashes, output)**, mirroring the training common_gate step by step, but for this request kind:
- validate_frozen_roles;
- request and controls canonical and equal to their pins;
- policy key `calibration_pilot` with purpose enf_readonly_eval, roles exactly ["V0"], request SHA, controls, preregistration, old assets, expiry, device and GPU flags;
- validate_tools;
- enf_code_sha256 pins equal to the authorization's and to the files beside the entry;
- registered_constants(prereg);
- data_artifacts exactly {"V0"}, parent logs all V0;
- output_dir absolute and not existing;
- limits finite, with the GPU cap 256..32768;
- model_sources four absolute paths;
- the E plan pinned and a v3 Q plan;
- every target a row of the plan's locked path, with category, segment, q and head equal to that row and attention "qk_rms";
- every checkpoint path exactly the layout of section 1 under a task root `<WORK>/a4_s2e_<plan8>_b<n>`, with a SHA and positive bytes;
- the unevaluable rows disjoint from the targets.
Returns the scope (data, hashes, request, auth, prereg, output, authorization_key "calibration_pilot", old_sha256).

**enf_worker(scope, deadline)**, in a bounded child exactly as run v17's training_worker is started:
- Threads, matmul precision and TF32 settings are run v17's.
- Load V0 with formal_data_load_v5 InputSequence and load_targets (role V0, the authorization key above). N = len(inputs) > 0. The targets are loaded only because the loader's manifest check pairs them with the inputs; the counting loop does not use them.
- Model construction: ns and config from native_types(model_sources). The codec is load_codec_checkpoint(scope, ns["TrajectoryVAE"](), request["codec"]) when any target head is not raw_waypoint.
- **For each target, in request order:**
  1. stat the file (regular, not a symlink, size equal to `bytes`);
  2. read it with a cap of `bytes`;
  3. require its SHA-256 to equal the pin; otherwise UNEVALUABLE_PIN_MISMATCH and continue;
  4. build SceneModel(ns, config, q, head, codec, attention="qk_rms") on cuda:0;
  5. `torch.load(BytesIO(raw), map_location=device, weights_only=True)`;
  6. `load_state_dict(state, strict=True)`;
  7. model.eval();
  8. run enf_count_v1.count_target(lambda batch: model.predict(pack_inputs(batch, device))[0], inputs, N, EVAL_BATCH).
  - A load or predict exception makes the target UNEVALUABLE_ERROR (exception type and message), and the job continues.
  - The deadline is checked between targets and between batches through the deadline the stage passes. When it is reached, the job fails with no report (never a partial count).
- **Output** (the only writes), in `<output_dir>`:
  - `nonfinite_v0_report.json`: enf_count_v1.aggregate over all targets plus the unevaluable list. It also carries:
    - the per-target counts;
    - the plan SHA and lock SHA;
    - the V0 manifest SHAs;
    - the enf_code SHAs;
    - the device and the torch version;
  - `enf_provenance.json`: the request SHA, attempt id, preregistration and input controls.
  Both files are written atomically, as run v17 publishes files. No training product, checkpoint or ledger file is ever written or modified.

**supervise_and_accept_enf(scope, deadline)**:
- bounded_call(enf_worker), then parent acceptance: the child exited 0 and both files exist with their recorded SHAs.
- The parent then writes `<output_dir>/completion.json`:
  - schema skillformer_enf_completion_v1;
  - contract;
  - status ACCEPTED_BY_PARENT_SUPERVISOR, parent_supervision SUCCESS, child_exit_code 0;
  - attempt_id and request_sha256;
  - report_sha256 and provenance_sha256;
  - `report`: the report object, embedded canonically.
  Its size must be at most remote v18's per-run receipt cap, META_CAP = 64 KiB; otherwise the acceptance fails. Estimate: at most about 36 targets on the locked path (Q1 6, Q1c 6, Q2b 21, E-det 3) at a few hundred bytes each, about 12 KB.
- Any failure leaves a run-written failure record, as run v17 does: failure_class OTHER, with the phase.

## 4. Stage v21 (derived from frozen stage v20)
- **Closure:** adds formal_enf_eval_v1 and enf_count_v1; nothing else changes.
- **New purpose `enf_readonly_eval`:**
  - spec schema skillformer_stage2_batch_v3 is unchanged; result and state schemas are unchanged;
  - an enf batch has exactly one run, `run_id` "enf", max_parallel 1, purpose enf_readonly_eval, plan kind e_plan_v3;
  - check_batch gates it with enf_gate instead of eng_gate;
  - run_scope has an enf branch: v20's run_scope reads `request["training"]` and checks codec-1, which an enf request does not have. The branch keeps read_training_controls and the preregistration-SHA check, and requires the attempt id to end with "enf" and the device to be cuda:0;
  - the recorder-block, D6-order and E-det composition checks apply only to E batches.
- **run_one for an enf batch:**
  - binding, spawn-clock, startup GPU observation and admission are unchanged;
  - it calls supervise_and_accept_enf;
  - the GPU cap and the free-VRAM admission rule are the same as for training runs.
- **Failure classification:** any non-zero child exit is OTHER_FAILURE. Training artifacts are not applicable, so artifacts v8 failed_run_evidence is not called for enf.
- **E purposes:** unchanged, byte for byte in behaviour. Batch E keeps using stage v20, which stays frozen. Stage v21 is used only for E-nf.

## 5. Chain v27 (E-nf actions only; chain v26 stays frozen for E)
| file | change |
|---|---|
| common v27 | profile purpose enf_readonly_eval: entry `a4_s2n_<plan8>_b1`, readbacks _r1..r3, bundle; task_config re-runs prepare_enf_v1 with the frozen snapshot (the pinned targets file); no ledger admission (E-nf has no attempt history); occupancy and every other gate as v26; bundle = v26's with stage v21 and supervisor v18 |
| supervisor v18, remote v19 | pin cascade only (stage v21 file, schemas unchanged) |
| accept v18 | stage 1 for an enf batch: exactly one run "enf". A COMPLETE run's receipt must be schema skillformer_enf_completion_v1, name this attempt and request SHA, carry a report whose canonical SHA equals report_sha256, and match the request's target and unevaluable sets exactly. There is no checkpoint binding (the observation must be absent). A FAILED run is recorded as failed, without C7 |
| gate v27 | ledger_step: for an enf plan, no ledger call. Stage 1 writes a write-once entry `ENTRIES_S2/<readback entry>/ENF_RESULT.json` (the accepted receipt and report), and the local report file NONFINITE_V0_REPORT.json is copied from it |
| runner v27, executor v17, bindings_s2_v3 | pin cascade; bindings builds the enf batch from prepare_enf_v1; register_launches is skipped for enf |

Every derived file comes from a derive script that reproduces it byte for byte, as in 2a and 2b.

## 6. prepare_enf_v1 (local)
- **Reads:**
  - the plan;
  - the registered lock (q_lock_registry_v1);
  - attempt_ledger_v2 current versions of every row on the locked path;
  - the stage-1 entries (checkpoint observations);
  - the accepted C7 evidence entries (prefix curves).
  It also needs the E requests (prepare outputs: model sources, codec, data artifacts) and the U approval sources, used only through the plan.
- **Refuses:**
  - while any row is in a PENDING class or has a pending launch;
  - if the E requests of different batches disagree on data artifacts, codec or model-source content (paths may differ by batch: the same relocation rule as edet_report_v3; the E-nf request uses its own bundle's paths).
- **Writes, deterministically and exclusively:**
  - `targets.json` (targets plus unevaluable list);
  - the request and policy;
  - the stage spec (one run);
  - PREPARE_MANIFEST.json.
  The targets file is pinned in the launch payload and is the frozen snapshot of task_config.

## 7. Tests (241, CPU unless stated; probe first)
1. **enf_gate:**
   - accepts a valid enf request;
   - refuses roles ["D0","V0"], a D0 artifact, another purpose, a target outside the locked path, a wrong checkpoint path layout, a target in both lists, an expired authorization or a pin mismatch;
   - boundary v17's training common_gate refuses the enf request and policy.
2. **Loader:** with the enf policy, InputSequence(V0) loads and InputSequence(D0) is refused.
3. **Worker on CPU with tiny synthetic checkpoints:**
   - a SceneModel state saved by the real model class (head raw and output_only, q full and ego_only) loads strictly;
   - a NaN-producing state is counted correctly;
   - a wrong SHA gives UNEVALUABLE_PIN_MISMATCH;
   - a state with a missing key gives UNEVALUABLE_ERROR;
   - nothing is written outside output_dir (directory listing before and after);
   - the deadline gives no report.
4. **Receipt:** schema; embedded report SHA; a receipt above 64 KiB refused; a 36-target report fits.
5. **accept v18:**
   - the enf COMPLETE path;
   - target-set mismatch refused;
   - an E batch path unchanged (the 2b life2b scenarios rerun on chain v27's E side are not needed, since E stays on v26; this is a non-interference test that accept v18 refuses an E receipt under the enf branch and vice versa).
6. **prepare_enf_v1:**
   - targets from a synthetic ledger: COMPLETE gives PRODUCT, FAILED with a prefix gives PREFIX, FAILED without a prefix and NOT_STARTED give unevaluable;
   - a pending row refuses;
   - deterministic output.
7. **Stage v21:** the real check_batch accepts the generated enf spec and refuses an enf batch with 2 runs or max_parallel 2; stage v20's E behaviour is unchanged (2b suites rerun against stage v20 unchanged).
8. **Walk:** E-nf upload, launch and readback to the SSH boundary.
9. **2a and 2b untouched:** frozen SHA lists verify; the 2b suites pass unchanged.
- A GPU smoke run of the worker is not part of package tests: the first real E-nf action is that demonstration, as for 2a and 2b.

## 8. Engineering decisions proposed here
1. Reuse the loader key calibration_pilot with roles ["V0"] and purpose enf_readonly_eval, rather than changing the frozen loader.
2. Return the report inside the stage-1 completion receipt (under remote v18's 64 KiB META_CAP), so remote and supervisor change only by pin cascade, and no C7 step exists for E-nf.
3. E-nf has no attempt history in the ledger; its result is a write-once entry. A failed E-nf action is retried only as a new, separately approved action (attempt id s2n_k<k>_enf).
4. Stage v21 and chain v27 serve E-nf only; batch E stays on stage v20 and chain v26 (frozen, reviewed).

## 9. Still the user's
- The E-nf action's approval, its window and its GPU cap.
- What follows from a non-zero proportion: it is reported to the user (D3).
