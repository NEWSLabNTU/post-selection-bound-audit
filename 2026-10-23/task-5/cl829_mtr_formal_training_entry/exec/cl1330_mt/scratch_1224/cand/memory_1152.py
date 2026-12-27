"""The state of this seat on 12-25 11:52: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-25 11:36 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-25 11:36 PC (history)').rstrip('\n') + '''

## STATE 12-25 11:52 PC (CURRENT) — usage limit; the draft is corrected and passes the gate, NOT delivered
- The four readers' corrections are all in: N\\cand\\sec2_r2.md (replaces sec2.md), body_1225.md, parts_1225.md, short47.py, FIX.json. Trial N\\cand\\try\\t4.md = gate PASS; t5.md = same plus the Wayformer evidence (columns bad 0, gate not run). V\\code untouched, list 33a89aaf.
- Still （待写） in parts_1225.md: CONCLUSION, TIES, PROJ, BIT, the full-size line in ACCEPT, the chain sentence in CORRECTION point 7.
- Two fresh readers of t5.md (workflow wf_24442066-9dc, script recheck-corrected-stop-table) were stopped by me at the limit, no result; run them again.
- 241 look #11530 (11:43): ledgers 06 and 07 fully read, equal replacement forecasts in 0 windows, projection inequalities held for 15 made-up truths, first 3 truths of 06 through; 08 was at window 5500. Next: V\\site241\\y05_results.sh once (many48 ends about 13:10-13:30, full-size run about 15:00-15:30, chain48 not before 12-26 morning), then V\\records\\stops47\\ties_table.py <look> <out> gives the numbers.
- Then build, columns, gate, ONE delivery (file name DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md). To be asked in it: joint isolation yes/no (staged_r11.py:522-523, my leaning yes, about 3 h of retests); whether one seed of the Wayformer first read got through scenes and annotations.
- After that the MTR response table (waits for the shared code's path). First read NOT approved.
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = rows[at[0]].replace('CURRENT 12-25 11:36', 'CURRENT 12-25 11:52').replace('delivery being written', 'delivery drafted, gate PASS on the trial, numbers of 241 still to be filled')
q.write_bytes('\n'.join(rows).encode('utf-8'))
print(rows[at[0]])
