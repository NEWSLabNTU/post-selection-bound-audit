# Dispatch: revise the nuPlan held-out registration to v0.7 (to the session that drafted v0.6)

Written 2026-11-20 15:51 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `REPORT_CL408_HELDOUT.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The confirmation of v0.6 found two MUST edits and one SHOULD, all in section 4. The lead has ruled the three items that v0.6 marked as awaiting confirmation. Apply the five items below and nothing else. After your delivery the reviewer checks the diff and the lead decides on the freeze.

## Rules

A document edit only: no study code run, no server, no restricted data or results. You may read the two source files named below. Write only the output files. Check each SHA-256 first and stop if one differs. If an item cannot be applied as written, stop and report; do not choose an alternative.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- `cl365_draft_heldout_registration_v0_2\out\HELDOUT_ROUND2_REGISTRATION_v0_6_DRAFT.md` — `984a0d35c3da2377975a8d626cd366bcd09a6957cdecd078b46bf91ed2984808`
- `cl365_draft_heldout_registration_v0_2\out\BINDINGS_HELDOUT_ROUND2_v0_6.md` — `5c46cd7803baff02736eca410b5b9364c22774fd8d41c797ba0315646c8c8c0e`
- `cl365_draft_heldout_registration_v0_2\out\PENDING_CONFIRMATIONS_v0_6.md` — `a37242094fb5eeeb396264f2b01ebaa389594bc21beffb770a6145f34f3aac18`
- The confirmation `cl409_gate_three_deliveries_1524\CONFIRMATION_HELDOUT_REGISTRATION_v0_6.md` — `b0a2e60c8ceec59bdeea6a0ef433a5c6513c5cc88c031b5f1a2fee230580e4ac`
- The lead's ruling of 15:39 `cl410_rulings_1539_freeze_exposure\RULINGS_2026-11-20_1539_three_items.md` — `c83048caee6b6b5ad43ce32f37d0483b7781475cef4e6448e358617d300a475e`
- The frozen day-band code `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py` — `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`
- The historical Policy reporter `cl162_policy_pipeline_code\code\cl162\report.py` — `96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa` (listed at line 11 of `cl162_policy_pipeline_code\SHA256SUMS_CL162.txt`)

## The five items

1. **MUST 1 of the confirmation: bind the θ call (v0.6 line 101).** Replace "θ1–θ4 的日级调用及其原随机流绑定照旧" by a statement that names the call. For each θ and each system, and for the common-support three-system mean, the call is the one at `report.py:67–74` and `241–245`: `analyze_effect` on B≡1 day rows with 10,000 replicates, seed 20261021 and no bundle, so that each effect that reaches resampling starts its own PCG64(20261021); the three-system mean first averages the three daily values. These calls stay outside the new-contrast catalogue. State the five expected strata by name (boston, las_vegas, pittsburgh, singapore, 未认证): the reporter chooses its strata through an option, so the registration must fix the value and not refer to the option. Use the confirmation's suggested insertion as the basis. Add `report.py` with its SHA-256 to the bindings.
2. **MUST 2 of the confirmation: catalogue membership (v0.6 line 103).** State, in this order: an undefined contrast (for example a failed W match, or a mean that depends on it) and an effect with no day rows are excluded; every distinct non-empty, integrity-valid day signature of the remaining effects is included before statistical usability is tested, so a signature whose day band later fails (a missing expected stratum, a stratum with one day, a zero original SE) still takes its bundle; one allocation per signature. Replace "缺失效应保留缺失状态，不占索引" so that "missing" can only mean "no day rows or undefined". State that the catalogue holds the twelve new dual-band contrasts for three systems and the common-support mean (at most 48 effects) and that no N6-1se contrast enters it. State that the caller keeps the signature-to-bundle association and checks it before calling `analyze_effect`, because the frozen function checks a bundle only after its early statistical return and a bundle carries no day identities (`stat_inference.py:209–219`).
3. **SHOULD of the confirmation: v0.6 line 113.** Replace the clause "回退标记本身不足以作双带判读" by "回退所得聚类带按 4.3 判定可用性；点值有限且两带均可用时，照该对比的登记范围判读。" Change nothing else in that sentence group.
4. **The three items ruled at 15:39.** The rules at v0.6 lines 103, 113 and 308 stand as written, subject to items 1–3. Replace the three markers "CL408 把关记录 §3 第 1／2／3 件，待确认" by "〔裁定：11-20 15:39 记录〕". The English sentence at line 308 keeps "冻结时逐字确认". Remove the first section of the pending list and keep the rest.
5. **Version and status.** Title and section 0.1 become v0.7; record that v0.6 was confirmed with two MUST edits and that this version applies them.

## Output

In `D:\Codex\2026-10-23\task-5\cl365_draft_heldout_registration_v0_2\out\`:

- `HELDOUT_ROUND2_REGISTRATION_v0_7_DRAFT.md`
- `BINDINGS_HELDOUT_ROUND2_v0_7.md`
- `CHANGES_v0_6_to_v0_7.md`
- `PENDING_CONFIRMATIONS_v0_7.md`
- `REPORT_CL411_HELDOUT.md`: for each of the five items, the v0.7 line and the old and new text in full; the number of diff blocks between v0.6 and v0.7 and a statement that every block belongs to one of the five items; anything you could not apply.

Print the report in your reply with the SHA-256 of all five files.
