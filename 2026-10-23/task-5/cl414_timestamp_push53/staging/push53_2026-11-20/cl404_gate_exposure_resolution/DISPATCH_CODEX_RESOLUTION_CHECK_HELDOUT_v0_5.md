# Dispatch: resolution check of the nuPlan held-out registration v0.5 (to the session that reviewed v0.4)

Written 2026-11-20, after 12:51 (UTC+08:00), by the reviewer. Send to the same Codex session that wrote `REVIEW_HELDOUT_REGISTRATION_v0_4.md`. If that session is gone, open a fresh Codex session that has not drafted or reviewed any version of this registration or of the exposure design, and have it read the v0.4 review first. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter revised the registration in response to your review. Check whether each finding is resolved and whether the revision introduced new faults. The held-out split is read exactly once under the frozen version of this text.

## Rules

All rules of your review dispatch still apply: an offline document review. Do not run study code, connect to any server, or open split lists, held-out or sealed data or results, WOMD evaluation labels, prediction shards or per-window result files. Write only your output file. Check each SHA-256 below first; stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your review `cl395_reviews_three_drafts\REVIEW_HELDOUT_REGISTRATION_v0_4.md` — `15f195f2549a8d10f49862cadd679058784fabbf1b9318558250ce1842c30220`
- The revise dispatch `cl398_gate_three_reviews\DISPATCH_CODEX_REVISE_HELDOUT_REGISTRATION_v0_5.md` — `8604baa7aa6dfa9c312c4987cca8569c60413e626d4d71e89692f3fbadc801bf`
- The questions put to the lead `cl398_gate_three_reviews\QUESTIONS_FOR_LEAD_2026-11-20_1204.md` — `07486342044f709265206f614b607b368f7fc151e6183b65b8e8cc38507c03d6`
- The lead's rulings: 11:36 `cl396_rulings_six_items_and_gate_cl250_seed3\RULINGS_2026-11-20_1136_six_items.md` — `5e3a161a4e0c3e12dfac4d987f6c383582c2e966bcd00c1e952d0e6b7a2b1c5b`; 12:19 `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`; 12:42 `cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md` — `27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a`
- The reviewer's gate record `cl401_gate_v0_5_drafts_and_cl286_resolution\GATE_RECORD_V0_5_DRAFTS_AND_CL286_RESOLUTION.md` — `edca0330aa87971e632663b9acf03f3abf58a37d3fbb8924e3c7a8fdf729a528` (section 4 only)
- The reviewer's reading of the round-32 consultation `cl403_reading_round_32\READING_ROUND_32.md` — `4c53f8d26ce6467b1f30739cc896eb6d8c93d3e271ced89a0815d2c67ff5b58b` (section 2 only)

In `cl365_draft_heldout_registration_v0_2\out\`:
- `HELDOUT_ROUND2_REGISTRATION_v0_5_DRAFT.md` — `9480c45f3110dc32ce0a0234a9d61a5d2e31caf98ac3da820890b5fcd1637977`
- `BINDINGS_HELDOUT_ROUND2_v0_5.md` — `94dd44bf330887155b80159875bd7db2b3ae64f4595606a2dc4ceeb85938d53c`
- `CHANGES_v0_4_to_v0_5.md` — `f1c1de85c0f6309d22ae198e58e429bb0255dcb6edddebe6e9e6cef77cdeabd7`
- `PENDING_CONFIRMATIONS_v0_5.md` — `fe6cae5c01e8b0a09de504406c147cc4879877765ba33426e92acf1ee948eac6`
- `REPORT_CL398_HELDOUT.md` — `a6b2e07ae28016b7b77c5760243e26822d94623dadb06c3b63d28b557de81fd6`

You may open any source the draft cites, as in your review.

## Status of the "pending" paragraphs

- **Q1, Q3, Q5b, Q9**: adopted by the lead at 12:19 as written. Treat as ruled; the markers are not findings.
- **Q5** (two English edits): adopted in substance; the sentences are confirmed word for word at freeze.
- **Q2 is withdrawn.** The gatekeeper's suggestion (one donor map shared by the three systems) contradicted an earlier ruling, and the drafter followed it in §5.1 and §11.19 (lines 103, 304, 308). The next version restores what was ruled: per-system maps, donors restricted to those with a finite predicted residual from that system's sealed final model, the bound tie order, −1 for no donor; and, by the 12:42 ruling, a window whose speed is non-finite enters no donor pool and, as a recipient, is recorded as "no donor" and abstains. Do not count the current shared-map text as a finding. Do say what the rewritten §11.19 must state to be executable from the bound development code, which builds one map from one replaceability mask.
- **Q4** (cluster band when every variance component is zero): the consultation is finished; both outside answers and the gatekeeper favour the split rule (θ1–θ4: the frozen sentence taken literally, a flagged zero-width band; new contrasts: cluster band unavailable), and the lead's ruling is pending. v0.5 states the other rule (unavailable for both). Do not count that as a finding. Do say exactly which sentences of §3.2, §4.2–4.5 and §11.15 must change to state the split rule without contradiction, including what is printed for a θ when one of its two bands is unavailable (§4.2 lists θ1–θ4 among the two-band quantities; §11.15 says the missing-band rule applies to those quantities and also that θ1–θ4 keep their frozen wording).

## What to check

1. **Each finding, 1–15.** One status each: resolved; partly resolved, with what is missing; not resolved; or resolved differently from your edit, with whether the difference is sound. Give the v0.5 line.
2. **The missing-value table (§1.6).** Is every registered output covered by exactly one row, and does each row agree with the section that defines the quantity? The gate record questions the "ratio" wording in the row for θ1–θ4, given that Stage 2 line 247 records those parameters as denominator-free means; say whether that wording is right.
3. **The day-band call (§4.2, line 91)** against the frozen implementation it cites: strata, seed, replicate count, index sharing, the quantile index, and every condition under which the implementation returns "unusable".
4. **The English renderer (§3.3–3.4, §11.11, §11.12, §11.15).** Enumerate the cases: point available or not; two, one or no bands; reference 0 and reference Δ; sign of the point. Is exactly one output defined for each, with no sentence that can state something false?
5. **Three numeric gates (§2.4, §5.2, §11.3, §11.6).** Can a held-out run be executed from the sealed artefacts as listed, without any development quantile being recomputed on held-out inputs?
6. **The single-read order (§1.5, §11.14, §11.21).** Is there any step that needs a label-derived quantity before the seal, or any failure after the join that could change the population?
7. **Transfers.** Any sentence that carries a development fact to the held-out split, or a WOMD rule to nuPlan, beyond the uses you accepted in your review.
8. **New faults.** Anything the revision broke or made ambiguous.

## Output

Write `D:\Codex\2026-10-23\task-5\cl404_gate_exposure_resolution\RESOLUTION_HELDOUT_REGISTRATION_v0_5.md`, then print it in your reply with its SHA-256.

1. A resolution table, one row per finding 1–15.
2. New findings: severity (MUST, SHOULD or NOTE), section and line, evidence with file:line, the smallest edit.
3. Your answers on Q2 and Q4 as asked above, and to items 2–7.
4. What you did not check, and why.
5. A last line: "Ready to freeze after the listed edits: N MUST" (N may be 0).
