"""Exchanges the one index line of this seat."""
from pathlib import Path
p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/MEMORY.md')
t = p.read_bytes().decode('utf-8')
rows = t.split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = '- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-24 14:55, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): WALK + EVIDENCE + judged OpenAI review DELIVERED (d4cfc16d), C-drive deletion done once 13:24 (never again), nothing runs; waits for rulings (S_donor column, converter look, tolerance); first read NOT approved'
p.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1)
