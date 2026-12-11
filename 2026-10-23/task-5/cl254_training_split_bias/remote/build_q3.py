"""Builds the read-only root / checkpoint query for 243 or 139 (CL254 supplement 01, item 1).  No file is written remotely."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(os.path.dirname(HERE))
P2 = os.path.join(T5, 'cl128_seed2_launch_241', 'formal_241_corun', 'out', 'formal-s20261007-v1', 'job_payload.00000000_04_00.0.json')
roots = [{k: r[k] for k in ('root_id', 'artifact_sha256', 'h_count', 'file_list_sha256', 'key_pattern')}
         for r in json.load(open(P2, encoding='utf-8'))['roots']]
CK = {'20261006': ('epoch=100-b067089d59cd14d7d.ckpt', '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70'),
      '20261007': ('epoch=100-b32f9d9371c094e85.ckpt', 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'),
      '20261008': ('epoch=100-b64f61b32ff894cdf.ckpt', '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381')}
host, h5root, py, ckdirs, payload1 = sys.argv[1:6]
script = r'''date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
df -h __H5ROOT__ | tail -1
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 __PY__ -B - <<'PYX'
import glob, hashlib, json, os, pickle, re
ROOTS = json.loads(r"""__ROOTS__""")
CK = json.loads(r"""__CK__""")
H5ROOT = '__H5ROOT__'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()
import h5py
ok_all = True
for r in ROOTS:
    d = os.path.join(H5ROOT, r['root_id'])
    row = {'root_id': r['root_id'], 'dir': os.path.isdir(d)}
    if row['dir']:
        names = sorted(os.listdir(d))
        row['files'] = names
        fl = os.path.join(d, 'file_list.pkl')
        row['file_list_sha_ok'] = os.path.isfile(fl) and sha(fl) == r['file_list_sha256']
        if os.path.isfile(fl):
            with open(fl, 'rb') as f:
                L = pickle.load(f)
            keys = list(L.keys()) if isinstance(L, dict) else list(L)
            row['file_list_n'] = len(keys)
            pat = re.compile(r['key_pattern'])
            row['keys_match_pattern'] = all(pat.match(str(k)) for k in keys)
        h5 = os.path.join(d, '0.h5')
        if os.path.isfile(h5):
            row['h5_bytes'] = os.path.getsize(h5)
            with h5py.File(h5, 'r') as f:
                row['h5_groups'] = len(f)
        row['count_ok'] = row.get('file_list_n') == r['h_count'] and row.get('h5_groups') == r['h_count']
    good = bool(row['dir'] and row.get('file_list_sha_ok') and row.get('count_ok') and row.get('keys_match_pattern'))
    ok_all &= good
    print(('OK   ' if good else 'DIFF ') + json.dumps(row, sort_keys=True))
print('ALL 20 ROOTS CONSISTENT:', ok_all, '| sum h_count', sum(r['h_count'] for r in ROOTS))
for seed, (name, want) in sorted(CK.items()):
    found = []
    for cd in '__CKDIRS__'.split(':'):
        found += glob.glob(os.path.join(cd, '**', name), recursive=True)
    if not found:
        print('CKPT', seed, 'NOT FOUND')
    for p in sorted(set(found)):
        print('CKPT', seed, 'OK  ' if sha(p) == want else 'DIFF', p, os.path.getsize(p))
p1 = '__PAYLOAD1__'
if p1 and os.path.isfile(p1):
    d = json.load(open(p1))
    print('seed-1 payload', p1, sha(p1), 'schema', d.get('schema'), 'samples', d.get('samples'), 'host', d.get('host'))
    rr = d.get('roots') or []
    keys = ('root_id', 'artifact_sha256', 'h_count')
    print('seed-1 roots', len(rr), '| root_id/artifact_sha256/h_count identical to seed 2 item by item:',
          [tuple(x.get(k) for k in keys) for x in rr] == [tuple(x[k] for k in keys) for x in ROOTS],
          '| file_list_sha256 identical:', [x.get('file_list_sha256') for x in rr] == [x['file_list_sha256'] for x in ROOTS])
    print('seed-1 h5_dir[0]', rr[0].get('h5_dir') if rr else None)
    print('seed-1 payload keys', sorted(d.keys()))
else:
    print('seed-1 payload: not given / not found', p1)
PYX
date -Iseconds
'''
script = (script.replace('__ROOTS__', json.dumps(roots)).replace('__CK__', json.dumps(CK)).replace('__H5ROOT__', h5root)
          .replace('__PY__', py).replace('__CKDIRS__', ckdirs).replace('__PAYLOAD1__', payload1))
out = os.path.join(HERE, 's_q3_%s.sh' % host)
open(out, 'wb').write(script.encode('utf-8'))
print(out)
