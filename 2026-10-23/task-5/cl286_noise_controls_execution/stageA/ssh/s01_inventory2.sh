nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL286 stage A s01: read-only inventory 2 (code, ckpt, unlock metadata, env). No truth, no scored CSV, no H5 open.
P=/home/thsxw/cl131; F6=$P/formal_s20261006; F7=$P/formal_s20261007; F8=$P/formal_s20261008
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
echo "== ckpt"; ls -la $F6/ckpt $F7/ckpt $F8/ckpt
nice -n 19 sha256sum $F6/ckpt/epoch=100-b067089d59cd14d7d.ckpt $F7/ckpt/epoch=100-b32f9d9371c094e85.ckpt $F8/ckpt/epoch=100-b64f61b32ff894cdf.ckpt
echo "== unlock"; for U in $F6/cl182/unlock_scoring.json $P/cl151_scoring/unlock_scoring.json $F8/cl167/unlock_scoring.json; do sha256sum $U; cat $U; echo; done
for R in $($PY -B -c "import json,sys;[print(json.load(open(p))['registration_path']) for p in sys.argv[1:]]" $F6/cl182/unlock_scoring.json $P/cl151_scoring/unlock_scoring.json $F8/cl167/unlock_scoring.json); do sha256sum $R; done
echo "== scorer/stat/desc"
sha256sum $P/cl151_scoring/cl100_f3_scorer/ego_scorer.py $P/cl151_scoring/cl100_f3_scorer/reference_predictors.py $P/cl152_desc/stat_inference.py $P/cl152_desc/inputs/development_v2_full_recordings.csv $P/cl152_desc/cl152_desc.py 2>&1
sha256sum $F6/cl182/cl167_wrap.py $F6/cl182/cl152_desc.py $F6/cl182/inputs/a3_783.csv $F6/cl182/stat_inference.py $F6/cl182/inputs/development_v2_full_recordings.csv $F6/cl182/cl100_f3_scorer/*.py 2>&1
ls $P/cl151_scoring $P/cl152_desc $F6/cl182 $F8/cl167 2>&1
echo "== wrappers"; ls $P/cl183_seed1 $P/cl168_cross_seed 2>&1 | head -60
find $P/cl183_seed1 $P/cl168_cross_seed -maxdepth 2 -name '*.py' -exec sha256sum {} \; 2>&1 | head -40
echo "== bound / unitraj"
for S in $F6 $F7 $F8; do sha256sum $S/code/bound_seed2.json 2>&1; done; cat $F6/code/bound_seed2.json; echo
for f in unitraj/models/autobot/autobot.py unitraj/models/base_model/base_model.py unitraj/datasets/common_utils.py unitraj/configs/config.yaml unitraj/configs/method/autobot.yaml; do sha256sum $UR/$f; done
echo "== env"; $PY -B -c "import sys,numpy,torch;print(sys.version);print('numpy',numpy.__version__);print('torch',torch.__version__,torch.version.cuda)" < /dev/null
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/
echo "== window/action counts from metadata"
cd $F7/code && PYTHONPATH=$F7/code nice -n 19 $PY -B - <<'PYE'
import json, collections
from cl131 import cache_build as CB, ledger as L
from cl131.common import sha256_json, load_json
P='/home/thsxw/cl131'; C=P+'/formal_s20261007/cache_v2'
ch, rows = CB.cache_index(C)
print('cache_header_sha256_json', sha256_json(ch), 'rows', len(rows))
st = collections.Counter(r['status'] for r in rows.values()); print('status', dict(st))
Ls=[]; ks=[]; n_act=0; nb=collections.Counter(); r128=0; v128=0
for wid in sorted(rows, key=lambda s: s.encode()):
    meta,_ = CB.load_window(C, dict(rows[wid], npz_file=None))
    if meta['status']!='cached': continue
    a = L.actions_for(meta); Lw=len(meta['cand_ids']); k=sum(1 for x in meta['slot_ids'] if x is not None)-1
    assert Lw==meta['L_w']
    Ls.append(Lw); ks.append(k); n_act+=len(a)
    r128 += -(-k*Lw//128); v128 += -(-len(a)//128)
print('windows', len(Ls), 'L0', sum(1 for x in Ls if x==0), 'sumL', sum(Ls), 'sumk', sum(ks), 'sumkL', sum(k*l for k,l in zip(ks,Ls)), 'actions', n_act)
print('Lmax', max(Ls), 'L>=32', sum(1 for x in Ls if x>=32), 'k_when_L>=1', collections.Counter(k for k,l in zip(ks,Ls) if l>=1))
print('r_128', r128, 'v_128', v128)
for s in ('formal_s20261006','formal_s20261007','formal_s20261008'):
    lr = L._ledger_rows(P+'/'+s+'/ledger'); print(s, 'ledger rows', len(lr), 'sum n_actions', sum(r['n_actions'] for r in lr.values()), 'same window set', set(lr)==set(w for w in rows if rows[w]['status']=='cached'))
PYE
echo === end
