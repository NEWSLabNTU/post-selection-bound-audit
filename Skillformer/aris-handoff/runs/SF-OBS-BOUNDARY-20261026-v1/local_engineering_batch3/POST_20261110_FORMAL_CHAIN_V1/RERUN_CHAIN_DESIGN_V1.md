# Rerun chain for the diagnostic screen (16 h attempts): design v1

> 中文摘要：时限修订（v5，用户 10:15 已批准）要求以 16 h 上限重跑被截断和未启动的 run。现有执行链（common v23 / supervisor v14 / remote v15 / accept v14 / 执行器 v13）把"18 条网格、6 h、入口名"写死在代码里，不能直接用。
> - **办法**：把这条链参数化一次。run 名单、单条时限、窗口和入口名都来自一份按 SHA 固定的"批次清单"，不再写死在代码里。
> - **复用**：同一套参数化之后也用于正式链的 C4b/C5（批次 E 和正式批次），一次改造，两边都用。
> - **原批次**：照常跑到窗口结束，不提前停。
> - **目标**：原批次结束、readback 完成后，立即启动重跑。

Author: Claude Opus 5.5, 2026-11-10. Authority:
- the time-limit amendment v5 (`aris-handoff/AMENDMENT_REQUEST.md`, entry "2026-11-10 — …一次性诊断例外（方案 2，v5）"), approved by the user at 10:15 local;
- the user's instruction that operational decisions such as this are mine to make.

## 1. What has to change, and why

The reviewed chain hard-codes the original batch in five places:

| Place | Hard-coded today |
|---|---|
| common v23 | `TASKS`, `READBACKS`, `BUNDLE`, `STAGE`, `RUN_GRID` / `RUN_IDS` (18), `RUN_LIMITS` (21,600 s), `MAX_RUN_SECONDS` (6 h), `MAX_BATCH_SECONDS` (72 h), the scopes' "18" wording, and `task_config`, which requires all 18 runs |
| stage v17 | exactly 18 runs forming the full grid |
| supervisor v14 | `BATCH_STAGE`, `BATCH_RUNS = 18` |
| remote v15 | `BATCH` stage name |
| accept v14 | `RUN_IDS`, the §3.4 selection over the full grid |
| executor v13 | pins to all of the above |

## 2. Design

**A batch manifest** (`skillformer_batch_manifest_v1`, pinned by SHA in the plan payload) carries everything that varies:
- the entry names (bundle, task, readback) and the stage name;
- the run roster;
- the per-run limits;
- the batch window;
- the training entry and closure;
- the gate purpose.

The chain code holds only the rules that check the manifest.

| Component | Change |
|---|---|
| common v24 | `task_config` reads the roster and limits from the manifest. It checks that every run is a member of the registered 18-run grid; that the per-run seconds are ≤ the manifest's approved cap (57,600 s for the rerun); that the window covers the roster (see §4); and that the approval text names the manifest SHA. Every other check of v23 is kept verbatim: the training block, recorder block, codec-1 reference, projected authorization, paths and scopes (with the run count taken from the manifest). |
| stage v17r | v17 with a roster that is a subset of the grid (1–18 distinct members) and the cap from the request. The admission, process-group, overdue, deadline and log logic is unchanged. Trainer v6, run v15, boundary v15 and the diagnostic entry v1 are unchanged, which §3.2 of the amendment requires. |
| supervisor v15 | The run count comes from the spec, and the stage name from a fixed set {`diag_batch`, `diag_rerun`}. The rest is v14. |
| remote v16 | Stage-name set; otherwise v15. |
| accept v15 | The roster comes from the plan's manifest. The §3.4 selection is **not** computed here for `diag_rerun`; it is produced by the amended-selection handoff (amendment §5). Per-run evidence checks are v14's. |
| executor v14 | Pins to the new chain files; actions unchanged (upload, launch, readback). |

**The rerun roster is data, produced by a tool.** `classify_truncation_v1` reads the original batch's accepted readback and applies amendment §2 to every run. `build_rerun_roster_v1` applies §3 and §4: only runs whose outcome can still change the selection, in the fixed order lraw → lout → qraw → qout. A candidate that is out, stopped or selected adds no further attempts. The roster file and the classification report are pinned in the manifest.

**Selection and U.** `amended_selection_v1` binds each run's accepted attempt (original or rerun readback) and applies amendment §4. `compute_u_v3` keeps the U rule verbatim and computes only from that handoff.

## 3. Order of work

1. common v24, stage v17r, supervisor v15, remote v16, accept v15, executor v14, plus the preparer and bindings builder (derived from `prepare_diag_batch_v1`, `build_bindings_diag_v1`).
2. `classify_truncation_v1`, `build_rerun_roster_v1`, `amended_selection_v1`, `compute_u_v3`.
3. Server tests (CPU), then the real-entry walk on a policy copy up to the SSH boundary, with a synthetic roster.
4. Codex review of the whole set.
5. When the original batch ends: delegated readback (checklist v7), classification, roster, bindings, then upload and launch of `diag_rerun`.

## 4. Window and caps (decided)

- **Per-run cap:** 57,600 s (16 h), as amendment §3.2 states.
- **Window:** roster size × (57,600 s + 3,600 s) + 3,600 s. For L's six runs that is 103 h.
- **Admission and margins:** unchanged. The scheduler's rule "stop admitting when the remaining window < cap + grace" protects the end. The window is only a ceiling: the batch ends as soon as every roster run has ended.
- **Run authorization and quiet window:** must cover the whole window.
  - The user's current confirmation ends 2026-11-12T10:15Z.
  - The quiet-window field records when the other mainline will next start a preflight or launch. That is a fact only the user knows, so Claude does not fill it in: before launch, Claude asks the user for that one fact.
  - Coexistence itself needs no new decision, because the user's bottom line of 2026-11-09 is "只要不kill另一主线的进程就行". The coexistence evidence of `rb1108a` is reused.

## 5. Not changed

- **The diagnostic training definition:** trainer v6, run v15, boundary v15, the diagnostic entry, the recorder block and the cadences.
- **The reviewed transport and the probes.**
- **The admission rule** (cap + 2,048 MiB).
- **Never signalling or interrupting the other mainline.**
