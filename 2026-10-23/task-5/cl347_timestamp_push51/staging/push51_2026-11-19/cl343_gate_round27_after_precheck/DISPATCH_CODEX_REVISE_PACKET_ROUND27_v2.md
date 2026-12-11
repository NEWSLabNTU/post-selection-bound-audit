# Dispatch: revise the round-27 packet to v2 (Codex, the drafting session)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND27_v1.md`.

---

Revise the round-27 packet to v2. You write documents only: do not run study code, connect to any server, edit or delete any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your drafting dispatch still apply: every fact comes from an original you opened; the packet stays neutral; no WOMD result appears.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

- The completeness pre-check: `cl340_precheck_round27\PRECHECK_ROUND27_v1.md` — `929844b9a275003466d403dfaf6a3672c552e138fb4580fbaad6cbc18724192c`
- The reviewer's gate record on it: `cl343_gate_round27_after_precheck\GATE_RECORD_ROUND27_AFTER_PRECHECK.md` — `05734b50ab41c986303b325e81b293d869e0d9ccfa50c3440d01619bea859e0b`
- Your v1 files in `cl338_draft_packet_round27\`: `PACKET_ROUND27_v1.md` — `781e302032ddddda3455062b10b9fa78a03e43a3b6108533419f9f6768a5bcba`, and their supporting files.

## What to change

1. **Findings.** Address every MUST and SHOULD finding of the pre-check, and finding 17's optional rewording.
   - For each, first open the original it cites and confirm it.
   - Where the pre-check is right, use its wording or an equivalent that the original supports.
   - Where the original contradicts the pre-check, follow the original and explain in the change log.
2. **Finding 9.** Follow the gate record's qualification: the consolidated paragraph states once, symmetrically, what running each item could and could not establish, and what dropping it leaves unmeasured and does not change.
3. **Questions.** Keep both questions and the two standing questions. Apply finding 14's reply-format change. You may raise the word limit by up to 150 words if the added material requires it; say so in the notes.
4. **Checks.** Re-run your consistency check on every changed sentence. Check that no number, rule or term is now stated two ways. Check that no change introduces wording distinctive of an earlier answer or a respondent-identifying round number.

## Output

In `D:\Codex\2026-10-23\task-5\cl338_draft_packet_round27\`. Do not modify or delete the v1 files.
- `PACKET_ROUND27_v2.md`
- `DEPENDENCY_LIST_ROUND27_v2.md`
- `SOURCES_ROUND27_v2.txt`
- `CONSISTENCY_CHECK_ROUND27_v2.md`
- `CHANGES_ROUND27_v1_to_v2.md`: one row per pre-check finding (applied, applied with different wording, or not applied because the original contradicts it), with the v2 line and the original you opened. Also list every other difference; there should be none.
- `NOTES_ROUND27_v2.md`

Reply with the six paths and their SHA-256. Do not send or dispatch anything.
