# Review request: rerun chain design v1 (design review, round 1)

> 中文摘要：请复审 16 h 重跑链的设计。时限修订 v5 已经由用户批准生效，现有执行链把 18 条网格、6 h 上限和入口名写死在代码里，所以要把整条链参数化，改由一份按 SHA 固定的"批次清单"提供这些参数。这一步只审设计，代码还没写。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only design review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The original diagnostic batch keeps running and is not touched.

**Status.**
- The time-limit amendment v5 passed your round 5, and the user approved it at about 10:15. The approval is recorded verbatim in `aris-handoff/AMENDMENT_REQUEST.md` (`bc74247a…58bc`), in the entry's "用户批准" block.
- In the same message the user told Claude to make operational decisions like this itself.
- Claude decided to let the original batch run until its window ends and to prepare the rerun chain now.

**The design.** `POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V1.md` (`ae5c3634821a2264a6310e0e77d6a598274a5fd0c61293a66f963a715138d141`). In short:
- **Batch manifest.** One pinned file carries the entry names, stage, roster, per-run limits, window, training entry and closure, and gate purpose.
- **Common v24.** It checks the manifest against fixed rules: every run belongs to the registered grid; the cap is at most the approved 57,600 s; the window covers the roster. It keeps every other v23 check.
- **Other chain parts.**
  - Stage v17r takes a subset roster and the cap from the request; nothing else changes.
  - Supervisor v15, remote v16 and accept v15 take the run count and stage from the spec or manifest.
  - Accept v15 does not compute the §3.4 selection for reruns.
  - Executor v14 is pinned to the new files.
- **Roster as data.** `classify_truncation_v1` (amendment §2) and `build_rerun_roster_v1` (§3–§4) produce it. `amended_selection_v1` and `compute_u_v3` (§5) cover selection and U.
- **Window.** roster × (57,600 + 3,600) + 3,600 s, for example 103 h for six L runs.
- **Quiet window.** The date of the other mainline's next preflight or launch is a fact only the user knows, so Claude asks for it before launch.
- **Same parameterization for the formal chain.** It also serves C4b/C5 of the formal chain (batch E and the formal batches), so the work is done once.

**Context.** The current chain files are in `POST_20261108_DIAG_BATCH_V1/`: `a4_action_common_v23.py` (see `task_config`, lines 320–421, and the constants at lines 101–133), `a4_remote_stage_v17.py`, `a4_detached_supervisor_v14.py`, `a4_detached_remote_v15.py`, `a4_detached_accept_v14.py` and `execute_delegated_action_v13.py`. Your package-1 review (`CODEX_REVIEW_P1_ATTEMPT1/RESPONSE_TEXT.md`, `b2288e8f…c6312`) is being fixed in parallel.

## Please review

1. Is a pinned manifest the right parameterization, or is there a simpler sound route? For example, a per-roster code constant re-reviewed each time.
2. Which v23/v14 checks must be carried into v24/v15 that the design does not mention?
3. Are the window rule and the cap rule sound, and is anything missing for running the reruns after the original batch's readback?
4. Does using one parameterized chain for the diagnostic reruns and the formal batches create a coupling risk?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
