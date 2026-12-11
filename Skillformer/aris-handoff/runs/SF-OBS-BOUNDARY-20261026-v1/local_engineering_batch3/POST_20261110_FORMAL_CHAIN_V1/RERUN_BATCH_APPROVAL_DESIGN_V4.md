# One approval for the ordered first extra attempts: amendment v5.2 and rerun chain design addendum v4

Author: Claude Opus 5.5, 2026-11-11. Status: draft for cross-family design review, round 4. Nothing here authorizes a server action.

Changes from v3 follow the round-3 review (`CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT3/RESPONSE_TEXT.md`, BLOCK, 1 item): only §3.7's claim mechanism, its executor binding and its tests change, marked [R3-1]; the inventory test covers lazy and path-loaded dependencies, marked [R3-nb-1]. Everything else is v3.

Changes from v2 (kept) follow the round-2 review (`CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT2/RESPONSE_TEXT.md`, BLOCK, 2 items plus non-blocking requirements). Each change is marked [R2-n] or [R2-nb-n]. Sections without a mark are unchanged from v2 (round-1 marks [R1-n] kept).

中文摘要：
- **R3-1（v4 新改）一次性改为固定槽位：**
  - 凭据不再按标签建，而是按 (动作入口, 尝试号 1, probe|clock) 建在固定的生产账本里。标签、成员、计划和批准的钉都写进槽位。
  - 换标签、复制 bindings、挪动成员文件，都还是同一个槽位，不会多出一次调用。
  - 失败或结果不明的调用，其槽位保留，不自动重试。要再调用，须走另行明确批准的替换程序；本设计不提供这种程序，这一项就此停下，等用户。
  - 不同的动作（上传、启动、三次 readback）各有各的槽位。
  - 测试：同一动作同一种类换标签被拒；失败或超时后再调被拒；复制 bindings 或挪动成员文件被拒；并发用不同标签抢槽位，只有一个到达 SSH。
- **R3-nb-1：** 代码清单测试覆盖延迟加载和按路径加载的依赖（含时钟测量辅助模块）。

以下是 v3 的摘要（保留）：
- **R2-1 规格不再含依赖回复时间的字段：**
  - 删去 `valid_until_utc`。规格只写有效期规则：`validity = {"reply_days": 7, "until_utc": <固定绝对截止时间或 null>}`。
  - 实际截止时间在校验时由已钉的窗口和实际批准记录算出：`min(窗口结束, 回复时间 + 7 天, until_utc)`。可以写进审计记录，但规格不改。
  - 测试：窗口长于 7 天、回复推迟时，规格 SHA、复审关联和批准口令都不变，算出的截止时间随回复时间变化。
- **R2-2 每次远程调用前统一做批次授权检查：**
  - 新增已复审的包装器 `batch_call_v1.py`。探针和时钟测量一律经它调用；底层测量代码不改。
  - 包装器先做与执行器相同的成员校验：批次、规格、代码钉、窗口与记录、有效期。还要求剩余有效期能覆盖这次调用的最长耗时。
  - 然后建立一次性调用凭据，SSH 之前再查一次有效期，才调用工具；结束后把工具输出记录的 SHA 写回凭据。
  - 执行器对批次成员要求：所用探针和时钟各有一份匹配的凭据，指向同一成员、同一动作、同一计划，凭据中的 SHA 等于实际记录。
  - runner 在 SSH 前、monitor 在 SSH 前的重新校验保留，monitor 另加"剩余有效期须覆盖一次 SSH 超时"。
  - 时序测试：已过期则零次 SSH；探针与时钟之间过期则不测时钟；准备与 runner 之间过期则不动作；凭据一次性、绑定到对应调用。
- **非阻塞要求：**
  - 代码清单改为精确清单，含传递依赖，测试核对导入集合；
  - 重建计划时，入口、根目录、目标等固定字段由成员的 (run, k) 独立推出，不从提交的计划复制；
  - 正向走查延伸到 gate open 和 runner，SSH 换成注入的 Popen；
  - 合成 PASS 的披露和混合站点核对保留。
- **适用范围：** 批次批准只在 241 站点配置下有效。正式重跑在 241 上进行；原 243 配置拒绝批次成员。

## 1. Amendment v5.2 text (to be entered in `AMENDMENT_REQUEST.md` after review)

**修订 v5.2（2026-11-11）：首次额外尝试改为一次批准**

用户原话（2026-11-11 凌晨，本地）："行，那就同意做这个一次批准覆盖多条重跑，现在开始吧"。

1. **替换** v5 第一节第 3 条为：
   - 原批次 readback 完成后，amended_state 在实时账本上第一次给出 NEXT_ATTEMPT 时，按设计增补 §3.1 的名单规则，组成**批次规格**。规格只含今后按选择规则可能需要的首次额外尝试，按 §3.4 的顺序排列，最多 12 项。第一项等于当时的 NEXT_ATTEMPT。被排除的 run 与原因一并写入规格。
   - 用户对这一份规格批准一次，覆盖规格内每一项的上传（仅首次）、启动和三次 readback，以及这些动作所需的只读探针、时钟测量和监控调用。
   - 每一项只在 amended_state 于当时的实时账本上恰好给出 NEXT_ATTEMPT(该 run, 该 k) 时才启动。§3.4 的顺序、"Q 只在 L 出局后决定"、"用尽即停"、选择表和门槛一律不变；规格里的条件项按规则不该跑的，就不跑。
   - k 是预留号。规格以外的任何动作仍须单独的计划、复审和用户批准，包括：同一 run 的更高预留号（单独批准更高的预留号，并不意味着允许另一次可能已经开始的训练）、批次有效期之外的动作和远程调用、规格或已钉代码的任何改变。
2. **不变：**
   - v5 的认定规则（第二节）、证据范围、16 h 上限；
   - 预注册的重试规则；
   - 每次动作的探针、VPN、时钟、监控、gate 与 readback 要求；
   - 第一节第 4 条；
   - 原始 readback 的混合站点核对，它仍是首次准备之前的必做步骤。
3. **批准时须说明的事项：** 批准请求逐项列出：规格 SHA、各项与条件、被排除的 run 及原因、W、运行授权到期时间、批次有效期规则 [R2-1]（"窗口结束、回复后 7 天、以及固定截止时间（如有）三者中最早者"，固定截止时间写明具体值或"无"）、窗口、已钉代码清单的 SHA、第 1 项计划的 SHA。另外须说明一点：后续各项的计划在批准时还不存在，届时由已钉住的生成代码按规格生成，并由各边界独立重建核对。

## 2. Context (facts)

- The original batch `a4_diagb_task_1109` ends at its window end, 2026-11-11T20:10Z, and is then read back.
- Up to 12 L/Q runs can need a first extra attempt. With one approval per attempt, each attempt waits for a review round and for the user. The user chose one approval for the ordered first extra attempts.
- [R2-scope] The reruns run on 241 (site profile `RERUN_V1_241`). The batch path is defined for that profile only: `check_batch_spec` requires the profile's SSH endpoint to be 10.4.42.241, so the original 243 profile refuses every batch member. The single-approval path stays available in both profiles.

## 3. Design

### 3.1 Roster rule [R1-1]

Unchanged from v2. Input: the first NEXT_ATTEMPT output of amended_state on the live policy. Its `runs` table gives each run's state, and its `candidates` give L and Q, as computed by the reviewed `candidate()`.

The rule, applied mechanically by `batch_roster(output)`:
- `pending_L` = runs of ORDER["L"] with state `pending`, in order; `pending_Q` likewise for Q.
- If `candidates.L == "pending"`:
  - the items are `pending_L`, then `pending_Q` marked `conditional_on: "L out"` (they can be reached only if L becomes out);
  - if `candidates.Q` is `out`, Q items are excluded with reason "Q out".
- If `candidates.L == "out"`: the L runs are excluded with reason "L out", and the items are `pending_Q`.
- Every other case (L pass or stopped; Q pass, out or stopped with L out) yields no NEXT_ATTEMPT, so no spec can be built.
- Each item is `[run, next_k, condition]`. `excluded` lists `{run: reason}` for every L/Q run not in the items: "pass", "definite_fail", "exhausted", "L out", "Q out".
- The first item must equal the output's NEXT_ATTEMPT. Otherwise spec construction refuses, as it would with an unforeseen state.

### 3.2 Batch spec

`RERUN_BATCH_SPEC.json`, with exact keys. The spec is complete and immutable before review: no field depends on the review, the reply or any later event [R2-1].
- `schema`, `contract`;
- `amended_state` (a pin of the first output);
- `items`, `excluded` (§3.1);
- `W_seconds`, `auth_expires_at` (the run authorization written into each item's policy; server clock);
- `limits` [R1-3]: the exact `launch`, `readback` and `upload` limits the generator uses, with launch `action_seconds = RERUN_SECONDS + GUARD_MARGIN + W_seconds`;
- `bundle_files`;
- `with_upload_first`;
- `code` [R1-2, R2-nb-1]: `{project-relative path: SHA-256}` for the exact inventory of §3.8;
- `chain_sha256` (`chain_pins()`);
- `window` and `records` [R1-4]: pins of the window confirmation and of every listed job's decision and reply;
- `validity` [R2-1]: `{"reply_days": 7, "until_utc": T or null}`. `reply_days` must be exactly 7. `until_utc` is an optional fixed absolute deadline (local UTC) stated in the request. Nothing else.

`valid_until_utc` is removed from the spec.

### 3.3 Batch approval record

`RERUN_BATCH_APPROVAL.json`, with exact keys:
- `schema`, `spec`, `first_plan_sha256`;
- `request_verbatim`, `user_reply_verbatim`, `requested_at_utc`, `replied_at_utc`;
- `review_response`, `review_request`, `reviewer`.

The record holds no derived deadline. The body names:
- the spec SHA; every item with its condition; every exclusion with its reason;
- W; the authorization expiry;
- the validity rule, with the fixed deadline or "none" [R2-1];
- the window SHA; the code-inventory SHA (the SHA of the canonical `code` map);
- the first plans; the scopes word for word; the review request and response SHAs.

The token is the body-bound token. The response must name the request record (`REVIEWED_REQUEST_SHA256`) and be a strict PASS. The request record must list the spec SHA and the first plans' SHAs. Request and reply times are checked.

### 3.4 Review contract for items [R1-2]

Unchanged from v2.
- **Review-covered fixed inputs:** the spec (and through it the code inventory, limits, window, records, roster and validity rule) and item 1's plans. The batch review request record lists exactly these.
- **Mechanically derived member artifacts:** for each item, the control files, MANIFEST.json, the amended_state copy, the request documents, the plans and the member record. They are not in the review record. They are admitted only by the checks in §3.5.
- **Executor:** for a member, `check_review` requires the review record to cover the spec pin. `REVIEWED_REQUEST_SHA256` stays required.

### 3.5 The one validator for a member record

`check_rerun_approval` dispatches a member record to `check_batch_member`. That function requires all of the following.

1. **Batch.** The pinned batch approval passes §3.3, the time of the check is within the effective validity (§3.6), and the member's spec pin equals the approval's.
2. **Code pins [R1-2].** Every file of the spec's inventory has, at check time, exactly the pinned SHA (§3.8).
3. **Item.** `[run, k]` is an item. For item 1, the member's plans equal `first_plan_sha256`.
4. **Exact plan [R1-3, R2-nb-2].** The validator rebuilds the expected plan independently. Fixed fields come from the member record, the spec and the pinned originals, never from the submitted plan:
   - entry, task root, readback entries and target entry: from `rerun_identity(member.run_id, member.k, WORK)`. For readback i the expected entry is `readbacks[i-1]`, where i is the member's key for this plan;
   - action, limits (the spec's exact limits), stage, bundle entry/root/files, the original role stores and codec task, `legacy`, `proc_scope`, schema, contract, status and `chain_sha256`: from the spec, the pinned originals and the chain constants.

   Only these dynamic fields are taken from the submitted plan, and each has its own check:
   - the launch's control-file pins (`payload.files`): `task_config`'s exact diff against the original, plus the spec's authorization expiry in the policy file;
   - the launch's manifest pin (`payload.manifest`): `check_manifest`, the member's run/k and manifest SHA, the spec's W, and, at launch, the live-view rule;
   - a readback's target-launch pin (`payload.target_plan`, and `target_plan_sha256`): both must equal the member's launch SHA, and the pinned bytes must load as a plan.

   The validator first runs `validate_plan` on the submitted plan, then compares it with the rebuilt plan as a whole canonical dict. Any other differing field is refused. An upload plan exists only for item 1 and must equal the rebuilt upload plan.
5. **Member.** The member's plan SHAs and manifest equal the plan being checked.

The returned normalized view is the member record plus the batch approval's `request_verbatim`, `user_reply_verbatim`, `requested_at_utc`, `replied_at_utc`, `review_response`, `review_request` and `reviewer`, plus `batch_spec` and the derived `batch_valid_until_utc` (an audit value, computed at this check, never written back into the spec or the approval).

The existing launch rule stays: the manifest's output must equal the live ledger view and must say NEXT_ATTEMPT(run, k).

### 3.6 Window, records and validity [R1-4, R2-1]

There are three times, each in a named clock domain.

- **Batch validity (local UTC), derived at every check.** `valid_until = min(window_end(spec window), replied_at_utc + spec.validity.reply_days, spec.validity.until_utc if set)`. `batch_valid_until(spec, approval)` computes it from the pinned window bytes and the actual approval record each time it is called. Nothing stores it as an input.
- **Action approval expiry.** Unchanged: the executor's per-action `expires_at` must be at most the window end and at most the reply plus 7 days. With a fixed `until_utc`, it must also be at most `until_utc`. So an approved action always ends inside batch validity.
- **Run authorization (`auth_expires_at`, server clock).** Unchanged: the stage guard refuses an admission whose remaining authorization cannot cover the 16 h cap plus the margin.

Every invocation with a member must use exactly the spec's window bytes and job records. The executor and the call wrapper (§3.7) check the item folder's WINDOW_CONFIRMATION.json and coexistence files against the spec pins. The gate checks the approval's `coexistence.window_confirmation` and `coexistence.records` against the spec. Refreshing or extending the window requires a new batch approval: a new spec, review and reply.

### 3.7 Batch authorization before every remote call [R2-2]

Every SSH call made for a member passes one shared check, `c.batch_call_window(view, at, reserve_seconds)`. It refuses unless `at + reserve_seconds <= valid_until`, with `view` the normalized member view of §3.5, freshly computed. `reserve_seconds` is the call's longest duration: the probe's 90 s SSH timeout plus 30 s, the clock's SSH timeout plus 30 s, and the monitor's 90 s plus 30 s. For the runner, the action's own expiry already ends inside validity (§3.6). The SSH calls and their checks:

| Call | Made by | Check before SSH |
|---|---|---|
| read-only probe | `batch_call_v1.py probe` | wrapper: full member check, window/records, `batch_call_window`, single-use claim, then `batch_call_window` again immediately before the tool runs |
| clock measurement | `batch_call_v1.py clock` | the same |
| upload / launch / readback | runner, via executor and gate | executor preparation (member check), gate init and open (`validate_approval`), runner `validate_approval` immediately before `transport_once` (unchanged) |
| monitor | `monitor_rerun_v1.main` | `authorize` (member check), plus `batch_call_window(view, at, 120)` [new] |

The VPN check is local (`rasdial`) and is not a remote call.

**The wrapper** `batch_call_v1.py <probe|clock> <bindings> <action key> <label>` (reviewed new code; the underlying `readonly_server_probe_v2.py` and `clock241_v1.py` are unchanged):
1. Loads `<bindings>/RERUN_APPROVAL.json`, requires a member record, and loads the plan of `<action key>` from the bindings by its fixed file name. Runs `check_rerun_approval(member, plan, plan_sha, at=now)` (§3.5, validity included).
2. Loads the bindings' window and job records with the executor's own `coexistence_records` and requires `check_batch_window`.
3. Requires `batch_call_window(view, now, reserve[kind])`.
4. Claims the call's fixed slot [R3-1]. The slot is `(action entry, attempt number 1, kind)`, in the fixed production ledger `BATCH_CALLS/` of this profile:
   - The folder is `BATCH_CALLS/<plan entry>/a1_<kind>/`, created with exclusive creation.
   - The plan entry is the one §3.5 rebuilt from the member's (run, k): the launch entry, the readback entry `<task>_r<i>`, or the bundle entry for item 1's upload. So the label, the bindings folder and the member file's path cannot change the slot.
   - Each action invocation has attempt number 1 (the approval schema fixes `attempt_number == 1`). Distinct actions keep their own slots.
   - `CALL.json` holds: schema, slot, kind, label, action key, entry; member pin, plan pin, batch approval pin; `authorized_at_utc` and the derived validity (audit).
   - An existing slot folder refuses, whatever its state. Concurrent claims race on the exclusive creation, and exactly one wins.
   - The production entry point always uses the fixed ledger. Only a test entry point takes another ledger, and it refuses the real tools (they must be injected), as with the monitor's `test_main`.
5. Immediately before invoking the tool, reads the clock again and requires `batch_call_window`. If this fails, it writes `RESULT.json` with `called: false`, and the tool is never invoked. The slot stays used.
6. Invokes the tool's `main(label)` in-process (tests inject the SSH runner). It then writes `RESULT.json` with `called: true`, the tool's exit code (or the error), and the SHA of the record the tool wrote (`PROBE.json` or `CLOCK_RECORD.json`).

**Failed or uncertain calls [R3-1].** A slot is never released or replaced:
- a failed, timed-out or uncertain call keeps its slot (with `RESULT.json` missing if the wrapper itself was interrupted);
- the wrapper never retries.

A second probe or clock measurement for the same action needs an explicitly authorized replacement procedure. This design provides none: that action of that item does not run under the batch, and the next step is reported to the user.

**Executor binding.** For a member, the executor reads the two slots of its own plan entry, `a1_probe` and `a1_clock`, and requires for each, with `batch_call_v1.check_evidence(...)`:
- the slot exists and its `CALL.json` names the same kind, entry and action key as this plan;
- the label equals the label the executor was given;
- the member pin equals the executor's bindings `RERUN_APPROVAL.json` (path and SHA), and the plan pin equals the executor's plan pin;
- `RESULT.json` says `called: true` and exit 0;
- the recorded SHA equals the record the executor reads.

The existing `USED_BY.json` single use of probe and clock stays. Probes or clocks made outside the wrapper have no slot and are refused for members. In live mode the executor accepts only the fixed ledger.

**Sequence tests** (injected SSH runners counting calls; a controllable clock):
- an already expired batch: wrapper probe and clock, monitor and executor all refuse, with zero SSH calls;
- validity expiring between the probe call and the clock call: the clock wrapper refuses, and there is no clock SSH;
- validity expiring inside the wrapper between claim and call (step 5): `called: false`, no SSH, and the slot stays used;
- validity expiring between executor preparation and the runner: the runner's `validate_approval` refuses, and there is no action SSH;
- [R3-1] slot refusals. In each, the SSH counter shows only the permitted first call:
  - the same action and kind with a different label;
  - a repeat after a failed call (nonzero exit), and after a timed-out call;
  - a copied bindings folder; a relocated member record;
  - two concurrent claims (threads) with different labels — exactly one reaches SSH;
- [R3-1] own slots: item 1's launch, readback1 and upload, and item 2's launch, each get their own first call;
- the executor refuses a slot of another action key, another member or another plan, and a probe made outside the wrapper.

### 3.8 Exact code inventory [R2-nb-1]

`code_closure()` returns `{project-relative path: SHA}` for a fixed, listed inventory:
- this profile's chain modules;
- the wrapper;
- the probe and clock tools with their shim;
- the wire and transport;
- every project file these import directly, transitively, or by path. For example, `tools/server_clock_measure_v2.py`, the shared v6/v7 modules, and `a4_detached_process_v3.py`.

A test imports every chain module and the wrapper in a fresh interpreter. [R3-nb-1] It then also exercises the lazy and path-loaded dependencies:
- the clock tool's `load` of `server_clock_measure_v2.py`;
- the runner's transport load;
- the gate's policy-writer load;
- the shared commons' coexistence-evidence load;
- the in-function imports of `prepare_rerun_v1`.

It lists every loaded module file under the project root, and every file named in a `load_exact(...)` or `spec_from_file_location(...)` call of the inventory's sources. It requires that set to equal the inventory's Python files. The non-Python entries (the shim, the VPN method file) are listed explicitly and are also pinned by constants inside the code.

### 3.9 What stays per attempt

The probe and its recorded inspection, the VPN check, the clock measurement, monitor calls and their cadence, gate init/open/close, readbacks r1–r3, classification, amended_state, and every refusal path. REPORT_USER, STOP_3_4_3, STOPPED_EXHAUSTED, SELECT_L or SELECT_Q ends the batch.

## 4. Tests

- **Roster (§3.1)**, with real amended_state outputs on synthetic policy copies: L out with Q pending; L pending with Q out; both pending; and the first-item refusal.
- **Batch validator.** Each refusal is built so that only its target rule fails; the body and token are rebuilt when the target is not the body. Cases:
  - the reply is not the token; the spec changed after approval; an item is missing from the body;
  - the review names another request; the review does not cover the spec;
  - the spec items are not the roster; another chain; another code inventory; a missing exclusion reason;
  - [R2-1] another `reply_days`; an extra spec field (`valid_until_utc`); the body lacking the validity rule.
- **[R2-1] Delayed reply.** The window is longer than 7 days. The same spec, review request, review response and request body are approved at two reply times one day apart. Results:
  - the spec SHA, the review association and the token are identical;
  - the derived validity is reply + 7 days in each case, one day apart;
  - with `until_utc` set earlier, it is `until_utc`;
  - a check after the derived validity refuses.
- **Member.**
  - Refused cases:
    - (run, k) outside the spec; item 1 with other plans;
    - another W; another authorization expiry;
    - a readback with 3600 s; another return cap; any other changed plan field;
    - [R2-nb-2] a plan whose entry, task root or target entry differs while every pin is self-consistent;
    - another spec; a plan differing from the member; an upload outside item 1;
    - a changed byte in a pinned code file (the generator, then the controller, then the wrapper);
    - the 243 profile.
  - Accepted: item 2 under the unchanged review, through the real executor, gate open and runner, with an injected SSH Popen (§4 progression 2).
- **Window and validity:** a substituted window or record; the sequence tests of §3.7.
- **Progression**, with the real amended_state and real prepare, checking the member and, in the walk, running the executor:
  1. *Negative (walk on 241):* item 1 stopped by the guard ends in class (三), and amended_state gives STOPPED_EXHAUSTED. No item-2 member is prepared or launched.
  2. *Positive (separately identified synthetic fixture) [R2-nb-3]:*
     - Item 1's terminal readback, labelled TEST_PASS_FIXTURE, is classified PASS as a declared test input.
     - amended_state's decision is not mocked: it yields NEXT_ATTEMPT(item 2).
     - With no new reply, item 2's member passes the wrapper's probe and clock calls and the executor. It then goes through gate init and open, and through the runner up to an injected SSH Popen, which records the argv and payload and returns a fixed refusal. The test checks that the runner reached SSH with item 2's plan.
  3. *L definite failure:* the next output is NEXT_ATTEMPT of the first Q item. It passes as a conditional item under the same approval.

## 5. Disclosures

- For items 2 to n, the user approves the spec, the pinned generator and controller, and the rebuild-and-compare checks, not plan bytes that already exist.
- The positive progression uses a synthetic passing terminal classification as a declared test input. A real completed 16 h rerun cannot be produced inside the walk.
- The real mixed-site verification of the original readback stays a prerequisite before the first preparation.
- If this work does not pass review before the first NEXT_ATTEMPT, the reviewed single-approval path is used.
