# Rerun chain for the diagnostic screen (16 h attempts): design v2

> 中文摘要：针对设计复审第 1 轮（BLOCK，5 项）的修订。
> - **每个动作只重跑一条 run。** 顺序固定（lraw → lout → qraw → qout），每个动作开始前，都用已验收的全部结果重新判定下一步。
> - **一次性额外尝试的台账就是入口名。** 入口名由 (原批次, run_id) 唯一确定，所以任何入口、任何根目录下都不可能出现第二次。
> - **重跑 profile 写死在代码里：**
>   - 只允许 L/Q 的 12 条 run；
>   - 上限恰好 57,600 s；
>   - 请求与原请求逐字段比较，只有 3 个字段可以不同；
>   - 闭包和 purpose 固定。
> - **复用原 bundle，不再上传。** 新调度器 v17r 作为任务控制文件随 launch 发送。
> - **证据契约：** §2 的每个判定量都写明来源和绑定方式，并区分原批次和重跑两种情况。证据缺失或矛盾时，归入 (四)。传输失败或未解决的占用不算 run 的认定结果。
> - **批准：** 每次重跑都要用户的新批准，只记录用户原话，不从旧委托拼装。共存的依据是 11-09 的底线原话；CL107 的回复只用于 CL107 本身。
> - **放行门槛：**
>   - 距 supervised deadline 和距授权到期，都至少要剩 T + 660 s；
>   - GPU 等待余量为 24 h；
>   - 每个动作的窗口约 40.2 h，需要用户重新确认安静期。
> - **其余三项：**
>   - 继承 gate/runner v23 和 accept v14 的全部检查；
>   - 新增预算估算工具（§5.4）；
>   - 修订条目追加一段窄补充（v5.1），把调度器的上述差别写明。

Author: Claude Opus 5.5, 2026-11-10. It supersedes v1 (`RERUN_CHAIN_DESIGN_V1.md`, `ae5c3634…d141`). Review of v1: `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1/RESPONSE_TEXT.md` (BLOCK).

**Authority**
- Time-limit amendment v5, approved by the user at about 10:15 local on 2026-11-10 (`aris-handoff/AMENDMENT_REQUEST.md`, last entry).
- The user's instruction, given in the same message, that operational decisions like these are Claude's to make.
- The narrow addendum v5.1 to that entry (§9 of the entry, added with this design), which records the scheduler differences below. See §7.

## 1. Changes from v1

| Review item | v1 | v2 |
|---|---|---|
| 1 Exact profile | Roster ⊆ the 18-run grid; cap ≤ 57,600 s; one chain also serving batch E and the formal batches | Profile `diag_rerun` fixed in code: one run from the 12 L/Q runs, cap exactly 57,600 s, request/policy diff against the original limited to the §3.2 fields, closure and purpose fixed. E and formal batches get their own profiles and share only transport and scheduling helpers (§2). |
| 2 Selection stop rule | Static multi-run queue | One run per action. The next run is recomputed from all accepted results before each action. The one-extra-attempt ledger is the entry name, which is fixed by (original batch, run_id) (§3). |
| 3 Evidence | Not specified | Evidence contract for every operand of amendment §2, for the original v14 readback and for the rerun readbacks (§4). |
| 4 Approval | Assembled from the old delegation plus a quiet-window answer | A new, explicit user approval per rerun, recorded verbatim and bound to the plan SHAs before init. Coexistence rests on the 11-09 bottom line; the observed processes are checked against it. The original readback and occupancy release are prerequisites (§5). |
| 5 Window | Window formula only; admission at `T + 120 s` | Admission guard `T + 660 s` against both deadlines, a separate GPU-wait allowance, and a per-action window. The §3.3 reconciliation is in addendum v5.1 (§6, §7). |
| Carry-forward | Partly listed | Gate/runner v24 listed with the v23 checks; accept v15 keeps the v14 checks; budget estimator added (§8). |

## 2. The `diag_rerun` profile (fixed in code)

`a4_action_common_v24.py` keeps the `diag_batch` profile of v23 byte-for-byte in behaviour. It adds a second, separate profile, `diag_rerun`. The only input that varies is the run ID. Everything else is either a code constant or derived from the original batch's pinned plan.

**Code constants**
- The original batch: task entry `a4_diagb_task_1109`. Its launch plan is pinned by SHA `3e379c2d164f4646c7f43d7ae50fe1cfb7ffcf9f5eabce7c20595c7811ad0ff4` (`BINDINGS_V1/LAUNCH_FINAL.json`). Its bundle entry is `a4_diagb_bundle_1109`, with upload plan `5b05f76e…509c`.
- The eligible runs: the 12 IDs `lraw1001…1003`, `lout1001…1003`, `qraw1001…1003`, `qout1001…1003`. The six B runs are refused.
- The fixed order (amendment §3.4): lraw1001, lraw1002, lraw1003, lout1001, lout1002, lout1003, qraw1001, …, qout1003.
- The cap: `RERUN_SECONDS = 57600`. Equality is required in the request's `limits.seconds`, the policy's `calibration_pilot.limits.seconds` and the manifest. A shorter cap is refused.
- The other limits equal the original `RUN_LIMITS`: output bytes 46,137,344 and GPU cap 8,192 MiB.
- The scheduler controls: `max_parallel = 1`, `max_admissions = 5` (as in v17), `poll_seconds = 60`.
- The closure: the v23 `REVIEWED` map unchanged (trainer v6, run v15, boundary v15, diagnostic entry v1 and the rest). The purpose is `A4_stabilization_diagnostic_batch`, which the unchanged diagnostic entry requires.
- Entry names, derived from the run ID (short, for the Windows path limit):
  - task `a4_dr_<run_id>`, for example `a4_dr_lraw1001`;
  - readbacks `a4_dr_<run_id>_r1`, `_r2`, `_r3`.
  - Any other name for this profile is refused.

**Reuse of the original bundle (no new upload)**
- The rerun uses the bundle already on the server, `a4_diagb_bundle_1109`. Its accepted upload receipt in the policy is a dependency of every rerun launch, as in v23.
- Remote v16 re-verifies every bundle file by SHA at launch, as v15 does.
- The new scheduler `a4_remote_stage_v17r.py` is not in the bundle. It travels as one more task control file, with its SHA in the plan payload and in `launch.files`. Supervisor v15 runs it from the task root for `diag_rerun`, and runs `bundle/a4_remote_stage_v17.py` for `diag_batch` as before.
- Benefit: the request's model sources, plan path, codec-1 paths and role stores keep their original paths. So the request differs from the original in exactly three fields.

**Request and policy diff against the original (exact)**

For run R, common v24 loads `request_R.json` and `policy_R.json` from the original launch plan's payload; that plan is pinned by the constant SHA above. It compares them with the rerun's files.

| File | Allowed differences | Everything else |
|---|---|---|
| `request_R.json` | `limits.seconds`: 21,600 → 57,600; `attempt_id`: `a4_diagb_task_1109_R` → `a4_dr_R`; `output_dir`: the new task root's `runs/R/training` | equal as parsed JSON, including training block, diagnostic block, `a4_designated`, codec-1 references, data artifacts, model sources, closure SHAs, plan SHA and preregistration SHA |
| `policy_R.json` | `calibration_pilot.limits.seconds` (as above), `calibration_pilot.request_sha256` (the new request), `calibration_pilot.expires_at` (the new projected expiry) | equal as parsed JSON, including purpose, device and tool SHAs |
| `task_spec.json` | `stage` = `diag_rerun`, schema `skillformer_a4_diag_rerun_v1`, `runs` = exactly the one row of R (new paths), `run_heads` = {R: head}, `batch_output_dir`, `max_parallel` = 1 | `module_root`, `module_sha256`, `plan`, `predecessor`, `reuse_conditions`, `shared`, `a4_reuse_registration`, `max_admissions` and `poll_seconds` equal the original spec |

**Separation from batch E and the formal batches.** v1 proposed one parameterised chain for all three. v2 drops that.
- `diag_batch`, `diag_rerun`, E and formal each have their own profile with their own eligibility, authorization and acceptance rules.
- What they may share: the SSH transport, wire and process helpers, and the scheduler's admission check, process-group ending and bounded logs.
- E and the formal batches are designed separately in the formal chain; stage v18 there is already separate.

## 3. Ordered single-run actions and the one-extra-attempt ledger

**One run per action.** Each rerun action holds exactly one run. That makes every point at which a result can change eligibility also an action boundary.
- A possible alternative is a multi-run wave that stops admitting after the first child exit. It would leave the runs it never admitted as not-started extra attempts. Amendment §3.1 treats those as exhausted, so the wave was rejected.
- Throughput does not suffer. With other users holding GPU memory, only one 10,240 MiB admission fits at a time anyway.

**`amended_state_v1.py`** (new, reviewed with the chain) decides the next step before every action.
- **Inputs:**
  - the original batch's accepted readback;
  - every accepted rerun readback;
  - the live policy.
- **Method:**
  - It classifies every attempt with `classify_attempt_v1` (§4).
  - It applies amendment §4: run states, candidate states and the selection table.
- **Output:** exactly one of the following, together with the per-run table.
  - `NEXT_ATTEMPT(R)`: R is the first run, in the fixed order, that belongs to the candidate being decided, is pending, and has no extra attempt yet. The candidate being decided is L while L is pending; it is Q only after L is out.
  - `SELECT_L` or `SELECT_Q`, with the handoff of amendment §5.2.
  - `STOP_3_4_3`: both candidates are out.
  - `STOPPED_EXHAUSTED`: L is stopped, or L is out and Q is stopped. This is reported to the user.
  - `UNRESOLVED_ACTION(entry)`: an action exists without a terminal acceptance (§4.4). This is reported to the user.
- **Accounting check.** The tool refuses to produce an output unless the set of `diag_rerun` task entries in the policy equals the set of rerun attempts it classified. No attempt can stay hidden.

**Launch preconditions** (checked by gate v24 and executor v14; a failed check refuses before init):
1. The manifest (§3.1) names R, and the pinned `amended_state` output says `NEXT_ATTEMPT(R)`.
2. The `amended_state` output was computed from the current policy: its recorded policy SHA equals the policy SHA that the executor reads at its precheck, before it writes anything.
3. The original readback `a4_diagb_readback_1109` has completed with outcome `COMPLETE` (BATCH_TERMINAL), and the original task's occupancy has been released and committed. If the original readback ends in any other outcome, no rerun is prepared, and Claude reports to the user.
4. Every earlier rerun has an accepted terminal readback with released occupancy. The existing rule that no other occupancy is active still applies, so two actions can never overlap.
5. **One extra attempt per run.**
   - No policy entry named `a4_dr_<R>` exists, in any state. That is the gate's existing one-shot check.
   - No local record folder `A4_ACTIONS/a4_dr_<R>` exists.
   - The entry name is a function of R alone, and the remote root is derived from the entry name. So no other entry or root can carry a second attempt for R.

**3.1 Batch manifest.** The manifest is small and SHA-pinned in the plan payload. It carries:
- `stage = diag_rerun` and the run ID;
- the pin of the `amended_state` output and of the classification report it used;
- the per-action window (§6);
- the derived entry names.

Every field is checked against the code rules; none of them overrides a rule.

## 4. Evidence contract for `classify_attempt_v1`

`classify_attempt_v1.py` applies amendment §2 to one attempt of one run. It reads only the accepted readback record of that attempt.

### 4.1 Re-verification of the readback

1. **Record.** The readback entry's local record `A4_ACTIONS/<readback entry>/ATTEMPT1/` must exist, and:
   - `SUMMARY.json` has status `READBACK_PASS`;
   - the SHA of `stdout.bin` equals `SUMMARY.stdout_sha256`;
   - `stderr.bin` is empty.
2. **Policy.** The policy entry of the readback has `completed_action = task-readback`, and its `readback_result` equals the summary's verified outcome.
3. **Re-acceptance.** The reviewed acceptor of that chain re-runs `verify_wire` over the saved `stdout.bin`, using the pinned task plan, readback plan and launch SHA:
   - accept v14 for the original batch;
   - accept v15 for the reruns.
   - Its outcome must equal the recorded one, and every returned artifact must equal the bytes under `RETURNED/`.
   - So every operand below comes from bytes that the reviewed acceptor has bound to the supervisor's terminal envelope, and not from a second parser.
4. **Outcome.** The outcome must be `COMPLETE`, which means a BATCH_TERMINAL envelope. Any other outcome is handled in §4.4.

### 4.2 Operands

All instants are server UTC: the scheduler rows, the launch receipt stamp and the policy expiry are all written on the server. No local clock conversion is involved.

| Operand (amendment §2) | Source | Binding |
|---|---|---|
| Final admission row | `batch/batch_state.json` → `runs[R].admissions[-1]`: `admission` k, `pid`, `started_at_utc`, `finished_at_utc`, `exit_code`; plus `runs[R].status`, `runs[R].exit_code` and `runs[R].overdue_terminated` | file SHA = terminal `details.batch_state_sha256`. Linkage rules below. |
| Its stderr | `child_a<k>_stderr.bin` for that k | size and SHA = the terminal's `child_logs` pin for R |
| Training files | `training/…` files of R | the terminal's `files` pins for R |
| T (approved cap) | `request_R.json` → `limits.seconds` (21,600 original; 57,600 rerun) | the task plan payload, pinned by the policy's plan pin |
| Authorization expiry | `policy_R.json` → `calibration_pilot.expires_at` | same |
| Supervised deadline D | Original batch: launch receipt (`value["launch"]`, bound by `launch_sha256` to the policy's `launch_result`): `server_started_at` S and `timeouts.inner` I. The receipt is stamped after the bootstrap's monotonic origin and before the launch handshake deadline (origin + 300 s), so D lies in [S + I − 300, S + I]. Rerun: also `batch_state.json` → `supervised_deadline_utc`, which v17r writes at start from its monotonic deadline. | Original: §2.C uses the lower bound S + I − 300. Rerun: `supervised_deadline_utc` must lie in [S + I − 300, S + I]; otherwise class (四). |
| Admission guard (rerun only) | `admissions[k].guard`: `remaining_supervised_s`, `remaining_auth_s`, `required_s` = T + 660 | written by v17r; the classifier recomputes it from D and the expiry and requires agreement |
| `training/` absent (route (二)) | Rerun: the terminal's `training_dir_present` for R (supervisor v15, `lstat`) | Original batch: not available (supervisor v14 makes no such attestation); only the `diagnostics.jsonl` route can apply |

**Final-admission linkage (all must hold, or class (四)):**
- the admissions are numbered 1…n without gaps, and k = n;
- row n has `finished_at_utc` and an `exit_code` equal to `runs[R].exit_code`;
- the run's status agrees between `batch_state.json`, `batch_result.json` and the terminal's scheduler status;
- the pinned child logs are exactly `child_a1…an_std{out,err}.bin`;
- every `gpu_checks_a<m>` directory has m ≤ n.

The `training/` files and `overdue_terminated` belong to admission n by construction:
- stage v17 readmits only after exit code 3 with `training/` absent;
- an overdue child is killed and never exits with 3.

### 4.3 Classification rules

- **Amendment §2, unchanged.** D first, then "H reached", then the exception classes (一)–(三), then (四). G applies on every route.
- **Missing or contradictory evidence → (四):**
  - a missing operand;
  - a pin mismatch;
  - a linkage failure;
  - D outside the receipt bounds;
  - a guard disagreement.
- **Class (三):**
  - `NOT_STARTED_GPU` is a final row with exit code 3 and `training/` absent, after `max_admissions` admissions;
  - `NOT_STARTED_DEADLINE` is a run with no admission, or whose last refusal was followed by the deadline;
  - in both cases the v14 acceptor's existing not-started evidence checks must pass.
- **The original batch's admission gap.** Stage v17 admits with only T + 120 s left. A run admitted with between T + 120 s and T + 600 s left fails §2.C, even if its own cap ended it, so it falls in (四).
  - This is the approved v5 rule and is not changed here.
  - If such a run occurs, Claude stops before using the classification and reports the run to the user.
  - The reruns cannot hit this gap because of the guard in §6.

### 4.4 Outcomes that are not run classifications

The following are reported as `UNRESOLVED_ACTION`:
- a readback transport failure (`READBACK_FAILED`);
- `UNRESOLVED`;
- `RUNNING_BY_READBACK`;
- `WATCHDOG_KILLED`;
- a batch failure envelope.

None of them is a class of amendment §2, so none of them enters §4 of the amendment.

| Readback result | Next step |
|---|---|
| `RUNNING_BY_READBACK`, transport failure | Readback `_r2`, then `_r3`, each after the previous one has ended. They are covered by the same user approval (§5). |
| `UNRESOLVED`, `WATCHDOG_KILLED`, failure envelope | No further rerun action. Claude reports to the user. |

- The run's extra attempt is used, because its entry exists. Whether anything follows is the user's decision, outside this amendment.
- An occupancy that is not released blocks every further launch through the existing active-occupancy rule.

## 5. Approval and coexistence

**A new approval per rerun.**
- Executor v14 requires `RERUN_APPROVAL.json` in the action's bindings before init. It holds:
  - `request_verbatim`: the exact message Claude sent to the user. It names the run ID, the manifest SHA, the launch plan SHA and the three readback plan SHAs, and it states the signal, unknown-process, storage and batch-evidence scopes word for word.
  - `user_reply_verbatim`: the user's reply. It must be a non-empty, explicit approval.
  - `quiet_question_verbatim` and `quiet_answer_verbatim`, when this message also refreshes the quiet window.
  - `review_response`: the pin of the per-action review PASS. The amendment requires its own plan, review and approval for each extra attempt.
    - The per-action review covers the manifest, the `amended_state` output, the previous attempt's classification, the launch and readback plans, and the request/policy diffs.
    - The reviewer is the Codex relay or the API reviewer (gpt-6-astra xhigh with the ARIS prompt). The reviewer's identity is recorded.
- **Gate v24 checks:**
  - the scope strings are in `request_verbatim`;
  - the plan SHAs named there equal the actual plans;
  - the review is pinned and says PASS;
  - the reply is newer than the review.
- **No reuse of earlier texts.** The executor never fills the approval text from `USER_DELEGATION_READBACK_V1.md`, the 11-10 night delegation or the v13 text templates. Those still govern only the original readback.
- **The executor's own sentences.** It appends its factual sentences (probe, VPN, clock, quiet window) in a separate field. They are not part of the user's words.
- **Readback approval.** The readbacks `_r1`–`_r3` of R are approved in the same message. Their plans depend only on the launch plan, so all four SHAs are known before the request is sent.

**Coexistence.** The basis is the user's bottom line of 2026-11-09:

> 后续所有的任务只要不kill另一主线的进程就行……我们这边可以挤占资源，不kill就行。

It is recorded in `OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json` and covers any same-account process of the other mainline. The CL107 reply is cited only for CL107.
- At each action, the executor lists the other-mainline processes that the probe saw (identified by the root `/mnt/disk1/thsxw/unitraj_av2_v1`, as v13 does), with their GPU MiB, and writes that list into the approval record.
- Any other same-account process outside our own roots is not covered by that decision. It falls under the existing unknown-process scope: only pid, comm, ppid and starttime are kept, and it is never signalled.
- Nothing in this chain signals any process other than our own marker-owned tree.

**Launch only with free GPU memory.**
- For a rerun launch, the executor passes `gpu_needed_mib = 10,240` (cap + margin) to the probe check.
- If the probe sees less free memory, the launch is refused before init, and Claude probes again later. Refusing here does not use the attempt.
- The v13 batch launch passed `None`.

**Quiet window.** The user's current confirmation ("至少4天" from 2026-11-08T10:15Z) ends at 2026-11-12T10:15Z. That does not cover one rerun window (§6). So the first rerun approval message also asks for a fresh confirmation. The executor's existing quiet-window checks (derivation, freshness at init/open/run) are kept.

## 6. Admission guard and window (decided)

- **Cap:** T = 57,600 s.
- **Admission guard** (stage v17r, at every admission including readmissions):
  - Admit only if `now + T + 660 s ≤ D` and `now + T + 660 s ≤ authorization expiry`.
  - 660 s is the 600 s of amendment §2.C plus 60 s. The 60 s covers the time between the guard check and the `started_at_utc` stamp, which is taken after `Popen`.
  - Otherwise v17r stops admitting, and the run's status becomes `NOT_STARTED_DEADLINE`.
  - With the guard, T_cap ≤ D − 600 s and T_cap ≤ expiry − 600 s hold for every admitted attempt.
  - The run's own end comes no later than T_cap + 120 s (child grace) + 10 s (overdue grace) + 2 s (log join). That is within [T_cap, T_cap + 600 s]. The trainer's budget check raises only once `monotonic ≥ deadline`, so it never stops early.
- **GPU-wait allowance:** W = 24 h by default.
  - If the user's quiet window is shorter, the preparer may lower W so that the action fits, but never below 4 h. The manifest records the chosen W, and the per-action review sees it.
  - A rerun that is never admitted is exhausted (amendment §3.1), so the wait allowance protects the only extra attempt.
  - In the hourly monitoring of the original batch (2026-11-09 22:24 to 2026-11-10 09:37 local), each wait for an admission or readmission ended within about 2 h, including the two post-load refusals. Earlier hours were not monitored. 24 h gives a wide margin.
  - The window is only a ceiling. When GPU memory is free at launch, the action ends about 16 h later.
- **Per-action window:** `action_seconds` = W + T + 660; with the default W that is 144,660 s (40 h 11 min), and with the minimum W 72,660 s (20 h 11 min). Both are within the 72 h batch ceiling. The plan's existing transport and teardown margins come on top. The run authorization and the quiet window must cover the whole action, as v23 requires.
- **Planning figure:** at the observed 2.25 s/update, one run needs about 12 h. Six L reruns run one after another take about 72–80 h of GPU time, plus the gaps between actions.

## 7. Narrow change to amendment §3.3 (addendum v5.1)

Amendment §3.3 says the stage variant differs from v17 only in accepting a subset and in the 16 h cap. v2 needs four more differences, all operational. They are recorded as addendum v5.1, §9 of the amendment entry; the approved text above it is unchanged.
1. One L/Q run per action, with `max_parallel` = 1.
2. The admission guard `T + 660 s` against both D and the authorization expiry, replacing `T + 120 s` against D only.
3. `batch_state.json` records `supervised_deadline_utc`, the run's authorization expiry and the guard values of each admission.
4. Supervisor v15 attests `training_dir_present` for each run.

The training closure, the admission rule (cap + 2,048 MiB), readmission, process groups, overdue handling and logs are unchanged.

## 8. Carried-forward checks and the downstream handoff

**Gate and runner v24** (they choose the remote module sources and build the launch config; versioned with the chain). They keep every v23 check:
- the exact upload receipt (here the original bundle's) and the accepted D0/V0 stores;
- the codec-1 predecessor;
- distinct owned roots;
- writer and return caps;
- single-use probe and VPN evidence;
- the clock conversion and the projected expiry;
- the locked target/marker binding.

New in v24:
- the runner selects supervisor v15 and remote v16;
- for `diag_rerun` it adds `a4_remote_stage_v17r.py` to the task controls.

**Accept v15** keeps every v14 check:
- exact run-set equality across the approved manifest, spec, scheduler result, terminal envelope and returned evidence (a matching count is not enough);
- the completion, provenance, checkpoint and recorder checks;
- the watchdog and supervisor clearance;
- the independent zero census before occupancy release.

What changes in v15:
- For `diag_rerun` it computes no §3.4 selection. Selection comes only from `amended_state_v1`.
- It also validates the new state fields (§4.2) and `training_dir_present`.

**Downstream handoff.**
- `compute_u_v3`:
  - takes only the `SELECT_*` handoff of `amended_state_v1`;
  - keeps `U_RULE_VERBATIM` unchanged;
  - computes nothing for any other outcome.
- `estimate_budget_v3` (amendment §5.4, new, separately reviewed):
  - It uses the amended selection and the timings of the accepted attempts: training seconds and updates from the provenance of the selected candidate's complete runs.
  - It is a prerequisite for the stage-2 budget confirmation, which stays the user's.
- **Kept alongside the amended result:**
  - the original 6 h result (`verified.selection` of accept v14);
  - the per-attempt disclosures of amendment §8.

## 9. Order of work

1. Write common v24, stage v17r, supervisor v15, remote v16, accept v15, gate/runner v24, executor v14, the preparer and the bindings builder.
2. Write `classify_attempt_v1`, `amended_state_v1`, `compute_u_v3` and `estimate_budget_v3`.
3. Run the CPU tests on the server:
   - synthetic readback records for every row of the self-check table;
   - the real-entry walk on a policy copy up to the SSH boundary.
4. Send the whole set to Codex for review.
5. When the original batch ends:
   - run the delegated readback (checklist v7);
   - run `classify_attempt_v1` on the 18 original runs, then `amended_state_v1`;
   - if the result is `NEXT_ATTEMPT(R)`, prepare the action, have it reviewed, and send the user the approval request (with the quiet question in the first one);
   - launch, read back, and repeat.

## 10. Not changed

- **Diagnostic training definition:** trainer v6, run v15, boundary v15, the diagnostic entry, the recorder block and the cadences.
- **Reviewed transport and probes.**
- **Admission rule:** cap + 2,048 MiB.
- **Never signalling or interrupting the other mainline.**
- **Amendment v5 text above addendum v5.1:** §3.4 thresholds, the selection rule, the retry rule of the preregistration, and the contract.
