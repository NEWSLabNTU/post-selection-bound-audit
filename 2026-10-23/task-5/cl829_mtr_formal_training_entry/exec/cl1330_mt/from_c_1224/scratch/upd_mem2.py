from pathlib import Path
p=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md');s=p.read_text(encoding='utf-8')
i=s.index('Code (tail08\\): 08B = ');j=s.index('**Why:** this seat works by slots')
s=s[:i]+'''Code (tail08\\), state 12-22 19:05: 08B = b08_r3 (listing e8598f46); O_CERT = ocert08_r4 (a72a3a26) / ocert07_r4 (10bacb5e), source ocert_src_r4; PC side = intake\\tickets.py, receive_tail.py, look08.py. All tested on the PC only. Steps for the day: tail08\\RUNBOOK_20261223.md. First readers' findings and fixes: review\\FINDINGS_ROUND1.md. All older b08*, ocert* folders are superseded, keep them.
Separate review session started 19:03 (local_06f755b8-8704-460d-96df-1f9ab79b567f); its report = review\\REVIEW_DIFFERENCE_20261222.md, digest goes into the 08B ticket.
Real stack sample + 08B walk under the interpreter of 139: kit walk139\\kit139_r2.tar, send139.py send r2 82cb4aed... 64e86353...; auto mode BLOCKED the send at 18:49, needs the owner's yes in chat; never work around it.
Local timer: look08.py sends the original hand-back command once on 12-23 09:55 (stem phaseC08_fin0955). Exit 0 -> terminal08\\owner08.py STEM SHA; stop mark -> b08_r3\\wire08b.py classify c1.
PC limits seen: 16 GB RAM, more than 3 synthetic hosts at once gives MemoryError; a test killed by `timeout` leaves folders that make the next run exit 47.

'''+s[j:]
p.write_bytes(s.encode())
m=p.with_name('MEMORY.md');t=m.read_text(encoding='utf-8');a='(b08_r2, ocert08_r3, ocert07_r3)';assert t.count(a)==1
m.write_bytes(t.replace(a,'(b08_r3, ocert08_r4, ocert07_r4; RUNBOOK_20261223.md)').encode());print('ok')
