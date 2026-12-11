# Self-check before code review: batch approval (amendment v5.2, design v4)

Author: Claude Opus 5.5, 2026-11-11. Same-family self-check, not a review.

中文摘要：
- 按设计 v4 实现，逐条对照见下表。另有一项设计里没写、实现中加上的加强：**轮次检查**。包装器只在"轮到该项"时才放行探针和时钟：
  - 启动：amended_state 在当前账本上恰好给出该项，且视图与 manifest 一致；
  - readback：目标 launch 处于活动状态，且该 readback 尚未开始；
  - 上传：bundle 条目还不存在。
- 测试结果：
  - 本地轻量测试（241 配置）：approval 6/6，calls 13/13；243 配置拒绝批次。
  - 走查 wb2：第 2 项在同一份批准下走到 runner 的注入 SSH，探针、时钟、动作各 1 次；轮次不对的 Q 项探针被拒，SSH 0 次；L 确定失败分支转到 Q 条件项。
- 服务器回归见文末。

## 1. Design-to-code map

| Design | Code | Test |
|---|---|---|
| §3.2 validity rule only (no reply-dependent field) | common `check_validity_rule`, spec key `validity`; prepare `batch_spec(..., until)` | `spec_other_reply_days`, `spec_valid_until_field` |
| §3.3 body names the rule | `validity_text`, `batch_body_names`; prepare `batch_body` | `body_lacks_validity_rule` |
| §3.6 deadline derived per check | `batch_valid_until(spec, approval)` = min(window end, reply + 7 d, until) | `test_delayed_reply` (10-day window, replies 1 day apart, fixed until, after-validity refusal) |
| §3.5 independent rebuild | `rebuild_plan(spec, record, key, plan)` from `rerun_identity(member run, k)`; `validate_plan` first | `launch_of_another_run`, `launch_other_root`, `readback_other_entry`, `readback_other_target_entry`, 3600 s, return cap |
| §3.7 shared pre-call check | `batch_call_window(view, at, reserve)` | sequence tests below |
| §3.7 wrapper, fixed slots | `batch_call_v1.run`: member check, window/records, reserve, [turn], slot `BATCH_CALLS/<entry>/a1_<kind>/` by exclusive mkdir, re-check, one tool call, RESULT | `test_slots`, `test_real_probe_tool_once`, `test_production_guards` |
| §3.7 executor binding | executor (derive_executor_v14 swap): `batch_call.check_evidence` for both slots; live mode only the fixed ledger | `test_executor_evidence`; walk wb2 |
| §3.7 monitor | `authorize`: `batch_call_window(record, at, 120)` for members | `test_monitor_reserve`, `test_expired_zero_ssh` |
| §3.7 runner | unchanged: `validate_approval` -> `check_rerun_approval` at the current time, immediately before `transport_once` | `test_runner_revalidates`; walk wb2 (accepted path) |
| §3.8 exact inventory | `BATCH_CODE_NAMES` + `BATCH_DEPENDENCIES`, `batch_inventory`, `code_closure` (241 only) | `test_inventory`: fresh interpreter, lazy original-readback chain, clock helper, transport, gate writer; equality |
| 241-only | `check_batch_spec`, `code_closure`, prepare `batch_spec` require `SSH_ENDPOINT in BATCH_SITES` | `Profile243.test_refused` (RERUN_V1) |
| §4 progression 2, 3 | `walk_batch241_v1.py` | wb2: PREPARE, LAUNCH2, LFAIL |

## 2. Adversarial cases (the fixed slot, [R3-1])

| Attempt | Result | Where |
|---|---|---|
| same action and kind, new label | FileExistsError before SSH | `test_slots.other_label` |
| repeat after exit 2 | refused, 1 SSH total | `after_failed` |
| repeat after timeout (tool raised) | refused | `after_timeout` |
| copied bindings folder | same entry, same slot: refused | `copied_bindings` |
| relocated member for the executor | member pin path differs: refused | `test_executor_evidence.relocated_member` |
| two threads, two labels | exactly one SSH, other FileExistsError | `concurrent` |
| distinct actions | own slots (launch, readback1, upload of item 1; item 2's launch) | `own_slots` |
| expired between claim and call | RESULT called false, no SSH, slot stays used | `test_expiry_inside_wrapper` |
| test entry on the production ledger / real tool on a test ledger | refused | `test_production_guards` |
| item not on turn | refused before the slot, 0 SSH | walk wb2 `turn_refusal` |
| crash after mkdir, before CALL.json | slot used; new call FileExistsError; executor FileNotFoundError | `test_crash_states` |
| crash after CALL.json, before RESULT.json (KeyboardInterrupt in the tool) | the same | `test_crash_states` |
| test entry inside BATCH_CALLS / on the live policy | refused | `test_ledger_not_redirectable` |
| executor on the live policy with another ledger | refused at inputs, 0 subprocesses | `test_ledger_not_redirectable` |

## 3. Implementation notes and limits (disclosed)

- **Turn check (new, beyond the design text).** It is the wrapper's addition. For a launch it recomputes amended_state on the policy: the live policy in production, a copy in tests. The executor's own launch precheck is unchanged. The unit tests of slots and validity call `test_main` without a policy, so they do not exercise the turn check. The walk exercises it.
- **Failure handling.** A failed or uncertain call keeps its slot. The batch then needs the user for that action. No replacement procedure exists.
- **Expired-executor case.** It was run with policy `no_policy.json` (absent). The executor's refusal reason "past its validity" is asserted, and there were zero subprocesses.
- **Walk fixtures (test only, disclosed in the walk header):**
  - the original classification;
  - item 1's terminal registration with TEST_PASS_FIXTURE (or DEFINITE_FAIL);
  - the synthetic review;
  - the probe output, a recorded 241 probe from walk k8, with its operator inspection labelled TEST WALK;
  - the clock's server time, the local time (offset 0);
  - the action SSH, an injected stub that exits 255.

  The VPN checks wbv1 and wbv2 were real.
- **Tests run locally, as before.** The batch suites are light (JSON and SHA work) and pin local plan files. The chain's other suites ran on the servers.
- **Still required before the first preparation.** The mixed-site check on the real original readback (live policy; the original via the original-site process; no mock).

## 4. Regression and walk results

- **Local, 241 profile:** `test_batch_approval_v1` 6/6 and `test_batch_calls_v1` 13/13 (the crash-state and ledger cases come from the design round-4 notes). In the 243 profile, both refuse batches as expected.
- **243 `b2reg`, after the changes:** chain24, chain24r1, classify, cpass, stage17r, sup15, probedesc, siteiso. 75/75 pass. Before that: probe s243p_b2t1, inspection CLEAR.
- **241 `t241b2`:** site241, stage17r, classify, sup15, wdretry, probedesc, rbcensus, siteiso. 62/62 pass. Before that: probe s241p_b2t1, inspection CLEAR.
- **Walk wb2:** PREPARE, LAUNCH2 and LFAIL, as in §1.
- **Wording.** Design v4's Chinese summary says "新增已复审的包装器". It should read "待代码复审的包装器", per design round 4's note. The approved design bytes were left unchanged.
