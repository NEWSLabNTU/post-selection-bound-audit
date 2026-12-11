# Runbook: from the 243 batch end to the first 241 rerun under one batch approval (amendment v5.2)

Author: Claude Opus 5.5, 2026-11-11 (written about 04:30Z, before the window end 20:10Z). Operational checklist; it authorizes nothing by itself. All commands run from `F/RERUN_V1_241/` unless stated. `F/` = `…/POST_20261110_FORMAL_CHAIN_V1/`; `S/` = `…/POST_20261110_SITE241_V1/`; `D/` = `…/POST_20261108_STABILIZED_DEPLOY_V1/`.

中文摘要：
- **第 0 步**：由每小时检查的 cron 执行委托的原批次 readback（USER_DELEGATION_READBACK_V1 / READBACK_CHECKLIST_V7），本手册不重复。遇到第一处意外即停，并通知用户。
- **第 1 步**：真实的混合站点核对。在实时策略上运行 amended_state；原批次分类经原站点进程得出，不做任何 mock。只有结果是 NEXT_ATTEMPT 才继续，其他结果一律报告用户。
- **第 2 步**：问用户窗口问题（固定格式，列出 CL125、CL129）。按回复写窗口确认和两份作业答复记录。
- **第 3 步**：生成批次规格（W = 4 h；运行授权到期 = 窗口结束前 30 min，服务器时钟），生成第 1 项、批准请求草稿和复审请求。派发交给用户转发给 Codex。
- **第 4 步**：复审 PASS 后定稿批准请求，用户只回复口令。写批准记录和第 1 项成员记录。
- **第 5 步**：按项执行。每个动作之前：VPN 检查、包装器探针和检查、包装器时钟，再运行执行器。启动后每 30 min 监控一次；readback 按 amended_state 给出的顺序做；每项结束后由 amended_state 决定下一项。
- **停下来找用户的情况**：任何 REPORT_USER；槽位失败；窗口或有效期不够下一次启动；出现未列出的 GPU 作业；任何意外。

## Step 1 — mixed-site check (after the delegated readback has registered the original readback)

```
python -I -B amended_state_v1.py <live policy> F/RERUN_V1_241/BATCH_LIVE/STATE1.json
```
- The live policy is `aris-handoff/config/execution_policy.json`. Its record root is the profile's `A4_ACTIONS`. The original readback is classified by `classify_attempt_v1 --original-process` in `F/RERUN_V1/`.
- Dry run at 04:2xZ: `REPORT_USER: the original readback has not completed with COMPLETE`. Expected before the readback.
- **Continue only on `NEXT_ATTEMPT`.** On SELECT_L, SELECT_Q, STOP_3_4_3, STOPPED_EXHAUSTED or REPORT_USER: report to the user, verbatim, with the per-run table.
- If the output's `original_classification` carries report_user flags, the decision already stops at REPORT_USER.

## Step 2 — window confirmation (user)

- Ask exactly `coexist.window_question(["task_CL125_formal_s20261007", "task_CL129_formal_s20261008"])`, the text in the session of 04:2xZ. The reply must be a duration only.
- **Inform the user before asking** (from their 2026-11-11 message: no new other-mainline action on 241 for about 48 h; all three seeds already running):
  - every launch needs about 20.3 h of action window inside the window (16 h cap + guard + W 4 h);
  - with a 48 h window, items can be launched only in its first ~27 h; at about 3–4 h per item, that is roughly 7–9 items;
  - a longer window, if the other mainline allows it, covers more items.
- Write into `BATCH_LIVE/batch/`:
  - `WINDOW_CONFIRMATION.json` (schema `coexist.WINDOW_SCHEMA`; question verbatim; answer verbatim; minutes; `window_start_utc` = reply time; listed jobs CL125, CL129);
  - for CL125 and CL129: `COEXISTENCE_<job>_REPLY.md` (bytes of `S/CL125_COEXISTENCE_USER_REPLY_V1.md` and `S/CL129_COEXISTENCE_USER_REPLY_V1.md`) and `COEXISTENCE_<job>_DECISION.json` (schema `coexist.RECORD_SCHEMA`, `job_key`, the reply SHA, decided_by, authorizes), as in `walk_batch241_v1.prepare`.

## Step 3 — spec, item 1, request, review

- **Run authorization.** `auth = window_end − 30 min`, converted to server time with a fresh clock offset (`clock241_v1`, through the wrapper only once a member exists; before that, use the offset of the latest 241 clock record and keep 30 min of slack). A launch's local expiry is `auth + margin − offset` and must fall at or before the batch validity.
- Commands:
  ```
  python -I -B prepare_rerun_v1.py batch-spec BATCH_LIVE/STATE1.json 4 <auth> BATCH_LIVE/batch --with-upload
  python -I -B prepare_rerun_v1.py batch-item BATCH_LIVE/batch/RERUN_BATCH_SPEC.json BATCH_LIVE/STATE1.json
  python -I -B prepare_rerun_v1.py batch-draft BATCH_LIVE/batch/RERUN_BATCH_SPEC.json BINDINGS_<entry1>
  ```
  `--with-upload` is needed because 241 has no `a4_dr_bundle` (the walk roots were cleaned).
- **Review request record** `{"files": {spec path: spec sha, "first_<key>": plan sha …}}`.
- **Dispatch** (English, Chinese summary). It covers: the spec, item 1's plans, the request draft, the window and the two job records, and the item list with exclusions. The reviewer response must carry `REVIEWED_REQUEST_SHA256`. The user relays it.

## Step 4 — approval

- On PASS:
  - archive the response verbatim;
  - run `prepare_rerun_v1.py batch-finalize BATCH_LIVE/batch <review dir>`;
  - send the user the finalized request text (`prep.BATCH_TEXT`).
- **The user replies with the token only.** Write `RERUN_BATCH_APPROVAL.json` with:
  - the schema, spec pin and first plans;
  - the request text and the reply, verbatim;
  - the request and reply times (UTC);
  - the review response and request pins;
  - the reviewer.
- Then `prepare_rerun_v1.py member BINDINGS_<entry1> BATCH_LIVE/batch/RERUN_BATCH_APPROVAL.json`.
- Check with `c.check_rerun_approval` on every plan of item 1.

## Step 5 — execution loop (each action: upload once, then launch, readbacks)

For each action, in this order, nothing reused:
1. **VPN check.** `D/vpn_record_v2.py begin <v>`; the escalated bare `rasdial`; then `finish <v> --escalated-call claude_code_powershell_tool_call_dangerouslyDisableSandbox_true --exit-code 0 --stdout-file <file>`.
2. **Probe.** `python -I -B batch_call_v1.py probe BINDINGS_<entry> <key> <p>`, then a written `INSPECTION.json` of the probe: verdict, our processes, other mainline, GPU0 free memory.
3. **Clock.** `python -I -B batch_call_v1.py clock BINDINGS_<entry> <key> <k>`.
4. **Executor.** `python -I -B execute_delegated_action_v14.py <upload|launch|readbackN> <review>/RESPONSE_TEXT.md --bindings BINDINGS_<entry> <p> <v> <k> [--monitor <m>]`.

Within the probe's 15 min freshness and the VPN record's 300 s at gate open, so run 1–4 back to back.

**After a launch:**
- run `monitor_rerun_v1.py BINDINGS_<entry> <m>` at most every 30 min;
- run a readback only when `amended_state` says AWAIT_READBACK(entry, i). Readback r1 needs either a completed monitor call or the launch window end.

**After a terminal readback:**
- rerun amended_state on the live policy;
- on NEXT_ATTEMPT(next item): `batch-item`, then `member`, then repeat the loop, with no new reply.

**Stop and report to the user on:**
- any outcome other than NEXT_ATTEMPT or AWAIT_READBACK;
- a refused slot;
- a probe that shows an unlisted GPU job;
- remaining validity too short for the next launch;
- anything unexpected.

Never retry a call, never signal the other mainline, never touch CL125 or CL129.

## Afterwards

- Delete `/mnt/evo/thsxw/skillformer_obs_boundary_v1_data` when our 241 runs are done. The user keeps it until then (2026-11-11); confirm with the user before deleting.
