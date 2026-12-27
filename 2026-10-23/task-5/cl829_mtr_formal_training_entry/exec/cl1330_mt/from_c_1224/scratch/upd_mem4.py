from pathlib import Path
p=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md');s=p.read_text(encoding='utf-8')
i=s.index('Separate review session started 19:03');j=s.index('Real stack sample + 08B walk on 139')
s=s[:i]+'''Separate review session (local_06f755b8-8704-460d-96df-1f9ab79b567f) DONE 19:16: PASS for 08B, 08 and 07, no MUST, no SHOULD, 7 NOTE; review\\REVIEW_DIFFERENCE_20261222.md ec24087a... (goes into the 08B ticket). Its notes changed no byte; the steps with exact commands are in RUNBOOK_20261223_r2.md (supersedes RUNBOOK_20261223.md). Nothing is left to do before the 09:55 look.
'''+s[j:]
assert s.count('Steps for the day: tail08\\RUNBOOK_20261223.md')==1;s=s.replace('Steps for the day: tail08\\RUNBOOK_20261223.md','Steps for the day: tail08\\RUNBOOK_20261223_r2.md')
p.write_bytes(s.encode())
m=p.with_name('MEMORY.md');t=m.read_text(encoding='utf-8');a='RUNBOOK_20261223.md) tested on the PC only;';assert t.count(a)==1
m.write_bytes(t.replace(a,'RUNBOOK_20261223_r2.md), reviewed PASS and 08B walked on 139;').encode());print('ok')
