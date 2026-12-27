"""CL1187 section 2 item 6: cuts the 5,858-window table into 96 contiguous shards of about equal forwards for the four positive arms (N1 0.1, N1b 0.1: n*L each; N2 0.01, N2 0.1: 1 + n + n*L each). Writes shards/tNN.txt and shards/LISTS.json; refuses to overwrite."""
import hashlib, json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]; TAB = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
raw = TAB.read_bytes(); assert hashlib.sha256(raw).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'; rows = [json.loads(x) for x in raw.decode().splitlines()]
nl = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in rows}; f = {w: 2 * n * L + 2 * (1 + n + n * L) for w, (n, L) in nl.items()}; total = sum(f.values()); assert (len(f), total) == (5858, 2 * 2996460 + 2 * 3150786), (len(f), total)
N, out, cur, acc = 96, [], [], 0
for r in rows:
    cur.append(r['window_id']); acc += f[r['window_id']]
    if len(out) < N - 1 and acc >= total * (len(out) + 1) / N: out.append(cur); cur = []
out.append(cur); assert len(out) == N and [w for x in out for w in x] == [r['window_id'] for r in rows]
doc = dict(table_sha256=hashlib.sha256(raw).hexdigest(), forwards_per_seed=total, shards=[])
for i, x in enumerate(out): b = ('\n'.join(x) + '\n').encode(); (H / f'shards/t{i:02d}.txt').open('xb').write(b); doc['shards'].append(dict(name=f't{i:02d}', windows=len(x), forwards=sum(f[w] for w in x), sha256=hashlib.sha256(b).hexdigest()))
(H / 'shards/LISTS.json').open('x', newline='\n').write(json.dumps(doc, indent=1) + '\n'); v = [s['forwards'] for s in doc['shards']]; print(N, 'shards', total, 'forwards a seed, smallest and largest shard', min(v), max(v), 'windows', min(len(x) for x in out), max(len(x) for x in out))
