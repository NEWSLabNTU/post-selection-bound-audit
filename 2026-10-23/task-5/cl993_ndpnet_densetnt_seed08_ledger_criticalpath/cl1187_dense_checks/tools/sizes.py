import json, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; R = [json.loads(x) for x in (H.parent / 'cl1147_118_abd/data/windows.jsonl').read_text().splitlines()]; s = [(len(r['roster']) - 1, len(r['outside']), r['window_id']) for r in R]
print('n min', min(x[0] for x in s), 'L min', min(x[1] for x in s), 'L=0', sum(x[1] == 0 for x in s)); q = sum(n * L for n, L, _ in s); m = sum(1 + n + n * L for n, L, _ in s); print('nL', q, 'N2 rows', m, 'main', sum(1 + 2 * n + n * L for n, L, _ in s), 'P', 2 * q + m, 'T', 2 * q + 2 * m, 'U', 8 * q + 2 * 5858)
small = [w for n, L, w in sorted(s) if n >= 2 and 10 <= n * L <= 60][:8]; print('small', small); zero = [w for n, L, w in s if L == 0][:1]; print('zero', zero); (H / 'outputs/TEST_WINDOWS.json').open('x').write(json.dumps([small[:3] + zero, small[3:7]]))
