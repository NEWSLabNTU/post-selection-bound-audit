from pathlib import Path
p = Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\MEMORY.md')
s = p.read_text(encoding='utf-8')
L = s.split('\n')
i = [k for k, x in enumerate(L) if 'cl1332-mtr-nuplan-118-s07-ledgers.md' in x]
assert len(i) == 1, i
L[i[0]] = '- [CL1332 MTR nuPlan on 118: 07 ledgers accepted, cause run supp 01](cl1332-mtr-nuplan-118-s07-ledgers.md) — CURRENT 12-24 07:24: cause runs of 07 and 06 started 07:23, run by themselves, never start again; then ONE report and the 08 kit; read the LAST block; the old application is [history](k7-s07-cause-application-118.md)'
p.write_bytes('\n'.join(L).encode('utf-8'))
print(L[i[0]])
