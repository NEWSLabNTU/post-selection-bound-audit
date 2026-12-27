"""The state of this seat after the two permitted looks: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-24 15:50 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-24 15:50 PC (history, but the candidate and how to fill it still hold)').rstrip('\n') + '''

## STATE 12-24 16:50 PC (CURRENT) — the two permitted looks are done, nothing runs, waiting for rulings
- Order ~16:43 in R\\records\\RULING_20261224_AFTER_1549.txt: delivery d6906890 accepted; two read-only looks permitted (label files stat only); full-size made-up run permitted BUT only after the S_donor decision and with the final program (its passing also decides whether the 12-24 dry runs count as the registered one); section 5 items 1, 3, 4, 5 and section 6 are with the mainline and the owner: **change no program before that**; the 12 folders are passed on by the coordinator.
- Result page R\\LOOKS_MTR_WOMD_20261224.md 10c9f86710bf90ce279008c21219deb364fb44c9bac5d9674812ea44276bfa63 (gate PASS). Never rewrite. 241 look #11474, 16:46:48, once; script and output in R\\site241\\look_1224\\q02_*. Do not repeat it.
- WALK section 2 rows 2, 3, 6 closed; row 27 closed but for one point: systemd-oomd runs and user@.service has ManagedOOMMemoryPressure=kill. Whether my tmux processes belong to that group was NOT seen (inferred: they are in the login session scope). The setting of the root and user slices was not read either.
- **In the full-size made-up run: look once at /proc/<my pid>/cgroup and at the ManagedOOM files of the groups above it**; if oomd covers it, report and start the first read in another way.
- First read NOT approved. When the S_donor ruling comes: program change (if stored), PC tests, 241 60 windows, then the full-size run (one seed to disk and accepted, about 1 h 7 min extrapolated, plus joint with one passer), tmux, cores 9,10,12,13,14,19,20,23, df first.
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = '- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-24 16:50, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): release CANDIDATE e48c8e65 + delivery d6906890 accepted, two looks done (page 10c9f867), C-drive deletion done once (never again), nothing runs; change no program before the S_donor ruling, then the permitted full-size made-up run; the owner\'s first-read ruling still to come (then fill_ruling44.py); first read NOT approved'
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1)
