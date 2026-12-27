"""Windows of the 95 without any N1 key, and the numbers of the two start-check windows."""
import json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; R = {r['window_id']: r for r in map(json.loads, (H / 'data/windows.jsonl').read_text().splitlines())}
for f in ('smoke_windows', 'first_hour_windows'):
    w = (H / f'lists/{f}.txt').read_text().split(); n = {x: (len(R[x]['roster']) - 1) * len(R[x]['outside']) for x in w}; print(f, 'without N1 keys', [x for x in w if not n[x]], 'first five', [(x, n[x]) for x in w[:5]])
