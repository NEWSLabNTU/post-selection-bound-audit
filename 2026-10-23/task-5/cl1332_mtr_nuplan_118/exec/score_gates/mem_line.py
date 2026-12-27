from pathlib import Path
p = Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\MEMORY.md')
s = p.read_text(encoding='utf-8').split('\n')
hit = [i for i, x in enumerate(s) if '(cl1332-mtr-nuplan-118-s07-ledgers.md)' in x]
assert len(hit) == 1, hit
s[hit[0]] = '- [CL1332 MTR nuPlan on 118](cl1332-mtr-nuplan-118-s07-ledgers.md) — CURRENT 12-25 16:46, read the LAST block: held-out walk d39c6ebd gated; dev-scoring application for 06/07 unfinished; label-free runs and the 08 checks still running on 118; old application: [history](k7-s07-cause-application-118.md)'
p.write_text('\n'.join(s), encoding='utf-8')
print('ok')
