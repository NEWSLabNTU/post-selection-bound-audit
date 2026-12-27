"""Two windows for the CPU run of the dry run: the first window without outside objects and the window with the fewest draws above 0. Writes shards/cpu_two.txt."""
import json
from pathlib import Path
H = Path(__file__).resolve().parents[1]
T = H.parents[1] / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
rows = [json.loads(x) for x in T.read_text().splitlines()]
d = [((len(r['roster']) - 1) * len(r['outside']), r['window_id']) for r in rows]
a = next(w for n, w in d if n == 0); b = min(x for x in d if x[0] > 0)
(H / 'shards/cpu_two.txt').open('xb').write(f'{a}\n{b[1]}\n'.encode()); print(a, b)
