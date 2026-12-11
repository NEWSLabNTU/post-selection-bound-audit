# Dispatch: resolution check of the round-25 and round-26 packets v4 (Codex, the session that wrote the v3 resolution check)

Paste only the text below the line into the Codex session that wrote `RESOLUTION_CHECK_REASK_PACKETS_v3.md`.

---

The drafter has revised both packets to v4 in response to your v3 resolution check. Check only this round's changes. You write one report only. You do not edit the packets, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. Your earlier rules on what you may and may not open still apply; never read, list or search for WOMD evaluation labels.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

**Under check**, in `cl324_draft_reask_packets\`:
- `PACKET_ROUND25_v4.md` — `888039a1bde55ed85e25d2d6f51dcce1200b23ab53da4f143820abcde94d8d2d`
- `PACKET_ROUND26_v4.md` — `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`

**Drafter's supporting files** (to check, not to trust):
- `CHANGES_ROUND25_v3_to_v4.md` — `6a0b3835bc2d61e185020fef7c4ab1e0b046e2ed987ee878dc431d9ba3df9ec8`
- `CHANGES_ROUND26_v3_to_v4.md` — `35319368fdc1fbc56c8075cf106c506680a2a129bfb11ffcfdf864c0fd3e386d`
- `CONSISTENCY_CHECK_ROUND25_v4.md` — `daa46c0610126e76d0b4a5f6b91cb68e9fba7bd86ed6cc0321723d5e374cd75f`
- `CONSISTENCY_CHECK_ROUND26_v4.md` — `f67ab8361766696761f57bc22b27efe1300c1791c96f289b69af10e08a418f85`
- `DEPENDENCY_LIST_ROUND25_v4.md` — `708fcc50809c257846b3953199718b6b740aad5af2d2056b3cbed63b28024362`
- `DEPENDENCY_LIST_ROUND26_v4.md` — `62f070b5829bd19ada9894a238b7c39eb1378f73ab22ba4ae67fb13414a346e0`
- `SOURCES_ROUND25_v4.txt` — `3fe4fe9f0eedb24b20cc8b7de084b1211a7b279d127a5582abf2a067d0ac2424`
- `SOURCES_ROUND26_v4.txt` — `8255784a6e90df860bf34cc7435fb444438ec4f2d24ccd473876f427343d00da`
- `NOTES_ROUND25_v4.md` — `dd04cfae34596867764402ce38cd0345f7daa0e0eb4a6c46895aca197ab1c6d1`
- `NOTES_ROUND26_v4.md` — `e1d28d426be653e230fbc412b2ea7475120545e7c5f152ff0b50ab8364c6dfe1`

**To compare against:**
- `PACKET_ROUND25_v3.md` — `a5075d8deeb3ce2e711dfec315c1c863e4e0d3d34345ba9c5910d48f9af0105e`
- `PACKET_ROUND26_v3.md` — `9bd1052af59722210dc2e5796f8dce05d5fc17f3bbee53dc6b51df2c18700cdf`
- `PACKET_ROUND25_v2.md` — `99ce2e49dd071a04afd3d11a14454e62ed5660da056c45e2a06eb65f5358e286` (question text only)
- `PACKET_ROUND26_v2.md` — `52208f54fffaec3a2167bf9354b58b79e52c5377aac02a8c6feaf8aa51d614b6` (question text only)

**Your report and the reviewer's handling:**
- `cl330_resolution_check_round25_26\RESOLUTION_CHECK_REASK_PACKETS_v3.md` — `08e26f4315b128660281d493e45c94519edc4bd6c98ce7e0b40407c9d8e6ac1e`
- `cl331_gate_after_resolution_check\GATE_RECORD_AFTER_RESOLUTION_CHECK.md` — `96b382f6a323c8ad502fd5ccec24b2a9a71c85cc43fdeba0308c5a1811b1b04d`
- `cl331_gate_after_resolution_check\DISPATCH_CODEX_REVISE_REASK_PACKETS_v4.md` — `3ecfe325e03e7be70af06fe02f5459effcd6d87e0564d1e051c258ea60234ab6` (items 1–11 are what the drafter was asked to do)

The four status documents listed in your previous dispatch still apply.

## What to check

1. **Each item.** Classify each of items 1–9 of the v4 dispatch as resolved, partly resolved, not resolved, or not applied. Give the v4 line and the evidence (`file:line`). These items cover all your v3 new findings and the question-text point.
   - Where the drafter used different wording, say whether the original supports it.
   - Item 1 asked the drafter to rewrite, not delete: the origin section must still say what each proposal specified and on what operational basis. Check that this content survived.
   - Check that no new sentence echoes wording distinctive of either earlier answer. Compare against both round-17 answers.
2. **Status statement.** The round-25 status sentence must be true as of the cutoff time it states, by the four status documents. It must not claim anything that a resumed WOMD run later today would make false.
3. **Questions.** Every question prompt must be verbatim identical to v2. The word limits must remain 900 and 1,200.
4. **Nothing else changed.** Compare v3 and v4 in full. List every difference that is not in the change logs.
5. **Consistency.** Check that no number, rule or term is now stated two ways within a packet or across the two packets, and that no round number, model family or file name in either packet identifies an earlier respondent.

Report a MUST-level problem outside the changed text only if you see one; do not repeat the full check.

## Output

Write `D:\Codex\2026-10-23\task-5\cl332_resolution_check_v4_round25_26\RESOLUTION_CHECK_REASK_PACKETS_v4.md`, then print it in your reply with its SHA-256.

The report contains, in this order:
1. One table per packet, with one row per item: item, status, v4 line, evidence.
2. New findings, numbered per packet, each with:
   - severity: MUST (a respondent could answer differently because of it, or a statement is wrong), SHOULD or NOTE;
   - the packet line;
   - the evidence (`file:line`);
   - the smallest wording change that fixes it.
3. What you did not check.
4. One closing line per packet: "No MUST finding" or the count.

No praise, no summary of the project, no proposals for new experiments.
