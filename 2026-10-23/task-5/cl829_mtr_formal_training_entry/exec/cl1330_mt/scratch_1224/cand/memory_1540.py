"""The state of this seat on 12-25 afternoon, while the round for the joint change and the two retained records goes: one block in the topic file, one line in the index."""
import time
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
now = time.strftime('%m-%d %H:%M')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-25 13:25 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-25 13:25 PC (history)').rstrip('\n') + '''

## STATE %s PC (CURRENT) — request D: joint change + two retained records, second PC round and review running, NOT delivered
- Words: W\\records\\RULING_20261225_JOINT_AND_TWO.txt (mainline note f00ae4eb, owner agreed) and RULING_20261225_WF_READ_THROUGH.txt. W = M\\first_read_two_kept (new working folder; V stays unchanged).
- Program: 81 files, list digest e0324132 (after the first review); new kept43.py (F_gain, F_pick); changed staged_r11, store41, seed41, joint41, check_records42, SHAPES42. fit29 untouched. The three records F_decision, F_gain, F_pick refuse nothing.
- Round tk2 = scratch_1224\\logs\\tk2-*.log, table with W\\records\\round_table_r2.py; plan ACCEPTANCE_PLAN_r9.md, digests in W\\records\\PLAN_DIGEST_r9.txt. After it: tk\\mutants.py, pack_r7.py + W\\site241\\z01_start.part -> /mnt/evo/thsxw/cl1344_60_b15 (60 windows, then the full size with V's made-up set), look with z02_look.sh.
- Watch page r3 is made by N\\tk\\watch_r3.py (body N\\cand\\watch_r3_body.md); delivery body N\\cand\\body_two_kept.md with @@places@@ to fill; candidate with W\\make_candidate45.py, code folder /home/thsxw/mtr_womd_first_read_5/code.
- Wayformer: its three seeds read scenes and annotations through (统筹); read line by line, B-01, B-07 (annotations), B-08 of the stop table are thereby shown; no isolation of the annotations needed.
- 统筹 wants the new list digest and the earliest start of the first read as soon as they are known. First read NOT approved.
''' % now
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = ('- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT %s, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): '
               'joint change + two retained records (folder first_read_two_kept) in tests, one delivery outstanding; then the model response table; start 06 alone, never `all`; first read NOT approved' % now)
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1, now)
