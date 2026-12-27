from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_text('utf-8')
t += '''
## STATE 12-26 00:10 (CURRENT) — run before 06 STARTED 00:07:41 on 241
- 241 /mnt/evo/thsxw/cl1346_pre06_b01, tmux cl1346b01, run.sh pid 143300, design before06,across,.45,30,.1 (A = across, B = along the heading, 2nd of the order fixed beforehand; design 1 not qualified; along-axis designs failed). run.sh by itself: quick look of 4 truths -> gate54.py (STOPPED file if not as asked) -> make -> two `go` (prelabel, 20261006) -> read54.py -> READ.txt, NUMBERS.json, FINISHED.
- Coordinator's ruling (X\\records\\RULING_20261225_DISK.txt): start without waiting for a slot; ordinary disk priority (never idle class: 1.3 GB in 20 min); pace 28 MB/s, relax it myself (file `pace` in the folder) when it runs past my estimate, report afterwards; after the start report pid, start time, measured reading speed; touch nobody's process.
- Plan r2 26557dd4… (ACCEPTANCE_PLAN_PRE06_20261225_r2.md); review X\\records\\REVIEW_PRE06_1.json; test 23 cases X\\records\\TEST_READ54_1.txt; designs X\\records\\DESIGN_ORDER_2.txt. Null trial names: 1 of the first 7 has a W4 band below zero.
- The displacement sizes in the trial output (console of cl1346_pre06_a01) are readings of the response-table kind: only for 主线总表（二）, not in chat.
- Look script X\\site241\\b03_look.sh. Then ONE total delivery with candidate r4 + results.
'''
p.write_text(t, 'utf-8', newline='\n')
q = M / 'MEMORY.md'
s = q.read_text('utf-8')
a = 'CURRENT 12-25 22:18, read the LAST block'
assert s.count(a) == 1
s = s.replace(a, 'CURRENT 12-26 00:10, read the LAST block').replace('run before 06 (two made-up truths, folder first_read_pre06) in work on 241;', 'run before 06 (two made-up truths, folder first_read_pre06) STARTED 00:07 on 241 (cl1346_pre06_b01, self-running);')
q.write_bytes(s.encode('utf-8'))
print('ok')
