"""The state of this seat on 12-25 13:25: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-25 11:52 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-25 11:52 PC (history)').rstrip('\n') + '''

## STATE 12-25 13:25 PC (CURRENT) — stop table + S_donor DELIVERED, two runs on 241 still to be reported
- Delivered: V\\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md cc328702 (gate v6 PASS). Never rewrite it. Program list 33a89aaf, candidate a80f772e.
- Two answers awaited: (1) mainline: change staged_r11.py:522-523 so that a fault of the supplement leaves the main table (my leaning: yes; new list digest, about 3 h of retests, new candidate; trial in N\\opt); (2) 统筹: did one seed of the Wayformer first read get through scenes and annotations without a stop.
- Counted on the three formal ledgers: 0 windows with bit-identical replacement forecasts; 34 of 45 made-up-truth walks through at 13:22, all without inequality.
- Still to report in one line each: rest of many48 (about 14:15), full-size made-up run (about 16:00), chain48 (tonight at the earliest). Look with V\\site241\\y05_results.sh.
- 06 must be started alone, never with `all`: the program itself goes on to 07 after any hand-over.
- After that: MTR response table (reader in M\\response_table; waits for the shared code's path). First read NOT approved.
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = ('- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-25 13:25, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): '
               'post-label stop table + S_donor delivered (cc328702), two answers awaited, runs on 241 to report; then the model response table (reader ready); start 06 alone, never `all`; first read NOT approved')
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1)
