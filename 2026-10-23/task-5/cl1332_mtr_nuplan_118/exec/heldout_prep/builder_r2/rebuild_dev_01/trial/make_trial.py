# -*- coding: utf-8 -*-
"""five made-up windows written the way both builders write them, to try check_rebuild.py on this machine"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
root = Path(sys.argv[1]); sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_rebuild import PRODUCER
for side in ('new', 'old'):
    rows = []
    for i in range(5):
        w = '%064x' % (i + 1); d = root / side / 'windows' / w; d.mkdir(parents=True)
        np.savez(d / 'history.npz', x=np.full(500, i, dtype=np.float32)); s = hashlib.sha256((d / 'history.npz').read_bytes()).hexdigest()
        t = json.dumps({'version': 'v', 'producer': PRODUCER[side], 'windows': [{'file': 'history.npz', 'sha256': s, 'meta': {'slot_ids': ['ego', 'a', 'b']}}]}, indent=1, sort_keys=True, ensure_ascii=False) + '\n'
        (d / 'INPUT.json').write_bytes(t.encode())
        r = dict(index=i, window_id=w, input_sha256=hashlib.sha256(t.encode()).hexdigest(), history_sha256=s, bytes=(d / 'history.npz').stat().st_size, all_equal=True, n_slots=32, n_candidates=2, seconds=i + (side == 'new'))
        r.update({'members_equal_reference': True} if side == 'new' else {'members_equal_cache': True, 'rows_equal_cache': {}}); rows.append(r)
    (root / side / 'WINDOWS.jsonl').write_bytes(''.join(json.dumps(r) + '\n' for r in rows).encode())
