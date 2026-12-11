# One approval for the ordered first extra attempts (amendment v5.2 and rerun chain design addendum v1)

Author: Claude Opus 5.5, 2026-11-11. Status: draft for cross-family review. Nothing here authorizes a server action. The chain this extends passed code review in round 5 (`CODEX_REVIEW_RERUN_CODE_ATTEMPT5`, PASS). Its design is `RERUN_CHAIN_DESIGN_V10_1.md`.

中文摘要：
- 用户决定把"每次额外尝试单独批准"（修订 v5 第一节第 3 条）改为"一次批准覆盖按顺序排列的各条首次额外尝试"。用户原话："行，那就同意做这个一次批准覆盖多条重跑，现在开始吧"。
- 改的只是批准的粒度。哪一条、何时、以什么顺序跑，仍然完全由已审的 amended_state 在实时账本上决定。每一次动作照常做探针、VPN 检查、时钟测量、监控、gate 校验和 readback。
- 用户批准的是一份固定的"批次规格"：允许的 (run, k) 清单和顺序、W、授权到期时间、链条与 bundle 的 SHA、窗口。每一步的计划由已审的 prepare 按这份规格生成。gate 在每次动作前核对：计划落在规格之内，并且实时账本正好指向它。
- 第二次及以后的尝试（k 大于该 run 在规格里登记的 k）、规格以外的任何动作，仍然逐次单独批准。

## 1. Amendment v5.2 text (to be entered in `AMENDMENT_REQUEST.md` after review)

**修订 v5.2（2026-11-11）：首次额外尝试改为一次批准**

用户原话（2026-11-11 凌晨，本地）："行，那就同意做这个一次批准覆盖多条重跑，现在开始吧"。此前的问答见第 2 节。

1. **替换** v5 第一节第 3 条为：
   - 原批次 readback 完成后，amended_state 在实时账本上第一次给出 NEXT_ATTEMPT 时，按 §3.4 的顺序列出所有处于 pending 状态的 run 及其下一次预留号 k，组成**批次规格**（最多 12 项）。
   - 用户对这一份规格批准一次。这一次批准覆盖规格内每一项的上传（仅首次）、启动和三次 readback。
   - 每一项只在 amended_state 于当时的实时账本上恰好给出 NEXT_ATTEMPT(该 run, 该 k) 时才启动。§3.4 的顺序、"Q 只在 L 出局后决定"、"用尽即停"、选择表和门槛一律不变；规格里排在后面、但按规则不该跑的项，就不跑。
   - 规格以外的任何动作仍须单独的计划、复审和用户批准，包括同一 run 的更高预留号、窗口或授权到期之后的动作、规格参数的任何改变。
2. **不变：**
   - v5 的认定规则（第二节）、证据范围、16 h 上限；
   - 预注册的重试规则；
   - 每次动作的探针、VPN、时钟、监控、gate 与 readback 要求；
   - 第一节第 4 条（现有委托不覆盖重试）。
3. **批准时须说明的事项：** 批准请求逐项列出规格内容：(run, k) 顺序、W、授权到期时间、窗口时长、链条与 bundle 的 SHA，以及首份计划的 SHA。另外须说明一点：后续各项的计划在批准时还不存在，届时由已审的 prepare 按规格生成，并由 gate 逐项核对。

## 2. Context (facts)

- The original batch `a4_diagb_task_1109` ends at its window end, 2026-11-11T20:10Z. Its delegated readback follows.
- Up to 12 L/Q runs can need a first extra attempt. With one approval per attempt, every attempt waits for a review round and for the user, about 1 h or more each and longer at night. The user asked how to shorten this and chose one approval for the ordered first extra attempts.

## 3. Design

### 3.1 Batch spec (written once, at the first NEXT_ATTEMPT)

`RERUN_BATCH_SPEC.json`, pinned by SHA, contains:
- `schema`, `contract`;
- `amended_state`: a pin of the first amended_state output (NEXT_ATTEMPT on the live policy);
- `items`: the ordered list `[(run_id, k)]`. It holds every run with `state == "pending"` in that output, in §3.4 order (L, then Q), each with its `next_k`. The first item must equal the output's NEXT_ATTEMPT;
- `W_seconds`, `auth_expires_at`;
- `chain_sha256`: common v24 `chain_pins()`;
- `bundle_files`: the expected bundle (`prepare_rerun_v1.bundle_files()`);
- `with_upload_first`: the upload belongs to the first item only;
- `window`: a pin of the window confirmation, whose user reply gives the duration.

Every field is computed by reviewed code from the live state and the pinned chain, with no free choice except W and `auth_expires_at`. The approval request states both.

### 3.2 Batch approval record

`RERUN_BATCH_APPROVAL.json` has the same structure as the single approval, with exact keys:

`schema` (`skillformer_rerun_batch_approval_v1`), `spec_sha256`, `first_plan_sha256` (launch, readback1-3 and upload of item 1), `request_verbatim`, `user_reply_verbatim`, `requested_at_utc`, `replied_at_utc`, `review_response`, `review_request`, `reviewer`.

Its rules (G6, G11) are the single approval's rules:
- the body names the spec SHA, every item, W, the authorization expiry, the window, the scopes word for word, the first plans' SHAs, and the review request and response SHAs;
- the token is `approval_token(body)`;
- the review response names the request record (`REVIEWED_REQUEST_SHA256`) and is a strict PASS;
- request and reply times are checked.

### 3.3 Per-item bindings

For item j, `prepare_rerun_v1.py --batch <spec> <amended_state.json>` runs only when the given output is NEXT_ATTEMPT(run_j, k_j) with (run_j, k_j) in the spec. W and the authorization expiry come from the spec. It writes the usual bindings. In place of a per-run approval it writes `RERUN_APPROVAL.json` as a **member record**: `schema` `skillformer_rerun_batch_member_v1`, `run_id`, `k`, `manifest_sha256`, `plan_sha256` (this item's plans), `batch_approval` (a pin), `spec` (a pin). The user never signs a member record.

### 3.4 The one validator (`check_rerun_approval`, used by the executor, gate, runner and monitor)

It dispatches on the schema. For a member record, all of the following must hold:
1. **Batch approval.** The pinned batch approval passes the batch validator (§3.2). Its `spec_sha256` equals the member's spec pin.
2. **Item.** (run, k) is an item of the spec. For item 1, the plan SHAs equal `first_plan_sha256`.
3. **Plan within spec.** For the launch plan:
   - `action_seconds == RERUN_SECONDS + GUARD_MARGIN + W_seconds(spec)`;
   - the run authorization in the task files has `expires_at == spec.auth_expires_at`;
   - the bundle files equal `spec.bundle_files`;
   - the plan's `chain_sha256` equals `spec.chain_sha256`;
   - the manifest's run and k equal the item.

   Readback plans target exactly this launch plan. The upload exists only for item 1. Everything else in the plan is already validated by `task_config` and `validate_plan`, as for any rerun plan.
4. **Member.** The member's plan SHAs and manifest equal the plan being checked. The rule is the same as in the single approval.
5. **Not reused.** No earlier task reservation of this run with this k exists in the policy beyond this item's own entry. The gate's existing reservation and attempt rules apply unchanged.

The existing launch checks stay. The manifest's amended_state output must equal the live ledger view (`view_sha256 == ledger_view_sha(policy)`) and must say NEXT_ATTEMPT(run, k). So a member plan can be launched only when the live state names exactly that item, and the §3.4 order and stop rules remain in the reviewed amended_state.

### 3.5 Window and expiry

- The approval's expiry (`expires_at`, at most the window end, as now) bounds every item. An item whose launch would end after the authorization expiry is refused by the stage guard, as now.
- The window question is asked once for the batch duration, for example "96小时".
- The monitor's 7-day bound applies to the batch approval's reply time.

### 3.6 What stays per attempt

The probe and its recorded inspection, the VPN check, the clock measurement, monitor calls and their cadence, gate init/open/close, readbacks r1-r3, classification, amended_state, and every refusal path. When any check fails, that action stops and the user is told, exactly as now. A REPORT_USER, STOP_3_4_3, STOPPED_EXHAUSTED, SELECT_L or SELECT_Q ends the batch.

## 4. Tests (planned)

- **Batch validator:** the 18 single-approval refusals carried over to the batch body. Plus: a spec changed after approval; an item missing from the body; a review naming another request.
- **Member refusals:** (run, k) outside the spec; a launch with another W or authorization expiry; another bundle; another chain pin; item 1 with plans other than `first_plan_sha256`; a member naming another batch approval or spec; a member whose plans differ from the checked plan; an upload outside item 1.
- **Order:** with a live ledger where amended_state names item 2, item 3's plan is refused at launch. With SELECT_L or STOPPED_EXHAUSTED, no item launches.
- **Walk on 241:** a batch spec of two items through the real chain. Item 1 is launched (the guard stops before admission), read back to terminal, and amended_state names item 2. Item 2's plan is generated and passes under the same approval with no new user reply. A third, out-of-spec plan is refused.

## 5. Disclosures

- This changes how the user's consent is bound. For items 2 to n, the user approves the spec and the reviewed generator, not plan bytes that already exist. The gate's checks above are what make that consent specific.
- The time until the batch window ends (about 27 h at writing) is the budget for this work. If the review is not PASS before the first NEXT_ATTEMPT, the single-approval path (reviewed, PASS) is used instead.
