nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261008; S2=/home/thsxw/cl131/formal_s20261007; CACHE=$S2/cache_v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $C/out/s5_ledger.rc
for r in 1 2; do echo "== run$r"; grep -E "Elapsed|Maximum resident|Exit status" $C/out/s5_ledger_run$r.time; grep '^{' $C/out/s5_ledger_run$r.log | cut -c1-800; grep -c "actions=" $C/out/s5_ledger_run$r.log; grep -i -E "traceback|error" $C/out/s5_ledger_run$r.log | grep -v UserWarning | head -3; done
grep -q "run2 rc=0" $C/out/s5_ledger.rc || { echo "STOP: ledger not finished/ok"; exit 6; }
cat $C/ledger/HEADER.json; echo
du -sb $C/ledger; df -B1 /home
cd $C/ledger && sha256sum w/*.npz > $C/out/s5_ledger_shard_sha.txt; wc -l < $C/out/s5_ledger_shard_sha.txt
sha256sum $C/ledger/HEADER.json $C/ledger/LEDGER.jsonl $C/out/s5_ledger_shard_sha.txt
cd $C/code
env PYTHONPATH=$C/code $PY -B - <<'PY' > $C/out/s5_accept.json
import json, os, numpy as np
from cl131 import cache_build as CB
from cl131.common import read_jsonl, load_json, sha256_file, sha256_json
C='/home/thsxw/cl131/formal_s20261008'; S2='/home/thsxw/cl131/formal_s20261007'; CACHE=S2+'/cache_v2'
res={}
ch, crows = CB.cache_index(CACHE)
L3=os.path.join(C,'ledger'); L2=os.path.join(S2,'ledger')
h3=load_json(L3+'/HEADER.json'); h2=load_json(L2+'/HEADER.json')
res['cache_header_sha256_match']= h3['cache_header_sha256']==sha256_json(ch)==h2['cache_header_sha256']
res['header_tools']=h3['tools_sha256']; res['header_ckpt']=h3['model'].get('checkpoint_sha256')
rows3=list(read_jsonl(L3+'/LEDGER.jsonl')); rows2={r['window_id']:r for r in read_jsonl(L2+'/LEDGER.jsonl')}
res['ledger_rows']=len(rows3); res['distinct_windows']=len({r['window_id'] for r in rows3})
res['total_actions']=sum(r['n_actions'] for r in rows3)
shard={}
for l in open(C+'/out/s5_ledger_shard_sha.txt'):
    s,p=l.split(); shard[p]=s
bad_formula=[]; bad_shard=[]; bad_cache=[]; id_diff=[]; s2_shard_bad=[]; n_cmp=0
def ident(path, want_sha):
    if sha256_file(path)!=want_sha: return None
    with np.load(path, allow_pickle=False) as z:
        side=json.loads(bytes(z['side_json']).decode('utf-8'))
        a,o,i=z['a_type'],z['o_slot'],z['i_index']   # identity arrays only; traj/probs are never accessed
        t=[(side['window_id'],int(a[j]),int(o[j]),side['slot_ids'][int(o[j])] if int(o[j])>=0 else None,
            side['cand_ids'][int(i[j])] if int(i[j])>=0 else None) for j in range(len(a))]
    return t
for r in rows3:
    w=r['window_id']; meta,_=CB.load_window(CACHE, dict(crows[w], npz_file=None))
    if r['n_actions']!=1+meta['n_occ']+14*meta['L_w']: bad_formula.append(w)
    if shard.get(r['file'])!=r['sha256']: bad_shard.append(w)
    if r['cache_npz_sha256']!=crows[w]['npz_sha256']: bad_cache.append(w)
    t3=ident(os.path.join(L3,r['file']), r['sha256'])
    r2=rows2.get(w)
    t2=ident(os.path.join(L2,r2['file']), r2['sha256']) if r2 else None
    if t2 is None: s2_shard_bad.append(w); continue
    n_cmp+=1
    if t3!=t2: id_diff.append(w)
res.update(formula_mismatch=len(bad_formula), shard_sha_mismatch=len(bad_shard), cache_sha_mismatch=len(bad_cache),
           identity_windows_compared=n_cmp, identity_diff=len(id_diff), identity_diff_first=id_diff[:5],
           seed2_shard_missing_or_bad=len(s2_shard_bad), cache_windows=len(crows), seed2_rows=len(rows2))
print(json.dumps(res, indent=1))
PY
echo "py_rc=$?"; cat $C/out/s5_accept.json; sha256sum $C/out/s5_accept.json
date -Iseconds
echo === end
