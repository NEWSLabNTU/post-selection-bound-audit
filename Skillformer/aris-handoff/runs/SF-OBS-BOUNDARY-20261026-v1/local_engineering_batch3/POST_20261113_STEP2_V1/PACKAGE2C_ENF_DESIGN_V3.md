# Package 2c: E-nf (C10) server path, design addendum v3 (2026-11-14)

中文摘要（v3）：
- 本版回应设计复审第 2 轮（CODEX_REVIEW_ATTEMPT25，BLOCK）的 2 项阻断，见第 11 节。
- **B1：** "重读后证据仍不完整"原本写成一个新的状态，但冻结的计数核心不认识它，统计会直接报错。现在改用计数核心已有的 UNEVALUABLE_ERROR，原因写 EVIDENCE_INCOMPLETE_AFTER_REREAD，同时保留该行的证据类别；不会被改记成"没有 checkpoint"。
- **B2：** 低端 run 本身已完整通过验收，但它的参照 run 还剩一次登记重试，于是它处于"等待参照"。设计和自查对这种行的处理不一致。
- **推广：** 不再零散列举，第 1 节改成一张总表，覆盖冻结判定器的全部 12 个类别。每个类别对应三种处理之一：
  - 证据未落定，拒绝；
  - 训练或比较义务未完成，需要该行自己的"按现状评估"决定；
  - 已是终态，不需要决定。
  分类一律按该行最近一次证据已落定的训练尝试的验收状态来定，与类别无关。"等待参照"的低端行需要它自己的决定，它的参照行也各需一份；两份决定都不会让待定的比较或参照的义务变成通过。
- v1、v2 原样保留。

中文摘要（v2）：
- 本版回应设计复审第 1 轮（CODEX_REVIEW_ATTEMPT24，BLOCK）的 2 项阻断，见第 10 节。
- **B1，codec 校验：** 冻结的 codec 加载函数会拿请求里的数据清单去比对 codec 训练时的 D0+V0 出处，而 E-nf 请求只有 V0，所以必然失败。
  - 新入口改为传给这个冻结函数一个"视图"：数据清单换成 codec 生产者登记的 D0、V0 SHA 记录。这些记录只有 SHA、没有路径，不可能被加载。
  - 冻结函数的其余检查原样执行：完成回执、生产者身份、冻结快照、旧资产排除、严格加载。
  - 闸门另外核对：视图里的 V0 必须与本次 E-nf 实际加载的 V0 一致；D0 必须与该计划所有 E 请求钉住的 D0 一致。D0 的数据依然不允许加载。
- **B2，资格规则：** 原来的"不能有任何未决类别"会让承诺的分类不可达。现在分开两件事：
  - 证据必须已经落定：没有待定发射，没有未完成的读回或证据读回；
  - 训练义务（未开始的重排、剩余的登记重试）可以仍未完成，但每一行都要有用户的书面决定"按现状评估"，与该行当前历史绑定。这份决定不解除这些义务，只允许 E-nf 按现状统计。
  - 分类按该行最近一次证据已落定的训练尝试来定。
- **吸收的非阻断意见：** 授权措辞（A 被本授权排除，B 被加载器排除）；验收要核对覆盖完整、无重复、计数自洽，全部无法评估时要明确显示；重试命名改为每次新动作都用新入口和新目录；测试走真实的"闸门→工作进程→父进程→读回"路线。
- v1（同目录 PACKAGE2C_ENF_DESIGN_V1.md）原样保留。

中文摘要（v1）：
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
- **When (v3; replaces the v2 rule; review rounds 1 B2 and 2 B2).** Eligibility is read from attempt_ledger_v2 current versions through eng_gates_v3.classify_segment for every E row of the locked path. It holds when (a) no row has a pending launch and (b) every row's class is handled as follows. The table covers all twelve classes of the frozen eng_gates_v3.CLASSES.

| class (eng_gates_v3) | E-nf handling |
|---|---|
| TRANSPORT_REREAD | refuse: unsettled evidence |
| AWAITING_EVIDENCE_READBACK | refuse: unsettled evidence |
| UNKNOWN_CONFIRM_FIRST | refuse: unsettled evidence |
| EVIDENCE_INCOMPLETE, reread unused (closeout PENDING) | refuse: unsettled evidence |
| EVIDENCE_INCOMPLETE, reread used (closeout STOP) | final; no decision needed |
| NOT_STARTED | outstanding requeue: needs the row's own EVALUATE_AS_IS record |
| INFRA_RETRY_ONCE | outstanding registered retry: needs the row's own record |
| OTHER_STOP_REPORT with stop_reason MEMORY_LIKE_USER_RULING | outstanding tier-B ruling: needs the row's own record |
| LOW_END_AWAITING_REFERENCE | outstanding comparative learning check: needs the row's own record. Its reference row needs its own record too whenever the reference's class is one that requires a record |
| ACCEPTED_PASS, ACCEPTED_STABILITY_FAILURE, OTHER_STOP_REPORT (any other stop_reason), LOW_END_NOT_LEARNING, LOW_END_UNEVALUABLE | final; no decision needed |

- **The EVALUATE_AS_IS record** (schema skillformer_user_decision_v1, matter enf_evaluate_with_outstanding, keys {schema, matter, e_plan_sha256, run_id, history_sha256, class, decision "EVALUATE_AS_IS", user_words_verbatim, decided_at_utc}):
  - It is bound to the row's current history SHA and class.
  - It discharges nothing: no requeue, retry, ruling or comparative check is cleared, and the ledger and classifier results stay unchanged.
  - It only allows a diagnostic E-nf snapshot of the current state.
  - It cannot override a pending launch or unsettled evidence.
  - The report lists every such row with its outstanding obligation and states that the snapshot does not mark batch E complete.
  - In the normal course, E-nf runs after E is complete and no record is needed.
- One E-nf action per plan per attempt, separately approved; a retry is a new action (section 5).

- **Targets** (from 2b design V3 section 8; categories unchanged), over every E row of the locked path (Q1, Q1c, the locked Q2 segment, the locked E-det segment):
  - **PRODUCT:** rows whose last attempt is COMPLETE_ACCEPTED. The file is `<E task root>/runs/<run_id>/training/checkpoint.pt`; its bytes and SHA are the stage-1 checkpoint observation of that attempt (step2_entries_v1 stage-1 summary), which accept v17 bound to the completion receipt.
  - **CALIBRATION_PREFIX_ONLY:** rows whose last attempt is FAILED_ACCEPTED and whose accepted C7 evidence includes a prefix curve. The file is `<E task root>/runs/<run_id>/training/prefix/<curve.checkpoint.name>`; name, bytes and SHA come from that accepted prefix curve (artifacts v8 validates {name, sha256, bytes, best_update}).
  - **Basis of the category (v3).** The category comes from the stage-2 status of the row's latest attempt that started training and has settled stage-2 evidence. It never comes from the row's class; the class and any outstanding obligation are carried in the report row.
    - COMPLETE_ACCEPTED gives PRODUCT. This holds whatever the class: ACCEPTED_PASS, ACCEPTED_STABILITY_FAILURE by the gates, LOW_END_NOT_LEARNING, LOW_END_UNEVALUABLE, or LOW_END_AWAITING_REFERENCE (with its record). Evaluating the checkpoint never turns a pending comparison or a failed gate into PASS.
    - FAILED_ACCEPTED with a prefix product in its accepted evidence gives CALIBRATION_PREFIX_ONLY, for example a verified tier-A OOM with its retry remaining (with its record).
  - **Unevaluable**, listed with a reason and never in a denominator; the statuses are those of the frozen enf_count_v1.UNEVALUABLE:
    - FAILED_ACCEPTED without a prefix product: UNEVALUABLE_NO_CHECKPOINT;
    - no training attempt at all: UNEVALUABLE_NOT_STARTED, with the outstanding requeue named;
    - EVIDENCE_INCOMPLETE after its reread: **UNEVALUABLE_ERROR with reason EVIDENCE_INCOMPLETE_AFTER_REREAD** and the row's evidence class kept in the report row. It is never relabelled UNEVALUABLE_NO_CHECKPOINT, because the evidence is unavailable, not an established absence (review round 2 B1);
    - a target that fails at run time: UNEVALUABLE_PIN_MISMATCH or UNEVALUABLE_ERROR (section 3).
  - A row whose latest attempt never started but whose earlier attempt trained (for example a paused retry after an OOM) is categorized by that earlier settled attempt, and the outstanding requeue is named.
  - Missing evidence is never converted into an established no-checkpoint outcome: unsettled evidence refuses the action.
  - Rows of the path not taken are not E rows and are not listed.

## 2. Authorization: V0 only (no new loader key)
- **Policy entry:** under the existing key `calibration_pilot` (the frozen loader accepts no new key), with:
  - `purpose: "enf_readonly_eval"`;
  - `roles: ["V0"]`;
  - `authorized: true`, `request_sha256`, `control_sha256` {freeze, parents, contract}, `preregistration_sha256`, `old_assets_sha256`, `expires_at`, `limits`, `device: "cuda:0"`, `gpu_startup_queries_and_run_authorized: true`, `tool_sha256` (data tools), `enf_tool_sha256` (section 3 files).
- **Why this cannot authorize anything else:**
  - boundary v17's training common_gate requires `auth.roles == ["D0","V0"]` and `data_artifacts == {D0, V0}`, so an E-nf authorization never passes a training gate;
  - the loader refuses D0 inputs and targets because D0 is not in roles;
  - A inputs are not categorically forbidden by the loader, but this authorization's roles exclude A, so the loader refuses it; B loading is categorically unavailable in the loader;
  - no data file of any role other than V0 is opened.
- **Request** (canonical bytes, exact keys):
  {contract_id, allocation_id "run03", attempt_id `s2n_k<k>_enf` (k = 1 for the first action), kind "enf_readonly_eval", not_confirmatory true, engineering_only true, e_plan {path, sha256}, e_plan_lock_sha256, targets [...], unevaluable {...}, data_artifacts {"V0": {inputs, targets}} (the same evo V0 artifacts the E requests pin), code_sha256 (data tools), enf_code_sha256, model_sources (the E batches' four sources, bundle paths), codec (the codec-1 reference the E requests pin), codec_producer_data {"D0": {"inputs": {"sha256"}, "targets": {"sha256"}}, "V0": {same}} (SHA-only records, v2), outstanding_decisions [{run_id, record pin}] (v2; empty normally), limits {seconds, output_bytes, gpu_memory_cap_mib}, output_dir, device "cuda:0", status}.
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
- Model construction: ns and config from native_types(model_sources).
- **Codec (v2, review round 1 B1).** The codec is loaded when any target head is not raw_waypoint, by the FROZEN boundary v17 `load_codec_checkpoint(view, ns["TrajectoryVAE"](), request["codec"])`. Here `view = dict(scope, request=dict(scope["request"], data_artifacts=request["codec_producer_data"]))`.
  - The frozen function reads the request only to form `expected_data = {role: {kind: item["sha256"]}}` and compare it with the producer provenance's `data_sha256`.
  - Every other check runs unchanged, on the real scope fields: the completion file name and receipt (ACCEPTED_BY_PARENT_SUPERVISOR, exit 0), producer attempt and request, checkpoint and provenance SHAs, freeze equal to the current freeze, codec_id codec-1, seed 1, D0 training, V0 selection and D0 normalization roles, the old-asset exclusion, `weights_only` and a strict state dict.
  - `codec_producer_data` holds SHA-only records (no path), so nothing in it can be loaded; D0 data is never read.
  - **enf_gate requires:**
    - exact keys {D0, V0} × {inputs, targets} with 64-hex SHAs;
    - its V0 SHAs equal to the request's own V0 data_artifacts SHAs (the V0 actually loaded);
    - and, through prepare_enf_v1 (section 6), its D0 and V0 SHAs equal to those pinned in every E request of the plan, so they are the identities the codec was accepted against in E.
  - A producer record whose provenance differs, or a mismatching V0 identity, is refused by the frozen function or by the gate.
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
    - **Mechanism (v3).** The frozen counting loop has no hook of its own, so the predict callable checks the deadline before each batch, and the worker checks it before each target. Both raise a dedicated `EnfDeadline(BaseException)`.
    - The per-target handler catches only the listed ordinary errors (RuntimeError, ValueError, KeyError, OSError, pickle.UnpicklingError, CountError) and never BaseException, so EnfDeadline escapes, fails the child and leaves no report.
    - The test asserts that a deadline inside a batch, and one between targets, both produce a failed action without a receipt.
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
| accept v18 | stage 1 for an enf batch: exactly one run "enf". A COMPLETE run's receipt must be schema skillformer_enf_completion_v1, name this attempt and request SHA, and carry a report whose canonical SHA equals report_sha256. The report must cover the request's target and unevaluable sets exactly once each, with no duplicate or extra run id. Each evaluated entry's counts must be consistent (0 ≤ numerator ≤ denominator = N, records_examined = N), and the per-category aggregates must equal enf_count_v1.aggregate recomputed from the entries. An all-unevaluable report is accepted but marked ALL_UNEVALUABLE (never shown as a clean zero). There is no checkpoint binding (the observation must be absent). A FAILED run, a malformed report or a receipt over 64 KiB is recorded as a failed action, without C7 |
| gate v27 | ledger_step: for an enf plan, no ledger call. Stage 1 writes a write-once entry `ENTRIES_S2/<readback entry>/ENF_RESULT.json` (the accepted receipt and report), and the local report file NONFINITE_V0_REPORT.json is copied from it |
| runner v27, executor v17, bindings_s2_v3 | pin cascade; bindings builds the enf batch from prepare_enf_v1; register_launches is skipped for enf |

**Retry naming (v2, NB4).** The first E-nf action is entry `a4_s2n_<plan8>_b1`, attempt `s2n_k1_enf`, task root `<WORK>/a4_s2n_<plan8>_b1` (create-new). A retry after a failed action is a new approved action: entry `a4_s2n_<plan8>_b<k>`, attempt `s2n_k<k>_enf`, its own create-new task root and output, and its own entries. The first result and its entries are preserved. Repeating a readback (r1..r3) inside one entry is distinct from an action retry and never re-runs the job.

Every derived file comes from a derive script that reproduces it byte for byte, as in 2a and 2b.

## 6. prepare_enf_v1 (local)
- **Reads:**
  - the plan;
  - the registered lock (q_lock_registry_v1);
  - attempt_ledger_v2 current versions of every row on the locked path;
  - the stage-1 entries (checkpoint observations);
  - the accepted C7 evidence entries (prefix curves).
  It also needs the E requests (prepare outputs: model sources, codec, data artifacts) and the U approval sources, used only through the plan.
- **Refuses (v2):**
  - a pending launch, or unsettled evidence on any row (section 1 rule 2);
  - a row with an outstanding training obligation (NOT_STARTED, INFRA_RETRY_ONCE, tier-B awaiting a ruling) without its pinned EVALUATE_AS_IS record bound to the row's current history (section 1 rule 3);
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
3a. **Codec path (v2, B1), the actual worker codec-loading code:**
   - with a valid D0/V0 codec producer record (completion, provenance with data_sha256 for D0 and V0, codec state) and a V0-only E-nf request, the worker loads the codec through the frozen function and reaches output_only and joint targets;
   - D0 data loading stays refused under the same authorization;
   - refused: a producer record with an inconsistent provenance (another freeze, another data SHA, wrong roles); a codec_producer_data whose V0 differs from the loaded V0; a historical (old-asset) codec SHA.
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
6. **prepare_enf_v1 (v2, through the real attempt_ledger_v2 and eng_gates_v3 classifier):** each case asserts both the action eligibility and the resulting category and reason:
   - COMPLETE_ACCEPTED gives PRODUCT;
   - FAILED_ACCEPTED with a prefix (NUMERIC) gives PREFIX;
   - a never-started row (no training attempt): refused without a record; with an EVALUATE_AS_IS record it gives UNEVALUABLE_NOT_STARTED, and the ledger row stays NOT_STARTED;
   - a verified tier-A OOM with a valid prefix and the retry remaining (INFRA_RETRY_ONCE): refused without a record; with one it gives PREFIX, and the row stays INFRA_RETRY_ONCE in the ledger;
   - unresolved stage-2 evidence (AWAITING_EVIDENCE_READBACK) refused, record or not;
   - a pending launch refused;
   - EVIDENCE_INCOMPLETE with the reread unused refused; after the reread it gives UNEVALUABLE_ERROR with reason EVIDENCE_INCOMPLETE_AFTER_REREAD and the evidence class kept. It is carried through aggregate, the parent receipt and accept v18 (also in an all-unevaluable report), and the test asserts the reason and its exclusion from denominators (v3, round 2 B1);
   - LOW_END_AWAITING_REFERENCE (v3, round 2 B2), through the real classifier: a COMPLETE_ACCEPTED low-end row whose reference has an accepted OOM failure with a prefix and a retry remaining:
     - refused without records;
     - refused with only the reference's record, or only the low-end row's;
     - with both records: eligible, low-end PRODUCT and reference PREFIX;
     - the ledger histories and classify_segment results are unchanged afterwards (LOW_END_AWAITING_REFERENCE and INFRA_RETRY_ONCE);
   - every one of the twelve classes is covered by at least one preparation case (refuse / record / final), checked against eng_gates_v3.CLASSES;
   - a record bound to an older history SHA refused;
   - deterministic output.
7. **Stage v21:** the real check_batch accepts the generated enf spec and refuses an enf batch with 2 runs or max_parallel 2; stage v20's E behaviour is unchanged (2b suites rerun against stage v20 unchanged).
8. **Walk:** E-nf upload, launch and readback to the SSH boundary.
8b. **Real route with synthetic accepted inputs (v2, NB5):** gate → worker → parent acceptance → stage-1 readback → accept v18 → gate v27 entry, on CPU, with a declared device patch (cuda:0 to cpu) for the test only. It covers a successful receipt, a failed action, a malformed report, a report over 64 KiB, and an all-unevaluable report shown as ALL_UNEVALUABLE.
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

## 10. Review round 1 (CODEX_REVIEW_ATTEMPT24): finding to fix
| finding | fix |
|---|---|
| B1 codec loader vs V0-only scope | section 3: the frozen load_codec_checkpoint on a scope view whose data_artifacts are the producer's SHA-only D0/V0 records; every other check unchanged; gate and prepare bind the records to the loaded V0 and the E requests; tests 3a |
| B2 pending refusal vs promised categories | section 1: eligibility (no pending launch; settled evidence) separated from training obligations (recorded per row by a pinned EVALUATE_AS_IS user decision that discharges nothing); categories from the latest settled training attempt; section 6 refusals; test 6 through the real ledger and classifier |
| NB1 authorization wording | section 2 |
| NB3 acceptance coverage and consistency, ALL_UNEVALUABLE | section 5 accept v18 |
| NB4 retry naming | section 5 |
| NB5 real route test | test 8b |

## 11. Review round 2 (CODEX_REVIEW_ATTEMPT25): finding to fix
| finding | fix |
|---|---|
| B1 new status unknown to the frozen counting core | section 1: UNEVALUABLE_ERROR with reason EVIDENCE_INCOMPLETE_AFTER_REREAD and the evidence class kept; no new status; test 6 through aggregate, receipt and acceptance |
| B2 LOW_END_AWAITING_REFERENCE inconsistent | section 1: one table over all twelve classes (refuse / record / final); the low-end row needs its own record, and its reference too when required; category from the settled evidence status, never from the class; the pending comparison and the reference's obligation stay open; test 6 real-classifier case and full class coverage |
| NB3 deadline | unchanged: a deadline escapes target-level handling and fails the action without a report (section 3) |
