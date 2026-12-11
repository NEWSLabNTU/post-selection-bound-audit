nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
R=/mnt/evo/thsxw/womd_eval/formal_v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c3 $PY -I -B - <<'PY'
import hashlib, json, os, numpy as np
R='/mnt/evo/thsxw/womd_eval/formal_v1'
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda: f.read(1<<22), b''): h.update(b)
    return h.hexdigest()
w=R+'/cache/WINDOWS.jsonl'; print('WINDOWS', sha(w))
rows=[json.loads(l) for l in open(w,encoding='utf-8')]
print('rows', len(rows)); print('row0 keys', sorted(rows[0])); print('row0', json.dumps({k:rows[0][k] for k in rows[0] if k not in ('slot_ids','cand_ids')})[:900])
print('npz_file None count', sum(1 for r in rows if not r.get('npz_file')))
print('meta dirs', sorted({os.path.dirname(r['meta_file']) for r in rows})[:5], len({os.path.dirname(r['meta_file']) for r in rows}))
print('npz dirs', sorted({os.path.dirname(r['npz_file'] or '') for r in rows})[:5])
r=rows[0]; m=json.load(open(os.path.join(R,'cache',r['meta_file']),encoding='utf-8'))
print('meta keys', sorted(m)); print('meta sample', json.dumps({k:m[k] for k in m if k not in ('slot_ids','cand_ids')})[:900])
with np.load(os.path.join(R,'cache',r['npz_file']),allow_pickle=False) as z:
    print('npz members', [(k, z[k].dtype.str, z[k].shape) for k in z.files])
for s in (20261006,20261007):
    d=R+'/phase_b_r3/ledger_%d'%s
    print(s,'INDEX',sha(d+'/INDEX.json'),'HEADER',sha(d+'/HEADER.json'))
    H=json.load(open(d+'/HEADER.json',encoding='utf-8')); print('HEADER keys', sorted(H)); print(json.dumps(H)[:1500])
    I=json.load(open(d+'/INDEX.json',encoding='utf-8')); print('INDEX type', type(I).__name__, len(I)); print('INDEX[0]', json.dumps(I[0])[:500])
    print('files distinct', len({x['file'] for x in I}), 'dirs', sorted({os.path.dirname(x['file']) for x in I})[:3])
    with np.load(os.path.join(d,I[0]['file']),allow_pickle=False) as z:
        print('shard members', [(k, z[k].dtype.str, z[k].shape) for k in z.files])
PY
for d in /home/thsxw/cl131/formal_s20261007/code/cl131 /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162; do echo "== $d"; ls -la $d | head -30; done
sha256sum /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/*.py
$PY -I -B -c "
import hashlib,os
here='/home/thsxw/cl131/formal_s20261007/code/cl131'; h=hashlib.sha256()
for name in sorted(os.listdir(here)):
    if name.endswith('.py'):
        h.update(name.encode()+b'\0'+hashlib.sha256(open(os.path.join(here,name),'rb').read()).digest())
print('tools aggregate', h.hexdigest())"
sha256sum /home/thsxw/cl131/formal_s20261007/code/cl131/*.py
date -Ins
