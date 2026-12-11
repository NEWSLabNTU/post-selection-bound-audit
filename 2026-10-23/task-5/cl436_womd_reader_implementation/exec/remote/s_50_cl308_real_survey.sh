nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
W=/home/thsxw/cl131/cl308_womd_noise_w1/work
echo "== work"; ls $W; echo "== gates"; ls -la $W/gates | head -40
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader/tmp && nice -n 19 ionice -c2 -n7 $PY -I - <<'EOF'
import json, os, hashlib
W = '/home/thsxw/cl131/cl308_womd_noise_w1/work'
G = W + '/gates'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def j(p): return json.load(open(p, encoding='utf-8'))
def shape(x, d=0):
    if isinstance(x, dict):
        return {k: (shape(v, d + 1) if d < 2 else type(v).__name__) for k, v in list(x.items())[:40]}
    if isinstance(x, list):
        return ['list', len(x), shape(x[0], d + 1) if x and d < 2 else None]
    if isinstance(x, str):
        return x[:80]
    return x
gc = j(G + '/GUARD_CHANGE_RECORD.json')
print('GUARD keys', sorted(gc.keys()))
print('GUARD shape', json.dumps(shape(gc), default=str)[:3000])
pin = j(G + '/CODE_PIN.json')
print('PIN keys', sorted(pin.keys()))
print('PIN producer_files', json.dumps(pin.get('producer_files'))[:1500])
print('PIN gate_receipts', json.dumps(pin.get('gate_receipts')))
for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_20261006', 'V_20261006', 'R_20261007', 'V_20261007'):
    p = G + '/GATE_%s.json' % n
    if not os.path.exists(p):
        print(n, 'absent'); continue
    g = j(p)
    cs = (g.get('bindings') or {}).get('code_sha256') or {}
    diff = {f: (cs.get(f, 'ABSENT')[:12], d[:12]) for f, d in pin['producer_files'].items() if cs.get(f) != d}
    print(n, 'sha', sha(p)[:12], 'pin lists', (pin.get('gate_receipts') or {}).get(n, 'NA')[:12] if (pin.get('gate_receipts') or {}).get(n) else None,
          'keys', sorted(g.keys())[:30], 'binding keys', sorted((g.get('bindings') or {}).keys()), 'code diffs vs pin', diff)
s = j(G + '/SEED_SEAL_20261006.json')
print('SEAL keys', sorted(s.keys()))
print('SEAL shape', json.dumps(shape({k: v for k, v in s.items() if k != 'fail_samples'}), default=str)[:2500])
im = G + '/IDENTITY_MAP.jsonl'
with open(im, encoding='utf-8') as f:
    first = json.loads(f.readline())
print('IMAP sha', sha(im)[:12], 'keys', sorted(first.keys()), 'formal_shards keys', sorted((first.get('formal_shards') or {}).keys()))
mp = s.get('manifest')
print('manifest path', mp)
with open(mp, encoding='utf-8') as f:
    lines = [json.loads(x) for x in f]
print('manifest lines', len(lines), 'kinds', sorted({l['kind'] for l in lines}), 'first meta', json.dumps(lines[0])[:400])
sh = [l for l in lines if l['kind'] == 'shard'][:1]
print('first shard line', json.dumps(sh[0])[:400] if sh else None)
print('total bytes GB', sum(l['bytes'] for l in lines) / 1e9)
EOF
echo "== data dirs"; ls -d $W/data/* 2>/dev/null | head; ls $W/data/20261006 2>/dev/null | head
echo "== logs with 'is blocked'"; grep -rl "is blocked" $W/logs $W/status 2>/dev/null | head; grep -rc "is blocked" $W/logs 2>/dev/null | grep -v ':0' | head
echo "== log dir"; ls $W/logs 2>/dev/null | head -40
