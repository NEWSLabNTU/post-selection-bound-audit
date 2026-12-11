# Dispatch: final review of the blind final-fit entry before code freeze (to a fresh Codex session)

Written 2026-11-21 14:13 (UTC+08:00) by the reviewer. Open a **fresh** Codex session. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is

Before the nuPlan held-out recordings are read once, every parameter applied to them is fitted on 40 development days by one program per system, sealed and timestamped. The fit is blind: before the held-out read nobody may see any performance it produces or any selected parameter. A parameter sealed wrongly cannot be refitted after the held-out read; a value seen cannot be unseen. The program is implemented and has run end to end on stand-in labels. It is not frozen. This is the one review before the freeze.

A review of a sibling program yesterday found that a full pass on synthetic data had hidden a crash on a value shape that only real data has (a JSON null). Treat "all stand-in checks pass" as evidence about the stand-in only.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. No server. You may unpack the package locally and read it, and run its unit tests only if they use synthetic inputs bundled in the package. Open no development label, per-window or per-day result table, action-label table, held-out or sealed data. Write only the output file named below. Check each SHA-256 first; stop if one differs.

## Files

- Specification: `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` — `032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252`
- Rulings: `cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md` — `e0eae715be6c04c318774fdafc783b5bcae4b465e93cd7230dc099cb7af25e82` (seal boundary); `cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md` — `2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3` (relaunch rule, five conditions); `cl454_rulings_seeds_repair_concentration\RULINGS_2026-11-21_1205_seeds_repair_concentration.md` — `bae538331834042b0b4ad3468225bbea87882bf6d61289d33835333396bb0416` (repair rule)
- Freeze candidate: `cl449_heldout_blind_fit_entry\deploy\deploy_cl449_v4.tar` — `495bc8f68a8c84705c3a9d28ab1bab3f39c714f4e00df319dbe9919bee930ffb`; per-file digests `deploy\SHA256SUMS_deploy_v4.txt`
- Report and evidence: `cl449_heldout_blind_fit_entry\REPORT_CL449.md` — `1ba43340bb09f9f6569a2f675a42c242285e6d8848c48d4d258aaba7e6f49c55`; `evidence\`
- The frozen registration, frozen cores and data-writer code named in the specification's Source register (verify the digests you rely on). Where code and a frozen text differ, the frozen text is right.

## What to look for

Every finding with `file:line` in the code and in the specification or frozen text, and the exact fix:

- **A. A different number would be sealed.** Any step of specification sections 2 and 5 that the code computes differently: exclusion sets, P10/P3 fallback and the double-empty stop, ridge standardiser and keep-mask, N6 axis and amplitude, the two grids and twelve thresholds, tie orders and the 1e-6 mm tolerance, the N6-1se SE and its inclusive comparison, the K = ∅ refit, numeric τ carried unchanged, every element of the P_diff fit (rows, weights, standardiser, seeds and streams, optimiser, 8,192 draws, state after update 3,000).
- **B. Something forbidden could become readable.** Any byte outside the closed list of clause 11.6 that could reach stdout, stderr, a log, an exception message, a file name, a file length, an existence or timing signal, the receipt, or the access journal — on success, on every failure path, and when killed.
- **C. Real data would behave differently from the stand-in.** Open the real-mode path line by line (release check, unlock, `check_split`, the truth reader, every field read from the ledgers, feature tables, cache and fold file). For each input field, compare what the code assumes with what the real writer of that file can emit (null, missing key, empty stratum, non-finite value, duplicate or reordered ID, a window with no legal swap, a day with one recording). List every assumption the stand-in never exercises.
- **D. A check that does not check.** A fixture or unit test that passes regardless of the data, a reference that reuses the code it certifies, a determinism comparison that omits an output.

Do in particular (state for each: confirmed, or wrong with evidence):

1. Byte-compare every frozen core in the package with its bound original.
2. The seal sequence and the start-up rule of v4 (`cl449/worker.py`): permissions before rename; a sealed directory counts only with a SUCCESS receipt; otherwise deleted unread at the next launch; the per-system exclusive lock. Can any interleaving leave a readable partial artifact, or let a second SUCCESS replace the first?
3. The relaunch rule in code against the ruling's five conditions and the repair rule.
4. The receipt writer: every field, its type and source; that no field can carry a selected value, a rate, or a stage.
5. Report section 9 items 6–15 (the executor's own design decisions): any that changes a sealed number or a readable field.
6. Ten steps of specification section 2 or 5 of your own choosing: trace each from the specification sentence to the function and to the stand-in evidence. Name them and say why.

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl458_final_reviews_2\REVIEW_FINAL_DIFF_CL449.md`, in English: verdict in three lines (freeze / freeze after listed fixes / do not freeze); findings numbered, each MUST (kind A–D) or SHOULD, with the fix; the six checks, one paragraph each; what you did not check. Reply with the SHA-256 and the MUST list only. No style commentary, no refactoring advice, no safeguards beyond the specification and rulings, no new tests beyond what a finding requires.
