# Dispatch: resolution check of the round-27 packet v2 (Codex, the session that wrote PRECHECK_ROUND27_v1)

Paste only the text below the line into the Codex session that wrote `PRECHECK_ROUND27_v1.md`.

---

The drafter has revised the round-27 packet to v2 in response to your pre-check. Check whether each of your findings is resolved and whether the revision introduced new errors or inconsistencies. This is not a fresh pre-check. You write one report only.

Do not:
- edit the packet;
- run study code, connect to any server, dispatch anything or contact anyone;
- use any workflow skill, sub-agent or multi-agent orchestration.

Your earlier rules on what you may open still apply. Never read, list or search for WOMD evaluation labels.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

**Under check**, in `cl338_draft_packet_round27\`:
- `PACKET_ROUND27_v2.md` — `8e2b05d55bc96bb4e281fc268c264acd12868b0bfc2ebd2b7fb4201a50af508f`

**Drafter's supporting files** (to check, not to trust):
- `CHANGES_ROUND27_v1_to_v2.md` — `81caea23db1a9c7950c755c2e7936f67da9762f0a8260216c024af49a858662e`
- `CONSISTENCY_CHECK_ROUND27_v2.md` — `7d9ae16cec30bf4352c82d26c5c09ec6aecda9390b53e76f571f21efaf03d87f`
- `DEPENDENCY_LIST_ROUND27_v2.md` — `aaac24e10a622a2cd23958e3618bc4ef026a5e813337c23ac314c9cc5c1e3176`
- `SOURCES_ROUND27_v2.txt` — `5d070c08289719c6b45ae36f1d7f10c8eb8ce282f58a504304e02f6c08e699ba`
- `NOTES_ROUND27_v2.md` — `bbc6a6b52ac459608c3dd4db9c1c762febd60f081c2cd6227e8608016c4646c8`

**To compare against:** `PACKET_ROUND27_v1.md` — `781e302032ddddda3455062b10b9fa78a03e43a3b6108533419f9f6768a5bcba`

**Your pre-check and the reviewer's handling:**
- `cl340_precheck_round27\PRECHECK_ROUND27_v1.md` — `929844b9a275003466d403dfaf6a3672c552e138fb4580fbaad6cbc18724192c`
- `cl343_gate_round27_after_precheck\GATE_RECORD_ROUND27_AFTER_PRECHECK.md` — `05734b50ab41c986303b325e81b293d869e0d9ccfa50c3440d01619bea859e0b`
- `cl343_gate_round27_after_precheck\DISPATCH_CODEX_REVISE_PACKET_ROUND27_v2.md` — `1fc1ecb794e9d6a16b1677edcd15a1e6565569a0b3a4260dbbc418c099f75358`

## What to check

1. **Each finding.** Classify each of your findings 1–17 as resolved, partly resolved, not resolved, or not applied. Give the v2 line and the evidence (`file:line`). Where the drafter used different wording, or did not apply a finding, open the original it cites and say whether the original supports the drafter.
2. **Finding 9 and the reviewer's qualification.** Check that the consolidated paragraph states once, symmetrically, two things:
   - what running each item could and could not establish;
   - what dropping it leaves unmeasured and does not change.

   Check that no other sentence now tilts toward either disposition.
3. **New errors.** Check every changed or added sentence against its original: numbers, rules, definitions, quotations, dates and times. In particular, check the CL259 control results, the CL290 concentration reading, the L ≥ 2 correlation rule, the N6/S definitions and the held-out constraints added in v2.
4. **Nothing else changed.** Compare v1 and v2 in full. List every difference that is not in the change log.
5. **Consistency, identification and answerability.**
   - No number, rule or term may be stated two ways.
   - No wording may be distinctive of an earlier answer, and no round number may identify a single respondent.
   - The questions must be unchanged.
   - The reply format must allow a complete answer.

## Output

Write `D:\Codex\2026-10-23\task-5\cl346_resolution_check_round27\RESOLUTION_CHECK_ROUND27_v2.md`, then print it in your reply with its SHA-256.

The report contains, in this order:
1. One table with one row per finding: finding, status, v2 line, evidence.
2. New findings, each with:
   - severity (MUST, SHOULD or NOTE);
   - the packet line;
   - the evidence (`file:line`);
   - the smallest wording change that fixes it.
3. What you did not check.
4. One closing line: "No MUST finding" or the count.

No praise, no summary of the project, no proposals for new experiments.
