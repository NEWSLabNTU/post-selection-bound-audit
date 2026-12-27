nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
date -Is
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=/home/thsxw/womd_recv_v1/reader_check/cl1257_main
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
base=/home/thsxw/womd_recv_v1
hist=/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl
cd "$d"
test "$(cat pre.exit)" = 0
grep -Fx PASS_INVENTORY pre.log
df -B1 "$d"
set -C
test ! -e primitives.py
cat > primitives.py <<'PY'
"""Shared R9 input primitives. Verbatim CL1084 ledger.py and reader_r2.py blocks."""
import json,math
from pathlib import Path
from types import SimpleNamespace
from dataclasses import dataclass
import numpy as np
import hashlib
common=SimpleNamespace(SEEDS=(20261006,20261007,20261008))
K=31

def need(condition, reason):
    if not condition:
        raise ValueError(reason)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for b in iter(lambda:stream.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def roster(native, cache):
    with cache.open(encoding="utf8") as f:
        c = [json.loads(x) for x in f]
    by = {m["window_id"]:m for m in c}
    with native.open(encoding="utf8") as f:
        a = [json.loads(x) for x in f]
    need(len(by)==len(c)==len(a)==len(set(x["window_id"] for x in a))>0, "coverage")
    out = {}
    for row in a:
        w = row["window_id"]
        m = by[w]
        need(row["scenario_id"]==m["scenario_id"]==w and m["status"]=="cached", "cache join")
        slots, outside = row["roster"],row["outside"]
        n,L = len(slots)-1,len(outside)
        need(K==31 and 0<=n<=K and (not L or n==K) and row["actions"]==1+2*n+K*L, "K31")
        need(row["sdc_id"]==slots[0] and row["anchor"]==20 and len(set(slots+outside))==1+n+L
             and all(type(i) is int for i in slots+outside), "physical identity")
        need(len(row["pose"])==3 and np.isfinite(row["pose"]).all(), "pose")
        idx = m["superset_index"]
        need(type(idx) is int and idx>=0, "index")
        out[w]=dict(id=w,index_number=idx,slots=slots,outside=outside,origin=row["pose"][:2],
                    heading=row["pose"][2],actions=row["actions"])
    need(len(set(x["index_number"] for x in out.values()))==len(out), "duplicate index")
    for u,w in enumerate(sorted(out,key=lambda x:x.encode())):
        out[w]["lexical"]=u
    return out


def physical(r):
    slots, outside = r["slots"],r["outside"]
    yield ("S0",-1,-1),"S0",slots,None,None
    for kind in ("D","R","O"):
        for i in range(1,len(slots)):
            prefix=slots[:i]+slots[i+1:]
            if kind=="R":
                for j,actor in enumerate(outside):
                    yield (kind,i,j),f"R:{i}:{j}",prefix+[actor],slots[i],actor
            elif kind=="D":
                yield (kind,i,-1),f"D:{i}",prefix,slots[i],None
            else:
                yield (kind,i,-1),f"O:{i}",prefix+[slots[i]],slots[i],slots[i]


@dataclass(frozen=True)
class Model:
    slots: int
    adapter: str
    modes: int
    site: str
    features: tuple
    order: bool
    seeds: tuple = common.SEEDS

MODELS = {"DenseTNT": Model(31,"sqlite",6,"S6",("geometry","log"),True),
          "NDPNet": Model(31,"sqlite",6,"S5",("geometry","sigmoid"),True)}

def require(valid, reason):
    if not valid:
        raise ValueError(reason)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def menu(slots, outside, model):
    n = len(slots) - 1
    require(0 <= n <= model.slots and (not outside or n == model.slots), "occupancy")
    ids = slots + outside
    require(len(set(ids)) == len(ids) and None not in ids, "duplicate actor")
    yield "S0", -1, -1
    for i in range(1, n + 1):
        yield "D", i, -1
    for i in range(1, n + 1):
        for j in range(len(outside)):
            yield "R", i, j
    if model.order:
        for i in range(1, n + 1):
            yield "O", i, -1



def features(meta, paths, scores, view):
    k = int(scores.argmax())
    geom = np.r_[paths[k, [9, 19, 29]].ravel(), paths[:, 29].std(axis=0)]
    if view != "geometry":
        weights = scores.copy()
        if view == "log":
            weights = np.exp(weights - weights.max())
        require(weights.min() >= 0 and weights.sum() > 0, "bad weights")
        if view == "prob":
            require(abs(weights.sum() - 1) <= 1e-6, "probability sum")
        else:
            weights /= weights.sum()
        geom = np.r_[weights, weights[k] - np.sort(weights)[-2], geom]
    length = len(meta["outside"])
    require(len(meta["context"]) == 18, "context width")
    return np.r_[meta["context"], (len(meta["slots"])-1 + length)/100, length/100, meta["speed"], geom]


@dataclass(frozen=True)
class Inputs:
    roster: list
    predictions: object
    train: object
    checkpoint: str


def finite(value, shape):
    a = np.array(value, dtype=float, copy=True)
    require(a.shape == shape and np.isfinite(a).all(), "nonfinite or shape")
    return a


def prepare_scene(meta, rows, model):
    expected = list(menu(meta["slots"], meta["outside"], model))
    angle = meta["heading"] if model.adapter == "sqlite" else 0.
    c, s = math.cos(angle), math.sin(angle)
    rot = np.array([[c, -s], [s, c]])
    origin = meta["origin"] if model.adapter == "sqlite" else np.zeros(2)
    checked = []
    for pos, (key, xy, scores, top) in enumerate(rows):
        require(pos < len(expected) and key == expected[pos], "menu identity")
        xy = finite(xy, (model.modes, 30, 2))
        scores = finite(scores, (model.modes,))
        require(isinstance(top, (int, np.integer)) and not isinstance(top, bool)
                and top == int(scores.argmax()), "top1")
        if model.adapter == "wf":
            require(scores.min() >= 0 and abs(scores.sum()-1) <= 1e-6, "probability sum")
        if "sigmoid" in model.features:
            require(scores.min() >= 0 and scores.max() <= 1 and scores.sum() > 0, "sigmoid")
        if pos == 0:
            native = (xy - origin) @ rot
            X = {v: finite(features(meta, native, scores, v), (29 if v == "geometry" else 36,))
                 for v in model.features}
        checked.append((key, xy, scores, int(top)))
    require(len(checked) == len(expected), "incomplete menu")
    return checked, origin, rot, native, X




def fold(key):
    return int(sha(("womd-fold-v1|"+key).encode()),16)%5
PY
test ! -e r9_input.py
cat > r9_input.py <<'PY'
"""CL1257 R9 entry shared by PC and 241. No label provider or score function."""
from pathlib import Path
import json, sys, time, math, hashlib
import numpy as np
import primitives as r
from primitives import need, sha, encode
from hashlib import sha256

ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)
SEEDS=r.common.SEEDS
BASE=Path('/home/thsxw/womd_recv_v1')
H=Path('/mnt/evo/thsxw/cl1137_reader_real_inputs')
CP=["acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b","6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e","91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17"]
def eq(test,got,want):
    print(test,'observed',got,'expected',want,flush=True)
    need(got==want,test)

def roster(native,cache,history,real=False,retain=False):
    menu=r.roster(native,cache)
    seen=set()
    with history.open('rb') as f:
        for line in f:
            x=json.loads(line)
            w=x['id']
            need(w in menu and w not in seen,'history join')
            seen.add(w)
            m=menu[w]
            h=x['history']
            n,L=len(m['slots'])-1,len(m['outside'])
            need((h['slot_ids'],h['cand_ids'])==(m['slots'],m['outside']),'physical order')
            need(x['fold']==r.fold(w) and math.isfinite(x['speed']) and x['speed']>=0,'fold/speed')
            if real:need((x['N'],x['L'],x['eligible_context'])==(n+L,L,L>0),'coverage')
            m.update(context=r.finite(x['context'],(18,)),speed=x['speed'],fold=x['fold'])
            if retain:m['history']=h
    need(seen==set(menu),'coverage')
    ordered=sorted(menu.values(),key=lambda m:m['index_number'])
    folds=[[m['id'],m['fold']] for m in ordered]
    if real:
        eq('windows eligible actions folds',[len(ordered),sum(bool(m['outside']) for m in ordered),
           sum(m['actions'] for m in ordered),len(set(v for _,v in folds))],[5858,3247,3299254,5])
    print('order_sha',sha(encode([[m['id'],m['index_number'],m['lexical']] for m in ordered])),
          'fold_sha',sha(encode(folds)),'fold_counts',np.bincount([f for _,f in folds]).tolist())
    return menu,ordered

def key_hash(m,seed,model,checkpoint,start):
    h=sha256()
    for j,(_,label,used,old,new) in enumerate(r.physical(m)):
        k=[m['id'],m['slots'][0],20,label,used,old,new]
        if model=='NDPNet':k=[j+start,'ndpnet',seed,checkpoint]+k
        h.update((json.dumps(k,separators=(',',':'))+'\n').encode())
    return h.hexdigest()

def verify_seed(seed,actual,ck,expected):
    need(seed==actual and ck==expected,'A5 seed/checkpoint')

def verify_size(n,rows):
    need(ROW.itemsize==2933 and n==rows*2933,'A2 span')

def verify_pair(actual,manifest):
    need(actual==manifest,'A1 manifest')

def block(b,m,start,name):
    verify_size(len(b),m['actions'])
    a=np.frombuffer(b,ROW)
    need(np.array_equal(a['ordinal'],np.arange(start,start+len(a))),'A3 ordinal')
    q=a['scores']
    need(np.isfinite(a['xy']).all() and np.isfinite(q).all(),'A4 finite')
    if name=='NDPNet':need(q.min()>=0 and q.max()<=1 and (q.sum(axis=1)>0).all(),'A4 sigmoid')
    need(np.array_equal(a['top'],q.argmax(axis=1)),'A4 first max')
    return a

def inputs(m,z,name):
    q=z['scores']
    need(np.isfinite(z['xy']).all() and np.isfinite(q).all() and int(z['top'])==int(q.argmax()),'S0 winner')
    if name=='NDPNet':need(q.min()>=0 and q.max()<=1 and q.sum()>0,'S0 sigmoid')
    c,s=math.cos(m['heading']),math.sin(m['heading'])
    native=(z['xy']-m['origin'])@np.array([[c,-s],[s,c]])
    X={v:r.finite(r.features(m,native,q,v),(29 if v=='geometry' else 36,)) for v in r.MODELS[name].features}
    return native,X

class Stream:
    def __init__(self,name,seed,path,checkpoint,windows):
        self.name,self.seed,self.path,self.checkpoint=name,seed,path,checkpoint
        self.index={w[0]:w[1:] for w in windows}
        need(len(self.index)==len(windows),'A3 duplicate')
    def window(self,m):
        start,n,key,pin=self.index[m['id']]
        with self.path.open('rb') as f:
            f.seek(start*ROW.itemsize)
            b=f.read(n*ROW.itemsize)
        a=block(b,m,start,self.name)
        need(sha(b)==pin and key_hash(m,self.seed,self.name,self.checkpoint,start)==key,'window identity')
        return [(k[0],v['xy'],v['scores'],int(v['top'])) for k,v in zip(r.physical(m),a)]
    def scan(self,menu,full,expected):
        first=0
        need(list(menu)==list(self.index),'A3 file order')
        verify_size(self.path.stat().st_size,sum(m['actions'] for m in menu.values()))
        whole=sha256()
        xh=sha256()
        count=0
        with self.path.open('rb') as f:
            for w,m in menu.items():
                start,n,key,pin=self.index[w]
                need((start,n)==(first,m['actions']),'A3 span')
                if full:
                    b=f.read(n*ROW.itemsize)
                    whole.update(b)
                    a=block(b,m,start,self.name)
                    need(sha(b)==pin,'A3 slice')
                    need(key_hash(m,self.seed,self.name,self.checkpoint,start)==key,'A3 keys')
                    z=a[0]
                else:
                    # DenseTNT stream bound by CL1157 plus current CL1220. Only fetch S0.
                    f.seek(start*ROW.itemsize)
                    z=np.frombuffer(f.read(ROW.itemsize),ROW)[0]
                    need(z['ordinal']==start,'S0 ordinal')
                native,X=inputs(m,z,self.name)
                xh.update(w.encode()+native.tobytes())
                if m['outside']:
                    for v in X.values():xh.update(v.tobytes())
                    count+=1
                first+=n
        if full:verify_pair(whole.hexdigest(),expected)
        return first,count,xh.hexdigest()

def real_stream(name,seed):
    root=BASE/name.lower()
    i=SEEDS.index(seed)
    if name=='NDPNet':
        entry=json.loads((root/'LANDED_CL1169.json').read_bytes())['files'][i]
        mp=root/entry['manifest']
        eq('manifest',r.digest(mp),entry['manifest_sha256'])
        m=json.loads(mp.read_bytes())
        s=m['source']
        rc=json.loads(m['origin_receipt_utf8'])
        rb=json.loads(m['origin_readback_utf8'])
        ck=s['checkpoint_sha256']
        verify_seed(seed,m['seed'],ck,CP[i])
        eq('A5 model seed checkpoint source',
           [rc['model'],rc['seed'],rc['checkpoint_sha256'],rc['prediction_sha256']],
           ['ndpnet',seed,CP[i],rb['sqlite_sha256']])
        eq('A5 adapter/generator',[rc['adapter_sha256'],rc['action_code_sha256']],[s['adapter_sha256'],s['actions_sha256']])
        need(rc['rehearsal'] is False and rb['sample'] is False and rb['result']==m['status']=='PASS','A5 readback')
        eq('A5 native index',[rc['action_table_sha256'],rb['index_sha256']],['7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90']*2)
        eq('A5 readback',[rb['seed'],rb['checkpoint_sha256'],rb['model'],m['model'],entry['seed']],[seed,ck,'ndpnet','ndpnet',seed])
        eq('A1 file bytes sha',[m['file'],m['bytes'],m['sha256']],[entry['file'],entry['bytes'],entry['sha256']])
        eq('A2 row count width windows',[m['rows'],m['row_bytes'],m['verified_windows']],[3299254,2933,5858])
        wins=[(x['window_id'],x['first'],x['rows'],x['key_sha256'],x['stream_sha256']) for x in m['windows']]
        pin=m['sha256']
    else:
        m=json.loads((root/f'densetnt_{seed}_manifest.json').read_bytes())
        ck=m['source']['checkpoint_sha256']
        idx=root/f'densetnt_{seed}_windows.jsonl'
        wins=[(x['window_id'],x['start'],x['rows'],x['key_sha256'],x['bytes_sha256']) for x in map(json.loads,idx.read_bytes().splitlines())]
        pin=m['stream_sha256']
    need(m['seed']==seed and m['model']==name.lower(),'model seed')
    file=root/m['file']
    need(file.parent==root and file.resolve(strict=True)==file,'path')
    return Stream(name,seed,file,ck,wins),pin

def run(name,seed):
    import resource
    t=time.perf_counter()
    cpu=time.process_time()
    print('BEGIN',name,seed)
    st,pin=real_stream(name,seed)
    menu,ordered=roster(H/'inputs/windows.jsonl',H/'inputs/indexes/cache/WINDOWS.jsonl',H/'k31_a.jsonl',True)
    n,c,h=st.scan(menu,name=='NDPNet',pin)
    eq('rows by index, S0, F0-29, F0-36',[n,len(menu),c,c],[3299254,5858,3247,3247])
    print('S0_F0_sha',h,'checkpoint',st.checkpoint)
    print('PASS',name,seed,'A1-A5 + S0/F0' if name=='NDPNet' else 'S0/F0 only',
          'wall_s',round(time.perf_counter()-t,3),'cpu_s',round(time.process_time()-cpu,3),
          'rss_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':
    run(sys.argv[1],int(sys.argv[2]))
PY
sha256sum -c <<'SHA'
dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb  primitives.py
f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1  r9_input.py
SHA
sha256sum primitives.py r9_input.py
cd "$d"
tmux -S "$d/inputs.sock" -f /dev/null new-session -d -s inputs -c "$d" nice -n 19 ionice -c3 bash --noprofile --norc -c 'umask 077
exec > inputs.log 2>&1
set -eu -o pipefail
trap '\''echo $? > inputs.exit'\'' EXIT
date -Is
export TMPDIR="$PWD" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=""
for model in DenseTNT NDPNet; do
 for seed in 20261006 20261007 20261008; do
   /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u r9_input.py "$model" "$seed"
   echo SEED_EXIT "$model" "$seed" 0
 done
done
sha256sum primitives.py r9_input.py
echo ALL_PASS
date -Is
'
sleep 2
tail -n 3 inputs.log
if test -e inputs.exit; then cat inputs.exit; fi
