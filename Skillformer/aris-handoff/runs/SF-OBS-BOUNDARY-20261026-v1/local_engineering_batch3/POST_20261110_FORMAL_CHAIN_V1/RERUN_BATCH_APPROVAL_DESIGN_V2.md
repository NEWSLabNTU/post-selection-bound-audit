# One approval for the ordered first extra attempts: amendment v5.2 and rerun chain design addendum v2

Author: Claude Opus 5.5, 2026-11-11. Status: draft for cross-family design review, round 2. Nothing here authorizes a server action.

Changes from v1 follow the round-1 review (`CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT1/RESPONSE_TEXT.md`, BLOCK, 5 items). Each change is marked [R1-n]. The amendment text in §1 is unchanged except item 1, which now refers to §3.1's roster rule.

中文摘要：
- **R1-1 名单规则：** 规格里只放"按选择规则今后可能需要跑"的项。
  - L 已出局或已停止时，不放 L；Q 已出局时，不放 Q。L 仍待定时，Q 的项作为条件项列入。
  - 规格的第一项必然等于当时的 NEXT_ATTEMPT。
  - 被排除的 run 连同原因一并记录。
- **R1-2 代码钉住：** 规格钉住全部生成、决策和校验代码（含站点配置）的 SHA。准备和执行时逐一核对。复审请求覆盖的是规格和第 1 项的计划，后续项的产物是机械派生的，不要求出现在复审记录里。
- **R1-3 计划无自由度：** 校验器用同一个已钉住的生成函数，按规格重建期望计划，再与实际计划逐字段比较。只有列明的动态字段（控制文件钉、manifest 钉、目标 launch 钉）允许不同，而且这些字段各自另有校验。
- **R1-4 窗口与到期：** 每次调用的窗口确认和共存记录必须与规格钉住的字节一致。批次有效期为窗口结束和"批准后 7 天"两者中较早的一个，上传、启动、readback、监控在有效期之外一律拒绝。另外分清三种时间：批次有效期、单次动作到期、运行授权到期。
- **R1-5 走查：** 守卫停止的那一项作为反例，证明不会推进到下一项。正向的两项推进，用一个单独标明的合成 PASS 终态来测；amended_state 的决策和链条都是真的，只有该终态的分类作为测试输入。另外补测"L 确定失败后转 Q"。

## 1. Amendment v5.2 text (to be entered in `AMENDMENT_REQUEST.md` after review)

**修订 v5.2（2026-11-11）：首次额外尝试改为一次批准**

用户原话（2026-11-11 凌晨，本地）："行，那就同意做这个一次批准覆盖多条重跑，现在开始吧"。

1. **替换** v5 第一节第 3 条为：
   - 原批次 readback 完成后，amended_state 在实时账本上第一次给出 NEXT_ATTEMPT 时，按设计增补 §3.1 的名单规则，组成**批次规格**。规格只含今后按选择规则可能需要的首次额外尝试，按 §3.4 的顺序排列，最多 12 项。第一项等于当时的 NEXT_ATTEMPT。被排除的 run 与原因一并写入规格。
   - 用户对这一份规格批准一次，覆盖规格内每一项的上传（仅首次）、启动和三次 readback。
   - 每一项只在 amended_state 于当时的实时账本上恰好给出 NEXT_ATTEMPT(该 run, 该 k) 时才启动。§3.4 的顺序、"Q 只在 L 出局后决定"、"用尽即停"、选择表和门槛一律不变；规格里的条件项按规则不该跑的，就不跑。
   - k 是预留号。规格以外的任何动作仍须单独的计划、复审和用户批准，包括：同一 run 的更高预留号（单独批准更高的预留号，并不意味着允许另一次可能已经开始的训练）、批次有效期之外的动作、规格或已钉代码的任何改变。
2. **不变：**
   - v5 的认定规则（第二节）、证据范围、16 h 上限；
   - 预注册的重试规则；
   - 每次动作的探针、VPN、时钟、监控、gate 与 readback 要求；
   - 第一节第 4 条；
   - 原始 readback 的混合站点核对，它仍是首次准备之前的必做步骤。
3. **批准时须说明的事项：** 批准请求逐项列出：规格 SHA、各项与条件、被排除的 run 及原因、W、运行授权到期时间、批次有效期、窗口、已钉代码清单的 SHA、第 1 项计划的 SHA。另外须说明一点：后续各项的计划在批准时还不存在，届时由已钉住的生成代码按规格生成，并由各边界独立重建核对。

## 2. Context (facts)

- The original batch `a4_diagb_task_1109` ends at its window end, 2026-11-11T20:10Z, and is then read back.
- Up to 12 L/Q runs can need a first extra attempt. With one approval per attempt, each attempt waits for a review round and for the user. The user chose one approval for the ordered first extra attempts.

## 3. Design

### 3.1 Roster rule [R1-1]

Input: the first NEXT_ATTEMPT output of amended_state on the live policy. Its `runs` table gives each run's state, and its `candidates` give L and Q, as computed by the reviewed `candidate()`.

The rule, applied mechanically by `batch_roster(output)`:
- `pending_L` = runs of ORDER["L"] with state `pending`, in order; `pending_Q` likewise for Q.
- If `candidates.L == "pending"`:
  - the items are `pending_L`, then `pending_Q` marked `conditional_on: "L out"` (they can be reached only if L becomes out);
  - if `candidates.Q` is `out`, Q items are excluded with reason "Q out".
- If `candidates.L == "out"`: the L runs are excluded with reason "L out", and the items are `pending_Q`.
- Every other case (L pass or stopped; Q pass, out or stopped with L out) yields no NEXT_ATTEMPT, so no spec can be built.
- Each item is `[run, next_k, condition]`. `excluded` lists `{run: reason}` for every L/Q run not in the items: "pass", "definite_fail", "exhausted", "L out", "Q out".
- The first item must equal the output's NEXT_ATTEMPT. Otherwise spec construction refuses, as it would with an unforeseen state.

Tests: L out with Q pending; L pending with Q out; both pending; and the refusal when the first item would differ.

### 3.2 Batch spec

`RERUN_BATCH_SPEC.json`, with exact keys:
- `schema`, `contract`;
- `amended_state` (a pin of the first output);
- `items`, `excluded` (§3.1);
- `W_seconds`, `auth_expires_at` (the run authorization written into each item's policy; server clock);
- `limits` [R1-3]: the exact `launch`, `readback` and `upload` limits the generator uses, with launch `action_seconds = RERUN_SECONDS + GUARD_MARGIN + W_seconds`;
- `bundle_files`;
- `with_upload_first`;
- `code` [R1-2]: `{file name: SHA-256}` for the complete closure of this profile's chain code. That is: common v24, the gate, the runner, the executor, `prepare_rerun_v1`, `amended_state_v1`, `classify_attempt_v1`, `coexistence_evidence_v2`, `monitor_rerun_v1`, the remote, supervisor, stage and accept modules, and, for a site profile, its site modules (wire, transport, probe, clock and the shim).
- `chain_sha256` (`chain_pins()`);
- `window` and `records` [R1-4]: pins of the window confirmation and of every listed job's decision and reply;
- `valid_until_utc` [R1-4]: `min(window_end(window), replied time + 7 days)`, filled in when the approval record is made. See §3.6.

### 3.3 Batch approval record

`RERUN_BATCH_APPROVAL.json`, with exact keys:
- `schema`, `spec`, `first_plan_sha256`;
- `request_verbatim`, `user_reply_verbatim`, `requested_at_utc`, `replied_at_utc`;
- `review_response`, `review_request`, `reviewer`.

The body names the spec SHA; every item with its condition; every exclusion with its reason; W; the authorization expiry; the batch validity rule; the window SHA; the code-closure SHA (the SHA of the canonical `code` map); the first plans; the scopes word for word; and the review request and response SHAs.

The token is the body-bound token. The response must name the request record (`REVIEWED_REQUEST_SHA256`) and be a strict PASS. The request record must list the spec SHA and the first plans' SHAs. Request and reply times are checked.

### 3.4 Review contract for items [R1-2]

- **Review-covered fixed inputs:** the spec (and through it the code closure, limits, window, records and roster) and item 1's plans. The batch review request record lists exactly these.
- **Mechanically derived member artifacts:** for each item, the control files, MANIFEST.json, the amended_state copy, the request documents, the plans and the member record. They are not in the review record. They are admitted only by the checks in §3.5.
- **Executor:** for a member, `check_review` requires the review record to cover the spec pin and, for item 1, its plans; for later items, the spec pin alone. It no longer requires this item's own plan, request and manifest. `REVIEWED_REQUEST_SHA256` stays required.

### 3.5 The one validator for a member record

`check_rerun_approval` dispatches a member record to `check_batch_member`. That function requires all of the following.

1. **Batch.** The pinned batch approval passes §3.3, and the member's spec pin equals the approval's.
2. **Code pins [R1-2].** Every file in `spec.code` has, at check time, exactly the pinned SHA, read from this profile's folder. This check runs in `batch-item` and `member` at preparation, and in the executor, gate, runner and monitor at execution.
3. **Item.** `[run, k]` is an item. For item 1, the member's plans equal `first_plan_sha256`.
4. **Exact plan [R1-3].** The validator rebuilds the expected plan with the pinned generator's own builder (`prepare_rerun_v1.plan`) from:
   - the spec: entry, action, root, the spec's exact limits, stage, bundle entry/root/files, the original role stores and codec task;
   - the enumerated dynamic fields, which are taken from the plan and checked separately:
     - the launch's control-file pins (`task_config`'s exact diff, plus the spec's authorization expiry);
     - the manifest pin (`check_manifest`, the spec's W, and the live-view rule at launch);
     - a readback's target-launch pin, which must equal the member's launch SHA.

   The plan must equal the rebuilt plan as a whole dict. Any other field that differs is refused. An upload plan exists only for item 1 and must equal the rebuilt upload plan.
5. **Member.** The member's plan SHAs and manifest equal the plan being checked.

The returned normalized view (the non-blocking note) is the member record plus the batch approval's `request_verbatim`, `user_reply_verbatim`, `requested_at_utc`, `replied_at_utc`, `review_response`, `review_request` and `reviewer`, plus `batch_spec`. Every caller reads it as it reads a single approval.

The existing launch rule stays: the manifest's output must equal the live ledger view and must say NEXT_ATTEMPT(run, k).

### 3.6 Window, records and expiry [R1-4]

There are three times, each in a named clock domain:
- **Batch validity (`valid_until_utc`, local UTC).** It is `min(window_end(spec window), replied_at + 7 days)`. No upload, launch, readback or monitor call of a member starts after it: the executor checks at preparation and before gate init, the gate at init and open, the monitor in `authorize`.
- **Action approval expiry.** Unchanged: the executor's per-action `expires_at` must be at most the window end. With a member it must also be at most `valid_until_utc`.
- **Run authorization (`auth_expires_at`, server clock).** Unchanged: the stage guard refuses an admission whose remaining authorization cannot cover the 16 h cap plus the margin.

Every invocation with a member must use exactly the spec's window bytes and the spec's job records. The executor checks the item folder's WINDOW_CONFIRMATION.json and coexistence files against the spec pins. The gate checks the approval's `coexistence.window_confirmation` and `coexistence.records` against the spec. Refreshing or extending the window requires a new batch approval: a new spec, review and reply.

Tests: a substituted window; substituted job records; and a launch, readback and monitor call after `valid_until_utc`, all refused before any SSH.

### 3.7 What stays per attempt

The probe and its recorded inspection, the VPN check, the clock measurement, monitor calls and their cadence, gate init/open/close, readbacks r1-r3, classification, amended_state, and every refusal path. REPORT_USER, STOP_3_4_3, STOPPED_EXHAUSTED, SELECT_L or SELECT_Q ends the batch.

## 4. Tests [R1-5]

- **Roster (§3.1)**, with real amended_state outputs on synthetic policy copies: L out with Q pending; L pending with Q out; both pending; and the first-item refusal.
- **Batch validator.** Each refusal is built so that only its target rule fails; the body and token are rebuilt when the target is not the body. The cases: reply not the token; spec changed after approval; an item missing from the body; the review naming another request; the review not covering the spec; spec items not the roster; another chain; another code closure; a missing exclusion reason.
- **Member.**
  - Refused: (run, k) outside the spec; item 1 with other plans; another W; another authorization expiry; a readback with 3600 s, which is in the validator's range but not the spec's; another return cap; any other changed plan field; another spec; a plan differing from the member; an upload outside item 1; a changed byte in a pinned code file (the generator, then the controller).
  - Accepted: item 2 under the unchanged review, through the real executor (walk).
- **Window and expiry:** a substituted window or record; actions and monitoring after `valid_until_utc`.
- **Progression**, with the real amended_state and real prepare, checking the member and, in the walk, running the executor.
  1. *Negative (walk on 241):* item 1 stopped by the guard ends in class (三), and amended_state gives STOPPED_EXHAUSTED. No item-2 member is prepared or launched.
  2. *Positive (separately identified synthetic fixture):* item 1's terminal readback, labelled TEST_PASS_FIXTURE, is classified PASS as a declared test input. amended_state's decision is not mocked: it yields NEXT_ATTEMPT(item 2), and item 2's member passes the executor's preparation checks up to gate init with no new reply.
  3. *L definite failure:* the next output is NEXT_ATTEMPT of the first Q item. It passes as a conditional item under the same approval.

## 5. Disclosures

- For items 2 to n, the user approves the spec, the pinned generator and controller, and the rebuild-and-compare checks, not plan bytes that already exist.
- The positive progression uses a synthetic passing terminal classification as a declared test input. A real completed 16 h rerun cannot be produced inside the walk.
- If this work does not pass review before the first NEXT_ATTEMPT, the reviewed single-approval path is used.
