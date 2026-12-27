"""The state of this seat after the delivery of the candidate: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-24 14:55 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-24 14:55 PC (history)').rstrip('\n') + '''

## STATE 12-24 15:50 PC (CURRENT) — release CANDIDATE delivered, receipt seen, waiting for rulings; nothing runs
- Order 15:19 in R\\records\\RULING_20261224_1519.txt, all five points done. ONE delivery: R\\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b (gate PASS). Never rewrite.
- **Candidate R\\RELEASE_CANDIDATE_MTR_WOMD_20261224.json e48c8e657875786fce57af34934bfaa6a355b3fb7a4cee74a825c8c1a4c3fc7f**: science lock (cc4bfe90) and tolerances 1e-7 / 1e-10 filled; open: owner ruling path + digest, period. When the ruling comes: read it in full, then `P -B -X utf8 R\\fill_ruling44.py <candidate> <sha> <ruling> <its sha> "<YYYY-MM-DD HH:MM>, UTC+08:00" <new release.json>` (not fill_ruling43.py); report the new digest and the period, then place release + 4 signed files on 241 and `P check`.
- 241 look 15:24 (#11465): Wayformer 06 qualification receipt there, windows 5858. Only that; 07, 08 not looked at.
- The signed lock pins staged_r11.py, program list, draft, watch page r2: any change = correction paper + new signature + new candidate. Watch page corrections stand in the delivery, section 6 part B (12 rows); the first one: nobody answers `end` while F_product is not sealed.
- Asked: (1) S_donor choice, store (advice) or looser bound; (2) permission: converter program on the PC + one read-only look on 241 (label file sizes, classes, host settings); (3) what when no answer helps and F_product is not sealed; (4) four sentences for the ruling; (5) minFDE@6, entered/left, 38 rows; (6) list of 12 folders; (7) two made-up runs.
- First read NOT approved. NDPNet running at the same time is no longer a reason to hold; no read brake.
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = '- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-24 15:50, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): release CANDIDATE e48c8e65 + delivery d6906890 out, receipt 5,858 seen, C-drive deletion done once (never again), nothing runs; waits for S_donor ruling, two looks, the owner\'s first-read ruling (then fill_ruling44.py); first read NOT approved'
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1)
