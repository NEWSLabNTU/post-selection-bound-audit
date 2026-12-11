# Dispatch: add action and stratum facts to the round-27 packet, v3 → v4 (Codex, the drafting session)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND27_v1.md` to `PACKET_ROUND27_v3.md`.

---

The reviewer's final reading of v3 found a completeness gap that the pre-check did not raise.

- Question 1 asks how a difficulty reference would match action counts or rates, both for G_direct as drafted and for an adaptation to N6 and S. The packet gives no action count or rate for any of these policies. It also does not say in how many outer folds G_direct took no action, although the drafted D1–D3 rule sets a fold with n = 0 to zero.
- Question 1 also asks what B1 and B3 would add. The packet does not say that the CL231 report already gives hindsight headroom and native error by candidate-count bin and by ego-speed band.

Add these facts as specified below. Change nothing else.

Write documents only: do not edit or delete any existing file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your drafting dispatch apply unchanged: `cl338_draft_packet_round27\DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md` — `65c175f3285b22c701e23ab9ab4e3c313b147bd5879becc4114094de4a92df29`. In particular:
- every fact comes from an original you opened, cited as `file:line` in the consistency file;
- no WOMD result;
- state the facts without interpretation and without any preference on the questions asked.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.
- `cl338_draft_packet_round27\PACKET_ROUND27_v3.md` — `cd7a3c10b9e8ba62358ff4890b654e8ba8284d2aed4a45c58304e388fe7cbe51`
- `cl231_policy_stage_real_run\REPORT_CL231.md` — `acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f`
- `cl259_direction_prior_selection_controls\REPORT_CL259.md` — `0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37`

Open the specifications these reports cite when a definition below is not stated in the report itself. Do not open per-window files, scored tables, ledgers or any truth file.

## Additions

### A. G_direct's actions (paragraph beginning "The first policy learner, G_direct", line 15)

After the sentence ending "−1.58 [−4.06, +0.91] mm.", add:
1. G_direct's out-of-fold action count for each system, out of the 2,915 windows. Also give the three-system mean action rate in both conventions the packet defines under "Reporting conventions for both drafts": acted windows divided by evaluated windows, and the all-window day-equal mean of the action indicator.
   - Source: `REPORT_CL231.md` section A.2, the `G_direct` rows `2_action_rate_count` and `2_action_rate_day_mean`.
2. How many of the 15 system-by-outer-fold combinations selected an infinite threshold τ*, so that G_direct took no action on that fold's test windows. Give the count for each system as well.
   - Source: section A.7, the `G_direct` rows for outer folds 0–4. Do not use the "最终" (final) rows.
   - The "出手数" and "出手率" columns of A.7 describe the selection side, not the outer test windows. Do not report them as test-window counts.

### B. N6's and S's actions (after the paragraph beginning "On the same development windows", line 21)

Add a short paragraph. The source is `REPORT_CL259.md`.

First confirm from section 1.3 that the rows `S(F0)` and `N6(F0) 主轴符号步` are the packet's S and N6. Their increments over C-med should be +7.62 and +5.12.

Then give, in the same form for both policies:
1. From section 2.2: acted windows per system, as a count and as a share of replaceable windows, plus the three-system mean share.
2. From section 2.3: the three-system mean increment on acted windows (equal weight per window) and the share of acted windows with a positive increment.
   - State what the increment is measured against and how the three-system figure is formed, as the report or its specification defines them.
   - If neither defines them, leave item 2 out and list the point in NOTES.

### C. Existing strata (section 1, after the paragraph beginning "The original request named both covariates")

Add one or two sentences. Say that the CL231 report already gives, for each system, mean H and mean native error by L bin (0, 1–26, 27–52, ≥53) and by ego-speed band, with window counts.

Give the three-system means of H and of native error, with each stratum's window count, for:
- the three bins with L ≥ 1;
- the three speed bands.

Source: `REPORT_CL231.md` section A.2, the `G_direct` rows `10_strata.*.H`, `10_strata.*.S0_loss` and `10_strata.*.windows`.

Take these definitions from the report or its specification:
- the speed-band boundaries and their unit;
- the meaning and unit of `S0_loss`;
- the weighting of the stratum means.

If a unit or the weighting is not stated there, write "as reported" for it and list the point in NOTES. Say that these are unadjusted marginal summaries. Add no interpretation.

## Output

In `D:\Codex\2026-10-23\task-5\cl338_draft_packet_round27\`:
- `PACKET_ROUND27_v4.md`
- `CHANGES_ROUND27_v3_to_v4.md`: each inserted sentence, with its line in v4 and its source `file:line`.
- `CONSISTENCY_CHECK_ROUND27_v4_ADDITIONS.md`: every number and definition in the added sentences, with its source `file:line`.
- `NOTES_ROUND27_v4.md`, only if a point above could not be established.

Leave the rest of the packet unchanged, including its two questions and its reply format with the 1,100-word limit.

Reply with the paths and their SHA-256. Do not send or dispatch anything.

## What happens next

The pre-check session checks the additions against their sources and confirms that nothing else changed. The reviewer then makes the final gate.
