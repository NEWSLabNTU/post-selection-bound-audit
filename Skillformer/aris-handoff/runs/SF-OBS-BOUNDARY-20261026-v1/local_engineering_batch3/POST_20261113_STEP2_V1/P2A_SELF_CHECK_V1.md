# Package 2a implementation: self-check v1 (2026-11-14)

中文摘要：
- **范围：** 第 2a 包按设计 V2（复审通过 CODEX_REVIEW_ATTEMPT14）实现完毕，包括：
  - 账本、生成器、U 输入包生成器；
  - 第 2 步档链（common/gate/runner v25、supervisor/accept v16、remote v17、executor v15、accept_evidence_v1）；
  - 绑定生成工具；
  - 在策略副本上走真实入口。
- **偏离设计 V2 的实现细节（第 2 节）：** 共 6 处，都已写明原因，没有改动任何登记规则：
  1. 计划固定放在 a4_s2u_plan 文件夹；
  2. 条目名加 a4_ 前缀；
  3. 代码包与任务根目录分开；
  4. 保留修订 v5.4 的认证视图；
  5. C7 计划自带第一段钉住；
  6. 第一段 UNKNOWN 可以不带观测。
- **测试：** 241 上 4 个套件，以及设计测试 1–9 的对照（第 3 节）；本地走查。
- **测试和走查发现并修好的真实缺陷：** 共 6 处（第 4 节）。
- **未覆盖：** 写明了未覆盖的路径（第 5 节）。
- 这只是送审材料，不授权任何服务器动作。

## 1. What was built (files and roles)
| file | role | how produced |
|---|---|---|
| attempt_ledger_v1.py | single history producer (design 3.7) | new |
| step2_entries_v1.py | write-once stage-1 and evidence entry layouts | new |
| prepare_step2_v1.py | deterministic batch generator, serial calibration (3.1, 3.5) | new |
| build_u_inputs_v1.py | U input bundle from C4b/C7 outputs (3.8) | new |
| CHAIN_S2/a4_action_common_v25.py | step-2 profile: identities, task_config (re-runs prepare), bundle, ledger and evidence admission, single-action approval, relaxed coexistence | new (helpers from common v23 as v24 does) |
| CHAIN_S2/a4_action_gate_v25.py | v24 modes and policy writer, plus ledger and entry steps after each policy write | rewritten from gate v24 |
| CHAIN_S2/a4_action_runner_v25.py | v24 flow, plus C7 config, register_launch right before the single SSH call, failure phases | rewritten from runner v24 |
| CHAIN_S2/a4_detached_supervisor_v16.py | stage v19 batch, result v2, checkpoint observation, prefix listing | derive_supervisor_v16.py |
| CHAIN_S2/a4_detached_remote_v17.py | stage-1 set only, plus the read-only C7 mode | derive_remote_v17.py |
| CHAIN_S2/a4_detached_accept_v16.py | stage-1 acceptance, no gates or selection; stage-1 summary builders | derive_accept_v16.py |
| CHAIN_S2/accept_evidence_v1.py | C7 wire check and artifacts-v8 judgement | new |
| CHAIN_S2/execute_delegated_action_v15.py | executor for step-2 actions | derive_executor_v15.py |
| CHAIN_S2/bindings_s2_v1.py | generated plans, request documents, evidence plans | new |
| CHAIN_S2/walk_s2_v1.py | walk to the SSH boundary on policy copies | new (test) |

The derive scripts assert every replacement against the reviewed 241 sources. Their outputs are byte-reproducible: re-running a script on the source gives the same file.

## 2. Implementation details that refine or deviate from design V2
1. **Fixed plan folder.** The plan and the v6.1 excerpt live at `<WORK>/a4_s2u_plan/`, the same for every batch.
   - The earlier in-batch location made the plan depend on its own SHA through the entry name.
   - It would also have given each continuation batch a different plan, breaking "same plan across batches" (3.1).
2. **`a4_` prefix.** Entries are named `a4_s2u_<plan8>_b<n>` because v23's `ROOT_NAME` requires the prefix.
   - readbacks: `_r1..r3`;
   - evidence readbacks: `_e1..e4`;
   - code bundle: `<entry>_bundle`.
3. **Bundle apart from the task root.**
   - Launch controls are written flat into the task root by remote v17's launch.
   - The code bundle (54 files) is a separate upload: the 43-file reviewed `a4_dr_bundle2` with supervisor v15 and stage v17r replaced by supervisor v16 and stage v19, plus stage v19's REVIEWED closure. No name collides with a different SHA.
4. **Amendment v5.4 certified view kept.**
   - Common v25's conflict check and the executor's precheck treat the original diagnostic task `a4_diagb_task_1109` as released when its readback has a certified completion. This uses the reviewed `original_certification_v1.light_check`, verbatim from common v24.
   - Without it, the live policy's historical `LAUNCHED` row blocks every step-2 action; the walk found this.
   - It is a registered amendment rule about one historical row, not rerun-profile policy.
5. **C7 plan pins.** The evidence plan carries the stage-1 pins (size and SHA per run and path). `check_evidence_admission` requires them to equal the stage-1 entry that the ledger names for the row's last attempt. `evidence_target` also requires the plan's terminal and launch SHAs to equal the policy's.
6. **UNKNOWN without an observation.** A stage-1 UNKNOWN row may carry no checkpoint observation. This covers a batch terminal without per-run classes; such a row is OPEN and never has a stage 2. COMPLETE and FAILED rows must carry an observation (UNOBSERVED never appears).
7. **Coexistence (11-13 relaxation, NB3).**
   - No window, no job records, no quiet minutes. Unassigned same-account processes are recorded.
   - A row naming our WORK root outside the target's exact marker tree stops the action. The tree check is common v24's `target_tree`, kept with the step-2 command lines.
   - The launch needs no free VRAM at the probe.
8. **Approvals.** One `USER_APPROVAL_<ACTION>.json` per action, with the body-bound token, the review pins and the required scopes. Each action is approved separately, with no batch-call wrapping (design 3.4).

## 3. Tests and design-test map (241, CPU, nice 10; each run after a read-only probe with a CLEAR inspection)
| design test | where | result |
|---|---|---|
| 1 paused never-started row, then continuation | ledger1 test_1; prep1 test_continuation (real stage v19 check_continuation) | pass |
| 2 blocking (pending launch before C7, UNKNOWN, transport, stage 2 pending, incomplete with rereads 0; timed-out launch not withdrawn; launch refused before SSH withdrawn) | ledger1 test_2, test_2b, test_2c | pass |
| 3 reread success, no duplicate | ledger1 test_3; ubuild1 reread | pass |
| 4 exhausted reread | ledger1 test_4 | pass |
| 5 reread transport | ledger1 test_5 | pass |
| 6 OOM retry with the prior history kept (tier A; tier B with REGISTERED_OOM; NOT_OOM) | ledger1 test_6 | pass |
| 7 ledger integrity | ledger1 Integrity | pass |
| 8 end to end to U from real chain pieces | chain1: supervisor v16, remote v17 (stage 1 and C7), accept v16, accept_evidence_v1, ledger, builder, compute_u_v4 | pass (U = 19,200; NUMERIC gives STOPPED_REPORT; tampered provenance refused) |
| 9 calibration parallelism 2 refused | prep1 test_determinism_and_serial; common v25 task_config | pass |
| walk (test 7 of V5) | walk_s2_v1 ws2_w5: uploads, launch, readback r1, each to one injected SSH call; ledger pending, then stage1_transport | pass |

prep1 also runs the REAL stage v19 `check_batch` in a subprocess, with the generated bundle as module root. All six calibration requests pass entry v2, boundary v17 common_gate, the A4 native plan gate and the codec-1 reference.

## 4. Defects found by tests and the walk, and fixed (all before review)
1. Ledger re-verification of older versions with tier-B rulings. The fix applies only the rulings whose exact accepted failure record is present in that version; the current version is still validated with the full set.
2. The plan path depended on its own SHA (section 2.1).
3. A stale template binding (pre-evo, 243 era) was replaced by the last reviewed 241 binding (BATCH_LIVE5 qout1001).
4. Executor: `c.coexist` was not exported by common v25. The fix uses the directly imported coexistence_evidence_v2.
5. Executor: `parse_probe`'s parameter `coexist` shadowed the module. The fix is an unshadowed alias.
6. Common v25 lacked the amendment v5.4 certified view (section 2.4).

Each fix was generalized before rerunning. For example, the ruling filter covers every older-version case, not only the one that failed.

## 5. Not covered, or covered only by unit checks (stated, not hidden)
- **Walked only after the first real stage 1:** the evidence readback through executor, gate and runner. It needs a released COMPLETE stage-1 readback, which only a real server reply provides. Its parts are covered by chain1 (real remote v17 C7 mode, accept_evidence_v1, ledger stage2) and by common v25's admission checks.
- **Withdrawal path through the gate:** `launch_withdrawn` (a runner refusal between `register_launch` and the SSH call). It is covered by ledger1 at the ledger level, not walked.
- **Stage 1 with a non-COMPLETE terminal:** the gate writes UNKNOWN rows (stage1_summary's else branch). It is not exercised by a test.
- **Supervisor v16 detached dispatch:** watchdog, state and sweep were inherited unchanged from v15 and tested there (sup15_241). Only `finish_batch` and `classify_run` are exercised here (chain1).
- **Server-side performance with six 38,400-update runs:** wire sizes are covered by caps (stage 1: completion receipts only; C7: at most 1.5 GiB of base64 over six runs). Real sizes are measured at the first real readback.

## 6. Scope
No server action, upload, launch or readback has been performed, and none is authorized by this package. The calibration batch needs three things from the user:
- the window and storage confirmation;
- a separate approval for each action;
- the per-action reviews.
