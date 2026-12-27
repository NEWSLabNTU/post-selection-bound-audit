from pathlib import Path
import re
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_text('utf-8').rstrip('\n')
assert 'c29eb015' not in t
t += '''

## STATE 12-23 03:48 (LAST block, read this one)
- MERGED DELIVERY DONE 03:48, gate PASS (77 claims, 0 flags), sent to the owner: F\\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md, SHA-256 c29eb015691ecc895b04f9071c621608d54b126037b8eb63ad0b5b35b1807fca. Never rewrite it; a change = new file _r2 with a supersedes line. Awaits acceptance.
- It asks the mainline table to rebind on the registration page: C45 projection33 -> projection39.py (416ae808), C70 endpoint34 -> endpoint40.py (9d1a7dc5); and to say in B3 that the pooled point is dropped too when the window lists differ.
- A seed refused by the usability gate has no flags and no per-arm gains, so no joint-action table for it, also not after the read (stated in the delivery).
- Not written yet: parent process, private store, release check for the real read (three new members, five new records). Nobody has ordered them.
- C-side other descriptive arms and item 12a on C: write no program, wait for the owner (registration page part C).
- NEXT: 12-23 09:55 single look at 08 C runs by itself (task bhym01qkf, look08.py phaseC08_fin0955; do not start a second one); then tail08\\RUNBOOK_20261223_r2.md: receipt of 08 C, 08B only for the ruled case, one O_CERT each for 08 and 07.
'''
p.write_text(t, 'utf-8', newline='\n')
q = M / 'MEMORY.md'
u = q.read_text('utf-8')
i = [k for k, x in enumerate(u.split('\n')) if 'mtr-womd-codex-seat-takeover-20261222.md' in x]
assert len(i) == 1, i
rows = u.split('\n')
rows[i[0]] = '- [MTR WOMD executor seat, back from Codex 12-22 17:07](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT, read the LAST block: merged first-read delivery (SUPP02+REPLY03+SUPP04+05+06) DONE 12-23 03:48, c29eb015, awaits acceptance; owner ruled 08B + one new O_CERT number each for 08 and 07 (tail08, RUNBOOK_20261223_r2.md, ready); 08 C ends 12-23 ~09:45, one look at 09:55, receipt is ours; science lock stays'
q.write_text('\n'.join(rows), 'utf-8', newline='\n')
print(rows[i[0]][:200])
