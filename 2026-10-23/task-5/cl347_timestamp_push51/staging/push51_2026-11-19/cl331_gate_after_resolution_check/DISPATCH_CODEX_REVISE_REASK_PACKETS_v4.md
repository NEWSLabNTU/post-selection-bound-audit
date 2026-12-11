# Dispatch: revise the round-25 and round-26 packets to v4 (Codex, the session that drafted v1–v3)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND25_v3.md` and `PACKET_ROUND26_v3.md`.

---

Revise both packets to v4. You write documents only: you do not run study code, connect to any server, edit any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your original dispatch still apply: every fact comes from an original you opened; the packets stay neutral; no WOMD result appears.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

- The resolution check of your v3: `cl330_resolution_check_round25_26\RESOLUTION_CHECK_REASK_PACKETS_v3.md` — `08e26f4315b128660281d493e45c94519edc4bd6c98ce7e0b40407c9d8e6ac1e`
- The reviewer's gate record on it: `cl331_gate_after_resolution_check\GATE_RECORD_AFTER_RESOLUTION_CHECK.md` (SHA-256 on the next line)
  `96b382f6a323c8ad502fd5ccec24b2a9a71c85cc43fdeba0308c5a1811b1b04d`
- Your own v3 files: `PACKET_ROUND25_v3.md` — `a5075d8deeb3ce2e711dfec315c1c863e4e0d3d34345ba9c5910d48f9af0105e`; `PACKET_ROUND26_v3.md` — `9bd1052af59722210dc2e5796f8dce05d5fc17f3bbee53dc6b51df2c18700cdf`; and their supporting files.

## What to change

Make exactly the changes below, and nothing else. For each, first open the original the resolution check cites and confirm it. Where the original contradicts the resolution check, follow the original and explain why in the change log.

**Round 25**

1. **Indirect attribution (new finding 1).**
   - Remove sentences that repeat, or closely echo, wording distinctive of one earlier answer.
   - Rewrite them in neutral wording. Do not delete their content: the origin section must still say what each proposal specified and on what operational basis.
   - The resolution check's replacement sentences are a floor, not a reason to drop the rationale.
2. **Status (new finding 2).** Add a dated status statement. The wording must not go stale within hours: the WOMD run may resume later today.
   - Suggested wording, to check against the originals: "As of 19 November 2026, 15:00 (UTC+8): on nuPlan, the label-free checks have finished and the positive-amplitude predictions are sealed; on WOMD, no noise-control prediction has been sealed. No truth has been read for either dataset."
   - Keep "None … has been scored".
3. **Lost distinction (new finding 3).** Restore the v2 sentence distinguishing the forecasters' predictive ranges from resampling bands, in the resolution check's wording or an equivalent.

**Round 26**

4. **Round identifier (new finding 1).** Remove the single-respondent round number from the forecast passages. Use the resolution check's wording.
5. **What the P7 answer claimed (new finding 2).** Open `RESPONSE_ROUND16.md` and the round-16 packet. Write the narrowest statement they support of what the respondent did and did not claim. Use the resolution check's wording only if the original supports it.
6. **Checkpoint condition (new finding 3).** Restore that the motion-predictor checkpoints stay fixed, so the bands exclude variation from retraining them.
7. **Held-out run sentence (new finding 4).** Rewrite it so that both the failed positive control and the single held-out run clearly belong to the earlier draft, and nothing reads as a completed run.
8. **Training-side sealing (new finding 5).** Open the CL268 reports and specifications the resolution check cites. State the actual status of the training-side values, and the embargo as a rule. Do not describe as completed an operation that has not happened.

**Both packets**

9. **Question text.** Make every question prompt verbatim identical to v2.
   - Move the Choice 1 reminder ("identify the new scientific claim") and the Choice 4 scope sentence so that each sits immediately before its prompt.
   - Move "If none, say so" into the reply instructions.

**Checks**

10. Re-run your consistency check on every changed sentence. Check that no number, rule or term is now stated two ways within or across the packets, and that no change reintroduces a model family, a respondent-identifying round number, or a distinctive phrase from an earlier answer.
11. Keep the word limits at 900 and 1,200.

## Output

In `D:\Codex\2026-10-23\task-5\cl324_draft_reask_packets\`, for each round n ∈ {25, 26}. Do not modify or delete earlier versions.

- `PACKET_ROUND<n>_v4.md`
- `CHANGES_ROUND<n>_v3_to_v4.md`: one row per item above, marked applied, applied with different wording, or not applied because the original contradicts it. Give the v4 line and the original you opened. List every other difference between v3 and v4; there should be none.
- `CONSISTENCY_CHECK_ROUND<n>_v4.md`
- `DEPENDENCY_LIST_ROUND<n>_v4.md`
- `SOURCES_ROUND<n>_v4.txt`
- `NOTES_ROUND<n>_v4.md`

Reply with the twelve paths and their SHA-256. Do not send or dispatch anything.
