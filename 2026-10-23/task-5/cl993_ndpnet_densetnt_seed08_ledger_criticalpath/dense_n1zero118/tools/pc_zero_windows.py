"""Which of the 95 positive-control windows have no N1 draws by the window table. Usage: python -B pc_zero_windows.py [<file with the windows of the 12-11 rows>]"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]
T = H.parents[1] / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
d = {r['window_id']: (len(r['roster']) - 1) * len(r['outside']) for r in map(json.loads, T.read_text().splitlines())}
pc = (H / 'shards/pc_a.txt').read_text().split() + (H / 'shards/pc_b.txt').read_text().split()
zero = {w for w in pc if d[w] == 0}; print('windows', len(pc), 'with draws', len(pc) - len(zero), 'without draws', len(zero))
if len(sys.argv) > 1:
    import re
    old = set(re.findall(r'^WINDOW (\S+)$', Path(sys.argv[1]).read_text(encoding='utf-8'), re.M))
    print('12-11 rows: windows', len(old), 'in the list but without rows', len(set(pc) - old), 'those are exactly the windows without draws', set(pc) - old == zero, 'rows of windows outside the list', len(old - set(pc)))
