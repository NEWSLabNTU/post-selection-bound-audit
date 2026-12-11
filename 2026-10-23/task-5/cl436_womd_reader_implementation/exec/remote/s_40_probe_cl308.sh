nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
W=/home/thsxw/cl131/cl308_womd_noise_w1/work
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== gates"; ls -la $W/gates 2>&1 | head -60
echo "== data tree (depth 3)"; find $W/data -maxdepth 3 -type d 2>/dev/null | sort | head -40
for p in $(find $W/data -maxdepth 3 -mindepth 3 -type d 2>/dev/null | sort | head -2); do echo "== part $p"; ls $p | head -8; ls $p | wc -l; done
echo "== formal_v1 top"; ls /mnt/evo/thsxw/womd_eval/formal_v1/
echo "== phase_b_r3 top"; ls /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/
echo "== phase_b_s3 top"; ls /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/
nice -n 19 ionice -c2 -n7 $PY -B - <<'PYEOF'
import json, os, glob
W = '/home/thsxw/cl131/cl308_womd_noise_w1/work'
def struct(v, d=0):
    if isinstance(v, dict):
        return {k: struct(x, d + 1) for k, x in list(v.items())[:40]} if d < 2 else '{%d keys}' % len(v)
    if isinstance(v, list):
        return 'list[%d]' % len(v)
    return type(v).__name__
def first_line(p):
    with open(p, encoding='utf-8') as f:
        return json.loads(f.readline())
p = os.path.join(W, 'gates', 'IDENTITY_MAP.jsonl')
if os.path.exists(p):
    print('IDENTITY_MAP first-line keys', struct(first_line(p)))
for p in sorted(glob.glob(os.path.join(W, 'gates', 'SEED_SEAL_*.json'))):
    s = json.load(open(p, encoding='utf-8')); print('SEAL', os.path.basename(p), struct(s), 'passed=', s.get('passed'))
for p in sorted(glob.glob(os.path.join(W, 'gates', 'SEED_MANIFEST_*.jsonl')))[:1]:
    with open(p, encoding='utf-8') as f:
        for _ in range(2): print('MANIFEST line', struct(json.loads(f.readline())))
for p in sorted(glob.glob(os.path.join(W, 'gates', '*.json'))):
    if 'SEED_SEAL' in p: continue
    try:
        s = json.load(open(p, encoding='utf-8'))
    except Exception as e:
        print('GATEFILE', os.path.basename(p), 'unreadable', type(e).__name__); continue
    keys = sorted(s) if isinstance(s, dict) else type(s).__name__
    print('GATEFILE', os.path.basename(p), 'keys', keys if isinstance(keys, str) else keys[:25],
          'passed=', s.get('passed') if isinstance(s, dict) else None, 'status=', s.get('status') if isinstance(s, dict) else None)
parts = sorted(glob.glob(os.path.join(W, 'data', '*', '*', 'a*')))
print('partitions found', len(parts))
for d in parts[:1] + [x for x in parts if '/N2/' in x][:1]:
    ip = os.path.join(d, 'INDEX.jsonl')
    if os.path.exists(ip):
        print('INDEX', d.replace(W, ''), 'first-line keys', struct(first_line(ip)))
    hp = os.path.join(d, 'HEADER.json')
    if os.path.exists(hp):
        print('HEADER', d.replace(W, ''), struct(json.load(open(hp, encoding='utf-8'))))
for p in ('/mnt/evo/thsxw/womd_eval/formal_v1/INPUT_SUMMARY.json', '/mnt/evo/thsxw/womd_eval/formal_v1/CONVERSION_SUMMARY.json'):
    if os.path.exists(p):
        print('SUMMARY', os.path.basename(p), struct(json.load(open(p, encoding='utf-8'))))
PYEOF
