"""CL1187 section 2 item 2: the 5,858 windows in N shards of about equal work, greedy by input count, largest shard first. Usage: make_lists.py <windows.jsonl> <N> <new folder>. Deterministic; every window in exactly one shard."""
import hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(raw).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
N, out = int(sys.argv[2]), Path(sys.argv[3]); rows = [json.loads(x) for x in raw.decode().splitlines()]; w = {r['window_id']: 20 + (len(r['roster']) - 1) * len(r['outside']) for r in rows}; pos = {r['window_id']: i for i, r in enumerate(rows)}; assert len(w) == 5858
load, sets = [0] * N, [[] for _ in range(N)]
for k in sorted(w, key=lambda k: (-w[k], pos[k])): i = min(range(N), key=lambda i: (load[i], i)); load[i] += w[k]; sets[i].append(k)
out.mkdir(); lines = []
for i, s in enumerate(sets):
    s.sort(key=lambda k: (w[k] < 100, pos[k])); b = ('\n'.join(s) + '\n').encode(); (out / f'c{i:03d}.txt').open('xb').write(b); lines.append(f'{hashlib.sha256(b).hexdigest()}  c{i:03d}.txt {len(s)} {load[i]}')
assert sorted(k for s in sets for k in s) == sorted(w); (out / 'LIST').open('x', newline='\n').write('\n'.join(lines) + '\n'); print('SHARDS', N, 'windows', min(map(len, sets)), max(map(len, sets)), 'work', min(load), max(load), 'LIST', hashlib.sha256((out / 'LIST').read_bytes()).hexdigest())
