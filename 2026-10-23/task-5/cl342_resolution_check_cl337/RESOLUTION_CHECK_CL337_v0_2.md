# CL337 v0.2 resolution check

2026-11-19. The dispatch hash, all twelve listed input hashes and all 42 entries in `SOURCES_v0_2.txt` match. This check covers the revisions and their consistency, without repeating the original review.

Paths are relative to `D:\Codex\2026-10-23\task-5\`. A, B and C mean, respectively, `cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_2.md`, `cl337_noise_addendum03/SPEC_CL286_AMENDMENT_01_v0_2.md` and `cl337_noise_addendum03/WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md`. The change log, consistency check and source manifest are in that directory. Gate means `cl341_gate_cl337_review/GATE_RECORD_CL337_REVIEW_AND_CL307.md`; revision dispatch means `cl341_gate_cl337_review/DISPATCH_CODEX_REVISE_CL337_v0_2.md`. Other source filenames retain the locations defined in `cl339_review_cl337/REVIEW_CODEX_CL337_v0_1.md` and the verified source manifest.

“Resolved” below means resolved in the document contract. It does not certify implementation, test execution or lead approval. Prior NOTE findings requiring no correction are classified as resolved where their verified content is retained.

## A — Registration addendum 03

| Finding | Status | v0.2 line | Evidence |
|---|---|---|---|
| A1 — Branch-2 diagnostic | Resolved | A:43–49 | A:45 and A:47 match Gate:17–18 exactly, including the specified S/T substitution. A:43 supplies checkpoint substitution, registered seed order, S before S′ and S′-only output. The pending approval field follows revision dispatch:21; it is not evidence that approval has occurred. |
| A2 — Replacement map and numerical rules | Resolved; retained | A:9–41, :51–77 | Full comparison with A v0.1 shows these clauses unchanged apart from line displacement. The added A:43–49 diagnostic does not alter the trigger at A:41 or the replacement map at A:73–77. Evidence: change log:8; original review A2. |
| A3 — Disclosures and adopted literals | Resolved; retained | A:13, :19, :25, :53, :59, :65, :83, :89, :95, :101, :107 | These quoted texts are unchanged from v0.1. The five disclosures therefore retain the verified matches to `VERIFY_AUDIT_MUSTS.md:83`, :114, :129, :144 and :159. Evidence: change log:9; original review A3. |

## B — CL286 amendment

| Finding | Status | v0.2 line | Evidence |
|---|---|---|---|
| B1 — Complete truth-stage driver contract | Resolved | B:21–31, :103–107, :133 | The proposed `cl286_truth.py/run_truth_stage` owns authentication, A/B/C access roles, pre-write guards, reconciliation/promotion and scalar reporting. Whole-driver success and fault assertions cover the actual production path, including child roles. B:133 requires final functions, imports, guard/call/access/writer lines and hashes in both manifests before truth. Evidence: Gate:22–33; `SPEC_CL286_v0_3.md:131–145`; helper boundaries at `scoring.py:58–71`, `cl152_desc.py:347–354`, :572–598 and `wrap_cl168.py:144–161`. See NOTE 1 below. |
| B2 — Exact branch-2 renderer | Resolved | B:73–79, :127, :133 | B:75/:77 are character-identical to A:45/:47 and Gate:17–18. B:73 has the same ordering and substitution rule. B:127 requires exact S-only, S′-only and mixed/multiple-witness output, including within-seed S/S′ ordering and no diagnostics after prerequisite failure. B:133 binds the lead-confirmed templates at re-freeze. |
| B3 — Additional test cases | Resolved | B:105–107, :119–127, :133 | B:119 replaces the reversed source fixture at `cl286_constructed.py:308` with ordered N1 [0.60, 0.90] and N1b [0.00, 0.15] intervals. B:121 covers nonfinite endpoints and prerequisite R; :123 covers schema/parser/roster failures and valid controls; :125 tests both directions of S/S′ disagreement; :127 covers all witnesses and prerequisite precedence. Expected IDs, statuses and text are specified. B:133 requires mapping actual changed branches to executed assertions. Evidence: Gate:34–42; `cl286_constructed.py:300–321`; `cl152_desc.py:490–519`. |
| B4 — Arithmetic, directions and feasibility | Resolved; retained | B:7–9, :15–19, :37–51 | The reviewed source directions, ratio-of-means definitions, shared draws, NA dependencies and conditional feasibility statements are unchanged. Added B:25–31 supplies orchestration without changing those calculations. Evidence: full v0.1/v0.2 comparison; change log:13; original review B4. |
| B5 — Successor freeze record | Resolved | B:23, :131–137 | Existing freeze categories remain. B:133 explicitly adds the launch module/configuration to both manifests, resolved imports for all roles, actual guard/call/access/writer locations, approved strings and executed assertion evidence. B:23 verifies the deployed identities before any opening. Evidence: Gate:27–33; `SPEC_CL286_v0_3.md:90`, :131; change log:14. |

## C — WOMD carry-over

| Finding | Status | v0.2 line | Evidence |
|---|---|---|---|
| C1 — Missing section-10 location | Resolved | C:7–9 | Explicitly adds v0.10:352–361 and separate 2026-11-19 15:46 and 15:53 entries after the existing 12:22 ruling, preserving earlier history. The first entry correctly leaves T′/S′ pending at 15:46; the second records option C. Evidence: Gate:43; the two ruling files at :33–43 and :12–17 respectively; `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:352–361`. |
| C2 — Operative carry-over and dataset-specific boundaries | Resolved; retained | C:11–21 | Items 2–7 are unchanged from v0.1. They retain WOMD's population, resampling matrix, qualification, read/storage and observed-zero rules. C:21 still requires T′=1 testing; C:15/:17 direct the future denominator and literal drafting. The original NOTE's instruction to spell out T′=1→S′ NA in the eventual WOMD successor remains a handoff requirement, not a claim that v0.10 itself was edited. Evidence: change log:16; original review C2. |

## New findings

No new MUST or SHOULD finding. The following NOTE entries record the required driver and complete-diff checks.

1. **NOTE — Every step of the previous walk-through now has a specified owner and pre-truth freeze obligation. Lines B:15–31, :103–107 and :131–137.** Authentication maps to B:23; shared N1/N1b scoring and access accounting to :25; N2 scoring and guarded CL152 description to :27; guarded cross-wrapper reconciliation/promotion to :29; incoming-winner lookup and aggregation to :15, :31 and :39–49; readers/rendering to :17–19 and :55–99; report/stop writing to :31, :51 and :137. B:133 requires the concrete implementation of these responsibilities to be bound at re-freeze. No step is left available for unspecified post-truth code. Final implementation names, lines and hashes remain executor deliverables, as revision dispatch:22 requires.

   The specified assertions would detect the requested failures: B:107 tampers separately with manifest, configuration and resolved-import hashes and requires zero opens; tests four-window and smaller CL152 cells before their writer; blocks barred/unverifiable CL168 cells before staging; and prevents promotion or renderer consumption after wrapper/reconciliation failure. B:105 counts at the truth factory and `get`, including child roles, requires exactly 3+6+6 opens and 15 closes, checks per-window reuse and requires zero postprocessing opens/gets. An additional opening violates those assertions. B:107 also distinguishes a whole-file H5 identity failure inside the first authorized opening from a successor-code hash failure before opening; this matches `SPEC_CL286_v0_3.md:131`.

   The contract adds no forward pass, sixteenth truth access or sealed-file change. B:103 makes any real H5 open, forward or sealed-file write fail the stub test; B:137 preserves the production stop rule. Evidence also includes `ACCESS_ENTRIES_CL286.md:21–25`, `cl152_desc.py:347–354`, :584–596, `cl168_cross.py:459–471` and `wrap_cl168.py:144–161`. Smallest fix: none to the document contract; implementation and recorded acceptance remain required before re-freeze.

2. **NOTE — No unlogged difference or new cross-document inconsistency found. Lines A:1, :43–50; B:1, :21–32, :73–80, :105–108, :119–128, :133–134; C:7–10.** These are the complete changed/inserted ranges, including separator lines. A and B also update their titles to v0.2. Removing those inserted ranges and restoring the two old title lines reconstructs each entire v0.1 text exactly; all six drafts use LF line endings. C's title remains unchanged and identifies the source WOMD version v0.10.

   Every difference is accounted for by `CHANGES_v0_1_to_v0_2.md:7–16` and :22. Therefore the list of differences absent from the change log is **empty**. The supporting audit changes also match the log: the source manifest retains its original 30-line prefix and adds the sources at :31–43; after normalizing document headings and shifted line numbers, the consistency check retains every old row and adds 20 rows for the new clauses/quotes. Evidence: change log:23–25; `SOURCES_v0_2.txt:31–43`; `CONSISTENCY_CHECK_v0_2.md:34–111`.

   The new access counts agree with the frozen 15-role plan; test thresholds and rule IDs agree with the operative predicates; the two diagnostic templates and witness ordering agree between A and B. No numerical cutoff, estimand, resampling rule or dataset-specific exception was changed. The approval text `approved by the lead on 19 November 2026 at [time]` remains explicitly pending at A:43 and B:73, as required by revision dispatch:21 and Gate:21. Smallest fix: none; the reviewer should fill the field only after the lead's confirmation.

## What was not checked

- No study code or proposed synthetic/stub tests were run. The assertion assessment is a review of the specification, not a test-pass record or proof that the future implementation complies.
- No server was contacted and no task was dispatched. No truth file, prediction shard, ledger or per-window result table was opened. WOMD evaluation labels were not read, listed or searched for.
- No actual source-key join, H5 identity, remote seal, realized estimate, wrapper outcome or access count was revalidated. The old full review was not repeated beyond the source passages needed to check these revisions.
- Lead confirmation of the literals, final document freeze, executor implementation/deployment, executed acceptance evidence and signed code re-freeze were not established by this check. The specified later steps remain required.

A — NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_2.md: **No MUST finding**.

B — SPEC_CL286_AMENDMENT_01_v0_2.md: **No MUST finding**.

C — WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md: **No MUST finding**.
