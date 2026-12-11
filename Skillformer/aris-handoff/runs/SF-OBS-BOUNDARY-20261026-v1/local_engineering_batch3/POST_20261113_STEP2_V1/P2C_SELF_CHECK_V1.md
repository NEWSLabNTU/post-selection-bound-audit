# Package 2c (E-nf, C10) implementation: self-check v1 (2026-11-14, Taipei)

中文摘要：
- 按批准的设计 PACKAGE2C_ENF_DESIGN_V3.md（设计复审第 3 轮 PASS，CODEX_REVIEW_ATTEMPT26）实现了 E-nf：
  - 入口 formal_enf_eval_v1：闸门、只读 V0 的工作进程、父进程验收；
  - 本地准备工具 prepare_enf_v1；
  - stage v21：由冻结的 stage v20 改出；
  - 执行链 v27：CHAIN_S2N，9 个文件，由冻结的链 s2e 改出。
  批次 E 继续用 stage v20 和链 s2e，冻结清单复核无变化。
- 与设计不完全一致、需要复审判断的地方都列在第 2 节。主要三处：
  - supervisor v18 加了 E-nf 专用的分类函数，不只是改引用；
  - 多出一个只改引用的 accept_evidence_v3；
  - 逐目标捕获的错误类型比设计多了四类，原因是测试发现 SHA 正确、内容却不是 checkpoint 的文件会让整个动作失败。
- 测试全部在 241 上跑（CPU），走查在本地跑到 SSH 边界为止。设计第 7 节各条测试与对应用例见第 3 节；没有覆盖到的见第 5 节，最重要的是真实 GPU 路径，要由第一次真实 E-nf 动作来演示，设计本来就这样规定。
- 本次只请求代码复审。它不授权任何服务器动作；每次 E-nf 动作都要单独批准、单独复审。

## 1. What was built
| file | how | role |
|---|---|---|
| P2C/formal_enf_eval_v1.py | new | enf_gate, codec_view, evaluate_targets, build_report, enf_worker, receipt_bytes, supervise_and_accept_enf, EnfDeadline (design sections 2-3) |
| P2C/prepare_enf_v1.py | new | the local generator (design sections 1 and 6) |
| P2C/a4_remote_stage_v21.py | P2C_BUILD_PARTS/derive_stage_v21.py on the frozen stage v20 | purpose enf_readonly_eval (design section 4) |
| CHAIN_S2N/* (9 files) | P2C_BUILD_PARTS/derive_chain_s2n.py on the frozen CHAIN_S2E files | common/gate/runner v27, supervisor v18, remote v19, accept v18, accept_evidence_v3, executor v17, bindings_s2_v3 (design section 5) |
| P2C/test_p2c_prepare_v1.py, test_p2c_eval_v1.py, test_p2c_route_v1.py, p2c_fixture_v1.py, p2c_worker_stub_v1.py | new, test only | suites p2cprep, p2ceval, life2c (runner run_server_tests_241p2c_v1.py) |
| CHAIN_S2N/walk_s2n_v1.py | new, test only | the walk to the SSH boundary |

Both derive scripts assert the SHA of each frozen source and reproduce their outputs byte for byte (re-run after the last change). The SHAs are in P2C_REVIEW_FILES.json.

## 2. Refinements of and deviations from design V3 (for the reviewer to judge)
2.1 **Supervisor v18 is not a pure pin cascade (design section 5 said "pin cascade only").**
- Supervisor v17's finish_batch reads every run's head from `request["training"]["head"]`, and its classify_run requires a training receipt bound to checkpoint.pt and provenance.json, a rescale log and a prefix curve. An E-nf request has none of these, so a real E-nf batch would have failed at the terminal.
- Supervisor v18 therefore adds `classify_enf_run`, used only when the spec purpose is enf_readonly_eval. It classifies as follows:
  - COMPLETE needs a skillformer_enf_completion_v1 receipt whose report_sha256 and provenance_sha256 equal the pins of nonfinite_v0_report.json and enf_provenance.json, and no failure record;
  - FAILED needs enf_failure.json;
  - never-started is classified exactly as classify_run does;
  - anything else is UNKNOWN.
- Per-run pins, GPU observations and child logs are collected exactly as before. The checkpoint observation is the absent one, and the prefix listing is null.
- The E branch of finish_batch is unchanged.

2.2 **accept_evidence_v3 was added** (import cascade only: common v27, remote v19). Runner and gate import an evidence acceptor; E-nf never runs an evidence readback, because common v27 refuses the action (2.4).

2.3 **Per-target error list widened.**
- Design V3 lists RuntimeError, ValueError, KeyError, OSError, UnpicklingError and CountError.
- life2c (t241nf4) showed a gap: a file whose bytes match the pin but are not a loadable checkpoint makes the unpickler raise `IndexError: pop from empty list`. That ended the whole action instead of one target.
- ORDINARY_ERRORS now also holds IndexError, EOFError, TypeError and AttributeError.
- EnfDeadline remains a BaseException and still escapes. Tests 3d and 5 and the life2c cases re-pass. p2ceval and life2c now assert that such a file gives UNEVALUABLE_ERROR.

2.4 **Plan folder and evidence actions (common v27 action_kind).**
- Chain s2n never uploads the plan folder, because it is batch E's. A plan-folder upload plan is refused.
- The E-nf launch links the uploaded folder. task_config requires its e_plan.json SHA, and the spec's plan pin, to equal the E-nf request's e_plan. dependencies (inherited) requires the folder's upload PASS with exactly those file SHAs.
- Evidence readbacks are refused: the report is in the stage-1 receipt.

2.5 **Stage v21 spec fields not named by the design.** An E-nf spec keeps schema skillformer_stage2_batch_v3 and every key. Its `plan` must equal the request's e_plan pin, and its `predecessor` must be null. Both run_scope_enf and check_batch_enf check this.

2.6 **The E-nf result entry (gate v27, accept v18 enf_result).**
- The write-once ENTRIES_S2/<readback entry>/ENF_RESULT.json carries one outcome:
  - REPORT_ACCEPTED or ALL_UNEVALUABLE, with the receipt and report embedded;
  - or FAILED_ACTION, for a terminal without per-run classes, a FAILED / UNKNOWN / never-started run, or an invalid receipt.
- NONFINITE_V0_REPORT.json beside it holds the report's canonical bytes; its SHA equals the receipt's report_sha256.
- An invalid receipt never fails the readback itself: accept v18 records `enf_receipt {valid: false, error}` on the run row. The readback then passes and releases the occupancy, and the action is recorded as failed (design: "recorded as a failed action").

2.7 **A failure before the output directory exists leaves no failure record.**
- Design section 3 says any failure leaves a run-written failure record. The worker can fail before it creates its output directory: input loading, GPU admission or an early deadline.
- In that case `_write_failure` writes nothing. It never creates the directory just to record the failure.
- Supervisor v18 then classifies the run UNKNOWN (its files establish nothing), and the action is FAILED_ACTION (life2c R-fail).

2.8 **Operational caps decided here.**
- ENF_OUTPUT_BYTES = 1 MiB: report, provenance, receipt and failure record. The worker checks that report + provenance + the 64 KiB receipt cap fit.
- Request seconds are below 86,400 (gate) and at most RUN_SECONDS_MAX (6 h, common).
- The supervised window W keeps common's W_MIN (4 h) also for the one-run E-nf batch. The first walk attempt with W = 1 h was refused, correctly.

2.9 **Worker structure.**
- DEVICE, reserve_gpu and model_builder are module level, so the CPU tests can replace them as declared patches. The GPU path is the same code as before: run v17's gpu_check_lock, wait_for_post_load, memory fraction and reserve.
- The codec is loaded through the frozen function once per target that needs it, not cached. A strict state load would otherwise overwrite a shared codec module.

2.10 **Records checked on the server.** enf_gate checks each EVALUATE_AS_IS record's pin, its structure, the plan and that the row is on the locked path. The binding to the row's current history SHA and class is checked locally by prepare_enf_v1, because the server has no ledger. The frozen path re-checks the binding against the pinned targets.json.

2.11 **Dead code kept for diff readability.**
- common v27 keeps the v26 admission as `_v26_check_ledger_admission`, and the batch-E helpers ledger_for, e_row and batch_row; none is called in chain s2n.
- gate v27 keeps `_v26_ledger_step`, and bindings v3 keeps `_v2_evidence`.
- accept v18's training `complete_receipt` is unreachable: chain s2n serves only E-nf.

2.12 **Codec-1 dependency.** An E-nf spec has no predecessor. common v27 `dependencies` therefore binds the producer's phase-plan SHA to the reviewed template launch's own task_spec predecessor (`template_codec_plan_sha`). The request, checkpoint, completion and provenance SHAs are bound as before.

2.13 **Report shape.** The report (schema skillformer_enf_report_v1) embeds enf_count_v1.aggregate unchanged under `aggregate`. It also carries rows, all_unevaluable, outstanding_rows, records, the plan / lock / V0 / tool SHAs, device and torch version. Accept v18 recomputes the aggregate with enf_count_v1 and compares.

## 3. Design tests and carry-forward items → cases (all on 241, CPU, except the walk)
| design | where | result (final bytes t241nf6) |
|---|---|---|
| 1 enf_gate accept + refusals; training common_gate refuses | p2ceval test_1_gate | 12 refusals incl. coverage gap and attempt-id form |
| 2 loader V0 / D0 refused | p2ceval test_2_loader | V0 manifests authenticate; D0 refused |
| 3a codec path (frozen function on the view) | p2ceval test_3a_codec | loads codec-1; D0 SHA, freeze, old-asset refused (V0 mismatch: test 1) |
| 3 worker on CPU (real SceneModel states) | p2ceval test_3_worker | raw / output_only / ego_only 0/8; NaN 8/8; missing key, wrong SHA, other size, malformed shape (CountError), non-checkpoint bytes; nothing written |
| 4 receipt cap | p2ceval test_4_receipt | 36 rows with 400-char reasons 43,214 bytes ≤ 65,536; oversized refused |
| 5 accept v18 | life2c R-ok / R-malformed / R-big / R-fail / R-alluneval | as in 2.6 |
| 6 prepare over all twelve classes | p2cprep 1, 2, 3a-3e, 9 | every class of eng_gates_v3.CLASSES seen; refuse / record / final as in the table |
| 7 stage v21 | p2cprep 1 (real check_batch accepts; 2 runs / max_parallel 2 refused) | |
| 8 walk | CHAIN_S2N/walk_s2n_v1 w4 | 1 SSH call per step; bundle upload FAILED_NO_RETRY; launch LAUNCH_UNKNOWN; readback READBACK_FAILED; ledger unchanged; no ENF_RESULT |
| 8b real route | life2c Route | real stage v21 run_scope, real supervise_and_accept_enf with the real spawn bounded_call, real enf_worker (declared patches), supervisor v18, remote v19, accept v18, gate v27 |
| 9 2a / 2b untouched | sha256sum -c of both frozen lists (13 / 37 OK); 2b suites rerun in t241nf6 | |
| CF1 deadlines in four places | p2ceval 3d (between targets, inside a batch), 5 (at acceptance, before publication, the real bounded_call) | no receipt in every case |
| CF3 report rows | p2cprep 2 (selected attempt and every obligation, incl. the requeue after an OOM), life2c R-ok | |

## 4. Defects found and fixed during implementation
- The 2.3 error-list gap (code).
- Supervisor v17's training assumptions for E-nf (2.1, code; found while tracing the route before testing).
- Test or fixture faults, each fixed in the test:
  - escaped newlines in the fixture and walk;
  - the head constant output_only_frozen_D;
  - Windows paths for server paths in the walk;
  - the run directory the scheduler creates at admission;
  - the template's local task_spec path on 241;
  - the expectation for a failure before the output directory exists (2.7);
  - an expires_at that differed between two builds in the same second.

## 5. Not covered (disclosed)
- The GPU path:
  - the real worker on cuda:0;
  - run v17's post-load observation;
  - the stage's run_one with its startup GPU observation and the batch scheduler running an E-nf run-one child.
  As for 2a and 2b, the first real E-nf action is that demonstration (design section 7, last line). In the tests the route enters at stage v21 run_scope and supervise_and_accept_enf.
- The stage-1 readback wire for an E-nf batch through runner validate. The remote and runner modules are pin cascades; R1 boots the launch and readback payloads in the real remote command.
- A codec producer provenance with wrong roles is not constructed: its SHA is pinned, so any edit fails the SHA check first. The frozen function's role check is the reviewed one.

## 6. Scope
Code review of package 2c only. It authorizes nothing. Each E-nf action needs its own user approval and per-action review, and normally runs only after batch E is complete.
