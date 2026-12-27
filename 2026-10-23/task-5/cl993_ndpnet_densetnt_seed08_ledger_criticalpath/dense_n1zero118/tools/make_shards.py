"""CL1077: cut the 5,858-window table into contiguous shards of about equal draws, and the 95 positive-control windows in two.
Usage: python -B make_shards.py      writes shards/sNN.txt, shards/pc_a.txt, pc_b.txt and shards/SHARDS.json (refuses to overwrite)
Every window belongs to exactly one shard (windows without outside objects have 0 draws and still belong to one)."""
import hashlib, json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; T5 = CP.parent
TAB = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
raw = TAB.read_bytes(); assert hashlib.sha256(raw).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
rows = [json.loads(x) for x in raw.decode().splitlines()]
draws = {r['window_id']: (len(r['roster']) - 1) * len(r['outside']) for r in rows}
assert len(draws) == 5858 and sum(draws.values()) == 2996460
N = 12; total = 2996460; out, cur, acc = [], [], 0
for r in rows:
    cur.append(r['window_id']); acc += draws[r['window_id']]
    if len(out) < N - 1 and acc >= total * (len(out) + 1) / N:
        out.append(cur); cur = []
out.append(cur)
pc = (CP / 'dense_x118/code/first_hour_windows.txt').read_text().split(); assert len(pc) == 95
half, a, k = sum(draws[w] for w in pc) / 2, 0, 0
while a < half:
    a += draws[pc[k]]; k += 1
doc = dict(table_sha256=hashlib.sha256(raw).hexdigest(), shards=[], positive_control=[])
for group, lists in (('shards', [(f's{i:02d}', x) for i, x in enumerate(out)]), ('positive_control', [('pc_a', pc[:k]), ('pc_b', pc[k:])])):
    for name, wins in lists:
        b = ('\n'.join(wins) + '\n').encode(); (H / f'shards/{name}.txt').open('xb').write(b)
        doc[group].append(dict(name=name, windows=len(wins), draws=sum(draws[w] for w in wins), hours_at_85_87=round(sum(draws[w] for w in wins) / 85.87 / 3600, 2), sha256=hashlib.sha256(b).hexdigest()))
allw = [w for x in out for w in x]
assert len(allw) == len(set(allw)) == 5858 and set(allw) == set(draws) and sum(s['draws'] for s in doc['shards']) == total and len(out) == N
assert sum(s['draws'] for s in doc['positive_control']) == 53723
(H / 'shards/SHARDS.json').open('x', newline='\n').write(json.dumps(doc, indent=1) + '\n')
for g in ('shards', 'positive_control'):
    for s in doc[g]:
        print(s)
print('SHARDS_JSON', hashlib.sha256((H / 'shards/SHARDS.json').read_bytes()).hexdigest())
