from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_text('utf-8')
t += '''
## STATE 12-26 01:25 (CURRENT) — correction paper SIGNED 01:12, placed on 241; run before 06 reading the ledgers
- Signature record T5\\cl_mainline_mtr_sign_20261226\\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md ae781e4f… (13 sentences in force once the first-read ruling carries them). First-read ruling NOT given; it comes after the mainline has judged my delivery of the run before 06, and must hold: "MTR WOMD", the candidate's digest or file name (r4 73966b19), the time "YYYY-MM-DD HH:MM", a file name of letters/digits/._- unlike the other signed papers.
- 241 /home/thsxw/mtr_womd_first_read_run1/signed/ (0700) made 01:22, holds only the correction paper (b0fa36a3, 0600). Still to be put there with the ruling: REGISTRATION_SUPPLEMENT_…S7_20261222.md, SIGNATURE_RECORD_…20261223.md, SCIENCE_LOCK_RELEASE_…20261224.md, the ruling. No root/ yet, spare folder and code/ not placed.
- Sentence 1 in force: in the three label-free receipts of the NEW release, largest distance of the two fits > 1e-9 or of the two feature sets > 1e-12 -> do not start 06, report to 主线总表（二） first. Sentence 2: stop between scan and sealed main result -> nobody answers end. Sentence 12: 07/08 only after 06's gate and acceptance passed without accept, else report first.
- Run before 06: gate passed 00:25; label-free passes since 00:25:18 (pids 601878 601880 601887 601888 601890 601891), 20 MB/s each; pace 28 -> 40 at 01:07; read-ahead helper follow.py since 00:52 (tmux cl1346b03, ends by itself). Expected: passes 05:10, result 06:30-07:30 12-26. Looks at 03:07 and after 05:10.
'''
p.write_text(t, 'utf-8', newline='\n')
q = M / 'MEMORY.md'
s = q.read_text('utf-8')
a = 'CURRENT 12-26 00:10, read the LAST block'
assert s.count(a) == 1
s = s.replace(a, 'CURRENT 12-26 01:25, read the LAST block').replace('candidate r4 73966b19 made from the correction paper;', 'correction paper SIGNED 01:12 and placed on 241, candidate r4 73966b19;')
q.write_bytes(s.encode('utf-8'))
print('ok')
