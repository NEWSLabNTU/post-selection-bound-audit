# Review request: rerun chain design v8 (design review, round 8)

> 中文摘要：重跑链设计第 8 轮复审。第 7 轮的 2 项都与时钟停止有关：
> - 重跑终态的时长检查改用单调时钟，UTC 只用于报告和授权到期检查；
> - 门槛与时钟核对用同一次取样，时钟不一致优先，并在四分支认定之前单独处理。
>
> 补充 v5.1 改写了一句。这一步只审设计。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Files** (all under `aris-handoff/`; the folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`)
- Design v8: `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V8.md` (`7ea52d450e1a6ad66bc5dbacbee0af8d24629483ba0440be9ae6a5d2a9c3bd73`). §1.0000 maps the round-7 items to their fixes.
- Self-check: `…/POST_20261110_FORMAL_CHAIN_V1/SELF_CHECK_RERUN_DESIGN_V8.md` (`d155ac19536a98ee4903fb865f33cb202dcdb8a24660dc94c9c438c3640a0fdb`). It adds cases 148–153.
- Your round 7: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_RERUN_DESIGN_ATTEMPT7/RESPONSE_TEXT.md` (`e684a4e0…38d2`).
- Amendment: `AMENDMENT_REQUEST.md` (`1369983c29b6050d16818a1df79a3a45949e4a64cc7d2778151bddb94097253e`).
  - One sentence was rewritten in §9 item 3: the clock-consistency sentence from round 7. It now states the one-sample evaluation and the precedence of the clock stop.
  - The first 148,253 bytes are unchanged, and the file stays CRLF.
  - The previous §9 is archived as `…/POST_20261110_FORMAL_CHAIN_V1/ADDENDUM_V51_AS_REVIEWED_ROUND7.md` (`b3d91de4…7a63`).

**Main changes in v8**
1. **Monotonic interval check** (§7).
   - For `diag_rerun`, v7's UTC `validate_interval` is replaced by the same bounds on monotonic timestamps:
     - `origin ≤ child_started_monotonic ≤ child_finished_monotonic ≤ origin + remote_hard`;
     - child duration ≤ `child_hard`.
   - `origin` comes from the authenticated launch receipt. Supervisor v15 writes the two child values into the envelope.
   - UTC is kept for reporting and for the authorization-expiry check.
   - Case 140 runs end to end through wire acceptance, the zero-census release and `REPORT_USER`.
2. **Precedence** (§6 steps 2 and 2a, §4.3).
   - All four conditions (`clock`, `supervised_mono`, `supervised_utc`, `auth`) are evaluated on one sample.
   - A failing `clock` gives `CLOCK_INCONSISTENT_NOT_SPAWNED`, whatever the others show.
   - The classifier handles that status before the mapping and the four-way order. It verifies the recorded sample and the linkage, returns `UNCLASSIFIED_CLOCK_STOP`, and `amended_state` gives `REPORT_USER` with the attempt counted.
   - Test: the forward step that fails both `clock` and `supervised_utc`.

## Please review

1. Do the v8 changes close round-7 items 1–2, and is the rewritten §9 sentence acceptable?
2. Anything else that blocks implementation.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
