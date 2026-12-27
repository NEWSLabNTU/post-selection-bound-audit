"""Bytes of the four positive arms per seed with the landed displacement as float32 and as float64, from the window table (payload bytes of the blobs; SQLite adds a few per cent)."""
import json
from pathlib import Path
T = Path(__file__).resolve().parents[3] / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'; nl = [(len(r['roster']) - 1, len(r['outside'])) for r in map(json.loads, T.read_text().splitlines())]
rows = 2 * sum(n * L for n, L in nl) + 2 * sum(1 + n + n * L for n, L in nl); objs = sum(n * L for n, L in nl) + sum(n * n * L for n, L in nl) + 2 * sum(n + L for n, L in nl)
for b, k in ((4, 'float32'), (8, 'float64')): print(k, 'rows_GB %.2f landed_GB %.2f total_GB %.2f per_shard_of_48_GB %.2f' % (rows * 2928 / 1e9, objs * (42 * b + 8) / 1e9, (rows * 2928 + objs * (42 * b + 8)) / 1e9, (rows * 2928 + objs * (42 * b + 8)) / 48e9))
print('moved objects over all records', objs)
