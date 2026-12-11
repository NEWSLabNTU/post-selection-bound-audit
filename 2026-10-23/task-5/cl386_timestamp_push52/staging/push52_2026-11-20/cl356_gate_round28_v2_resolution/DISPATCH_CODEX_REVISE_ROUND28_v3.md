# Dispatch: three exact edits to the round-28 packet, v2 → v3 (Codex, the drafting session)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND28_v2.md`.

---

Make exactly the three edits below to the round-28 packet and nothing else. Write documents only: do not edit or delete any existing file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.
- `cl352_draft_packet_round28\PACKET_ROUND28_v2.md` — `59d215080a912a3dddc76e05c9bd3d44128eecacc9e5c04b2474a42003c497b2`
- Reason: `cl355_gate_round28_v2\RESOLUTION_CHECK_ROUND28_v2.md` — `675f68ac9824b466d3fc94a91be6d989f8804bbb4d947d2ec19352afec309e88` (findings 4 and 12)
- Gate record: `cl356_gate_round28_v2_resolution\GATE_RECORD_ROUND28_v2_RESOLUTION.md` — `1ba9cde4d65952e96fb53c19cf95220214238b8ab26444a9458f0eac07eb7e0d`

## Edits

**1. Line 35.** Immediately after the sentence

> It omits the three five-number distributions and the `absdJ0` median.

insert, in the same paragraph:

> For nonempty `rho_D` support, the report also gives the valid window and day counts, a nominal 98.75% band of the same type as in Table 3 when usable, and the reasons when it is unavailable; it separately reports the number of excluded replaceable windows. Empty support gives a null point and band with a no-eligible-windows reason. The all-window `absdJ0` mean likewise has a band or the reasons for its absence, with window and day counts. The report also includes the replaceable-window Spearman correlation of headroom and the same-action count, its support and its proportion. These summaries give no mapping from a window identifier to its value, and the two directional non-abstention counts are not separate fields in the success report.

**2. Line 41.** Immediately after the sentence ending

> provided the outgoing object’s anchor distance is also valid.

insert:

> Distances and validity flags come from the unchanged original cache; exact distance ties use candidate ledger order.

**3. Line 71.** Replace

> Identify which statistics, counts and identifiers each reader actually sees.

with

> Identify which of the described statistics, their counts and associated identifiers each reader actually sees.

Change no other character.

## Output

In `cl352_draft_packet_round28\`:
- `PACKET_ROUND28_v3.md`
- `CHANGES_ROUND28_v2_to_v3.md`: one row per edit, with the line number, the old text and the new text.

Reply with the two paths and their SHA-256. Do not send or dispatch anything.
