nvidia-smi --help >/dev/null || exit $?
set -eu
ulimit -c 0
# MT07NU118_20261222_A01_LOC_K7_01, only upon separate approval
/home/thsxw/cl820/cl823/venv/bin/python -IB - <<'K7_CPU_ONLY' 2>/dev/null
ROOT='/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07'

PYTHON='/home/thsxw/cl820/cl823/venv/bin/python'

MODEL={'seed': 20261007, 'checkpoint_sha256': '298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b', 'checkpoint_epoch': 40, 'run_id': '15404687ffde446a8234d0bc8a30dbfa', 'weights_spec_sha256': '8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7', 'formal_config_sha256': '48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2', 'a1_eval_config_sha256': 'b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb'}

HEADER={'job_sha256': '99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda', 'scientific_ledger': False, 'cache_header_sha256': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', 'kind': 'originals', 'packing': 'formal', 'batch_size': 128, 'order': None, 'strict_determinism': False}

FLAGS={'mode': 'real', 'device_name': 'NVIDIA GeForce RTX 4090', 'matmul_precision': 'highest', 'deterministic_algorithms': False, 'cudnn_benchmark': False}

CODE={'ledger_4090_s07_pc.py': '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79'}

PINS={'header': '684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e', 'projection': 'c84ea84d02bf7f34973e1da23e09f8cab5c765db79aa96e13fb6897e002dc844', 'ledger': 'a11dae0534312760ef0865e6c1039c93419697653b3307621d289b119591463d', 'windows': 2915, 'comparisons': {'alone_vs_first_in_natural_batch': {'above_0.1mm': 11, 'above_1mm': 1, 'actions': 2915, 'bitwise_equal_actions': 3, 'kept_set_changes': 0, 'max_abs': {'kept_traj': 6.628036499023438e-05, 'probs': 4.947185516357422e-06, 'traj': 0.005345821380615234}, 'max_xy_gap_m': 0.00583565667503709, 'per_field_equal': {'kept_ids': 2915, 'kept_traj': 3, 'probs': 3, 'top1': 2915, 'traj': 3}, 'top1_changes': 0}, 'alone_vs_last_in_batch': {'above_0.1mm': 11, 'above_1mm': 1, 'actions': 2915, 'bitwise_equal_actions': 3, 'kept_set_changes': 0, 'max_abs': {'kept_traj': 6.628036499023438e-05, 'probs': 4.947185516357422e-06, 'traj': 0.005345821380615234}, 'max_xy_gap_m': 0.00583565667503709, 'per_field_equal': {'kept_ids': 2915, 'kept_traj': 3, 'probs': 3, 'top1': 2915, 'traj': 3}, 'top1_changes': 0}, 'first_vs_last_in_batch': {'above_0.1mm': 0, 'above_1mm': 0, 'actions': 2915, 'bitwise_equal_actions': 2915, 'kept_set_changes': 0, 'max_abs': {'kept_traj': 0.0, 'probs': 0.0, 'traj': 0.0}, 'max_xy_gap_m': 0.0, 'per_field_equal': {'kept_ids': 2915, 'kept_traj': 2915, 'probs': 2915, 'top1': 2915, 'traj': 2915}, 'top1_changes': 0}}}

from fractions import Fraction
from math import inf, isfinite, isqrt, nextafter

import numpy as np

GRID_BITS = 40
GRID = 1 << GRID_BITS
FINE = 149                         # every finite float32 is an integer multiple of 2^-149
SHIFT = 2 * FINE - 2 * GRID_BITS


def fine(value):
    """Exact integer value * 2^149 of a float32 (held in binary64)."""
    n, d = float(value).as_integer_ratio()
    scaled = n << FINE
    if scaled % d:
        raise ValueError('coordinate is not a float32 value')
    return scaled // d


def exact(value):
    value = float(value)
    if not isfinite(value):
        raise ValueError('cannot enclose a nonfinite input or stored loss')
    return Fraction.from_float(value)


def ade_grid(trajectory, labels):
    lower = upper = 0
    for (x, y), (gx, gy) in zip(trajectory, labels):
        dx, dy = x - gx, y - gy
        squared = dx * dx + dy * dy
        low = isqrt(squared >> SHIFT)
        lower += low
        upper += low if (low * low) << SHIFT == squared else low + 1
    return lower, upper


def upward(value):
    rounded = float(value)
    if not isfinite(rounded):
        raise ValueError('error radius exceeds finite binary64')
    return nextafter(rounded, inf) if Fraction.from_float(rounded) < value else rounded


def radius(center, interval):
    lo, hi = interval
    center = exact(center)
    return upward(max(abs(lo - center), abs(hi - center)))


def fine_rows(array):
    flat = np.asarray(array, dtype=np.float64).reshape(-1).tolist()
    values = [fine(v) for v in flat]
    return list(zip(values[0::2], values[1::2]))

QUERIES, KEPT, FRAMES = 64, 6, 30
PROBABILITY_TOLERANCE = 1e-6

def validate_prediction(data, count):
    t, p, top, kept, kept_t = (data[k] for k in ('traj', 'probs', 'top1', 'kept_ids', 'kept_traj'))
    if (t.shape != (count, QUERIES, FRAMES, 2) or p.shape != (count, QUERIES) or top.shape != (count,) or kept.shape != (count, KEPT)
            or kept_t.shape != (count, KEPT, FRAMES, 2) or t.dtype != np.float32 or p.dtype != np.float32 or kept_t.dtype != np.float32
            or not np.issubdtype(top.dtype, np.integer) or not np.issubdtype(kept.dtype, np.integer)):
        raise ValueError('expected float32 64-query MTR predictions with six kept queries')
    if not np.isfinite(t).all() or not np.isfinite(p).all():
        raise ValueError('nonfinite prediction')
    if np.any(p < 0) or np.any(p > 1) or np.any(np.abs(p.sum(axis=1, dtype=np.float64) - 1) > PROBABILITY_TOLERANCE):
        raise ValueError('invalid 64-query probabilities')
    if not np.array_equal(np.argmax(p, axis=1), top):
        raise ValueError('Top-1 differs from the lowest index of the highest probability')
    row = np.arange(count)
    if (kept < 0).any() or (kept >= QUERIES).any() or (np.diff(np.sort(kept, axis=1), axis=1) == 0).any():
        raise ValueError('kept query identities are out of range or repeated')
    if kept_t.tobytes() != t[row[:, None], kept].tobytes():
        raise ValueError('kept trajectories differ from the stored queries')
    # 10.3 item 2: the model's highest-scored returned trajectory is a maximising query (the Top-1 itself when the maximum is unique).
    winner = kept[row, np.argmax(p[row[:, None], kept], axis=1)]
    if not np.array_equal(p[row, winner], p[row, top]):
        raise ValueError('the highest-scored kept query is not a maximising query')
    unique = (p == p[row, top][:, None]).sum(axis=1) == 1
    if not np.array_equal(winner[unique], top[unique]):
        raise ValueError('the highest-scored kept query differs from a unique Top-1')

KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
INVESTIGATE, LINE = 1e-4, 1e-3

def xy_gap(a, b):
    return np.sqrt(((a.astype(np.float64) - b.astype(np.float64)) ** 2).sum(-1)).reshape(len(a), -1).max(axis=1)


def rows_equal(a, b):
    n = len(a['top1'])
    per = {k: (a[k].reshape(n, -1) == b[k].reshape(n, -1)).all(axis=1) if a[k].shape == b[k].shape and a[k].dtype == b[k].dtype else np.zeros(n, dtype=bool) for k in KEYS}
    return per, np.logical_and.reduce([per[k] for k in KEYS])


def blank():
    return {'actions': 0, 'bitwise_equal_actions': 0, 'per_field_equal': dict.fromkeys(KEYS, 0), 'max_abs': {'traj': 0.0, 'kept_traj': 0.0, 'probs': 0.0}, 'max_xy_gap_m': 0.0,
            'top1_changes': 0, 'kept_set_changes': 0, 'above_0.1mm': 0, 'above_1mm': 0, 'top1_change_margins': []}


def add(t, a, b, tag):
    per, eq = rows_equal(a, b)
    n = len(eq)
    t['actions'] += n
    t['bitwise_equal_actions'] += int(eq.sum())
    for k in KEYS:
        t['per_field_equal'][k] += int(per[k].sum())
    for k in ('traj', 'kept_traj', 'probs'):
        t['max_abs'][k] = max(t['max_abs'][k], float(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)).max()))
    gap = xy_gap(a['traj'], b['traj'])
    t['max_xy_gap_m'] = max(t['max_xy_gap_m'], float(gap.max()))
    t['above_0.1mm'] += int((gap > INVESTIGATE).sum())
    t['above_1mm'] += int((gap > LINE).sum())
    t['kept_set_changes'] += int((np.sort(a['kept_ids'], axis=1) != np.sort(b['kept_ids'], axis=1)).any(axis=1).sum())
    for j in np.flatnonzero(a['top1'] != b['top1']):
        p = np.sort(a['probs'][j].astype(np.float64))
        t['top1_changes'] += 1
        if len(t['top1_change_margins']) < 2000:
            t['top1_change_margins'].append({'window': tag, 'action': int(j), 'margin': float(p[-1] - p[-2])})
    return eq

"""PC-only in-memory S0 calculation. No reader, server path or label interface.
The caller must validate original signatures and arrays. Details remain local.
"""
from fractions import Fraction
import numpy as np

def bounds(x,p,z,q,winner,kept,grid):
    # Common b for both directions. FINE converts stored binary32 exactly.
    X=[grid.fine_rows(v) for v in x]
    Z=[grid.fine_rows(v) for v in z]
    P=list(map(grid.fine,p))
    Q=list(map(grid.fine,q))
    b=X[winner]
    dist=[grid.ade_grid(u,v)[1] for u,v in zip(X,Z)]
    delta=[abs(a-c) for a,c in zip(P,Q)]
    scale=Fraction(1000,30*grid.GRID)
    unit=1<<grid.FINE
    def direction(weights,end):
        transport=sum(a*r for a,r in zip(weights,dist))
        redistribute=sum(h*grid.ade_grid(u,b)[1] for h,u in zip(delta,end) if h)
        return grid.upward((transport+redistribute)*scale/unit)
    a=direction(P,Z)
    rev=direction(Q,X)
    m=abs(sum(P)-sum(Q))
    return dict(top_mm=grid.upward(dist[winner]*scale),
                six_mm=grid.upward(max(dist[int(i)] for i in kept)*scale),
                all_mm=grid.upward(max(dist)*scale),
                A_forward_mm=a,A_reverse_mm=rev,A_mm=min(a,rev),
                B=grid.upward(Fraction(m,unit)),mass_units_2neg149=m)

def examine(data,grid):
    # Equality is numerical within the same stored arrays, not a byte comparison.
    for key in ('traj','kept_traj','probs','top1','kept_ids'):
        if not np.array_equal(data[key][1],data[key][2]):
            raise ValueError('rotation differs')
    if not all(np.array_equal(data[k][0],data[k][1]) for k in ('top1','kept_ids')):
        raise ValueError('winner or kept order differs')
    t=data['traj']
    w=int(data['top1'][0])
    kept=data['kept_ids'][0]
    xyz=t.astype(np.float64)
    gaps=[np.sqrt(((xyz[i]-xyz[j])**2).sum(-1)) for i,j in ((0,1),(0,2),(1,2))]
    mask=[(bool(g.max()>1e-4),bool(g.max()>1e-3)) for g in gaps]
    g=gaps[0]
    per=g.max(axis=1)
    details=[]
    for i in np.flatnonzero(per>1e-4):
        details.append(dict(query=int(i),winner=int(i)==w,kept=bool(i in kept),
                            over_1mm=bool(per[i]>1e-3),peak_m=float(per[i]),
                            frames_0based=np.flatnonzero(g[i]==per[i]).tolist()))
    # Private return, never an administrative projection.
    return dict(mask=mask,queries=details,top_outside=bool(w not in kept),
                max_xyz_m=[float(g.max()) for g in gaps],
                top_peak_m=float(per[w]),six_peak_m=float(per[kept].max()),
                coefficients=bounds(t[0],data['probs'][0],t[1],data['probs'][1],w,kept,grid))


"""Input is a single private S004 output stream. No logging or detail persistence."""
import os, sys, stat, io, re, json, hashlib, socket
from types import SimpleNamespace
from contextlib import ExitStack

TAGS=('alone_vs_first_in_natural_batch','alone_vs_last_in_batch','first_vs_last_in_batch')
GRID_API=SimpleNamespace(fine=fine,fine_rows=fine_rows,ade_grid=ade_grid,GRID=GRID,FINE=FINE,upward=upward)
def digest(b):return hashlib.sha256(b).hexdigest()
def packed(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def need(value):
    if not value:raise ValueError()
def unique(pairs):
    d=dict(pairs);need(len(d)==len(pairs));return d
def decode(raw):return json.loads(raw.decode('utf8'),object_pairs_hook=unique)
def hex64(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None
def project(h):
    def take(x,keys):return {k:x[k] for k in keys.split()}
    v=take(h,'job_sha256 scientific_ledger ledger_jsonl_sha256 cache_header_sha256 kind packing batch_size order strict_determinism')
    v['flags']=take(h['flags'],'mode device_name matmul_precision deterministic_algorithms cudnn_benchmark')
    v['model']=take(h['model'],'seed checkpoint_sha256 checkpoint_epoch run_id weights_spec_sha256 formal_config_sha256 a1_eval_config_sha256 intention_points_sha256 required_process_env torch')
    v['code']=take(h['code'],'ledger_4090_s07_pc.py')
    return v

def side_check(s,wid):
    need(s['window_id']==wid and s['n_actions']==3 and s['seed']==20261007 and
         s['checkpoint_sha256']==MODEL['checkpoint_sha256'] and s['strict'] is False
         and s['packing']=='formal' and s['batch_size']==128)
    slots,c=s['slot_ids'],s['cand_ids']
    n=sum(v is not None for v in slots)
    need(len(slots)==32 and n>=1 and (not c or n==32))
    size=min(128,1+(n-1)*(1+len(c)))
    need(s['packings']==['alone','first of %d'%size,'last of %d'%size])
    hashes=s['tensor_sha256']
    need(len(hashes)==3 and hex64(hashes[0]) and hashes==[hashes[0]]*3)

def counts():
    return dict(windows=0,queries=0,top_windows=0,kept_windows=0,kept_queries=0,top_outside_windows=0)

def accumulate(x,totals,high):
    details=x['queries']
    for k,key in enumerate(('above_0.1mm','above_1mm')):
        hits=[q for q in details if not k or q['over_1mm']]
        need([m[k] for m in x['mask']]==[bool(hits),bool(hits),False])
        t=totals[key]
        t['windows']+=int(bool(hits))
        t['queries']+=len(hits)
        winner=any(q['winner'] for q in hits)
        t['top_windows']+=int(winner)
        t['top_outside_windows']+=int(winner and x['top_outside'])
        t['kept_windows']+=int(any(q['kept'] for q in hits))
        t['kept_queries']+=sum(q['kept'] for q in hits)
    a=x['coefficients']
    totals['unequal_mass']+=int(a['mass_units_2neg149']!=0)
    totals['top_outside']+=int(x['top_outside'])
    for key in ('top_mm','six_mm','all_mm','A_forward_mm','A_reverse_mm','A_mm','B'):
        high[key]=max(high.get(key,0.),a[key])
    for key,value in [('top_peak_m',x['top_peak_m']),('six_peak_m',x['six_peak_m']),('all_peak_m',max(x['max_xyz_m']))]:
        high[key]=max(high.get(key,0.),value)

def audit(read,pins):
    stage='header'
    try:
        raw=read('HEADER.json')
        need(digest(raw)==pins['header'])
        h=decode(raw)
        stage='identity'
        need(digest(packed(project(h)))==pins['projection'])
        need(h['version']=='mtr-query-ledger-1' and h['ledger_jsonl_sha256']==pins['ledger'])
        for part,fields in ((h,HEADER),(h['model'],MODEL),(h['flags'],FLAGS),(h['code'],CODE)):
            need(packed({k:part[k] for k in fields})==packed(fields))
        stage='ledger'
        listing=read('LEDGER.jsonl')
        need(digest(listing)==pins['ledger'])
        rows=[decode(line) for line in listing.splitlines()]
        stage='order'
        ids=[r['window_id'] for r in rows]
        need(h['window_order']==ids and len(set(ids))==len(ids)==pins['windows'])
        names=set()
        for r in rows:
            name='w/'+digest(r['window_id'].encode('utf8'))[:24]+'.npz'
            need(set(r)=={'window_id','n_actions','file','sha256'} and r['file']==name
                 and name not in names and r['n_actions']==3 and hex64(r['sha256']))
            names.add(name)
        cmp={tag:blank() for tag in TAGS}
        totals={'above_0.1mm':counts(),'above_1mm':counts(),'unequal_mass':0,'top_outside':0}
        high={}
        for r in rows:
            stage='shard'
            buf=read(r['file'])
            need(digest(buf)==r['sha256'])
            stage='array_members'
            with np.load(io.BytesIO(buf),allow_pickle=False) as z:
                need(len(z.files)==6 and set(z.files)==set(KEYS)|{'side_json'})
                data={k:z[k] for k in KEYS}
                meta=z['side_json']
            stage='packing_or_tensor'
            need(meta.dtype==np.uint8 and meta.ndim==1)
            side_check(decode(meta.tobytes()),r['window_id'])
            stage='five_fields'
            validate_prediction(data,3)
            stage='rotation_or_selection'
            x=examine(data,GRID_API)
            stage='comparisons'
            views=[{k:data[k][i:i+1] for k in KEYS} for i in range(3)]
            for tag,(i,j) in zip(TAGS,((0,1),(0,2),(1,2))):
                add(cmp[tag],views[i],views[j],None)
            accumulate(x,totals,high)
            del x,views,data,meta,buf
        stage='aggregate'
        for t in cmp.values():need(t.pop('top1_change_margins')==[])
        need(packed(cmp)==packed(pins['comparisons']))
        need(all(totals[k]['windows']==cmp[TAGS[0]][k] for k in ('above_0.1mm','above_1mm')))
        return dict(match=True,windows=len(rows),comparisons=cmp,counts=totals,upper=high)
    except Exception:
        return dict(match=False,error=stage)

def station():
    need(socket.gethostname()=='newslab-118-server' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(sys.executable==PYTHON and sys.flags.isolated and sys.dont_write_bytecode)
    with ExitStack() as stack:
        def directory(name,parent=None):
            fd=os.open(name,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent)
            stack.callback(os.close,fd)
            return fd
        root=directory('/')
        for name in ROOT.split('/')[1:]:root=directory(name,root)
        sub=None
        def read(name):
            nonlocal sub
            base=root
            if name not in ('HEADER.json','LEDGER.jsonl'):
                need(re.fullmatch(r'w/[0-9a-f]{24}\.npz',name))
                if sub is None:sub=directory('w',root)
                base,name=sub,name[2:]
            fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=base)
            with os.fdopen(fd,'rb') as f:
                st=os.fstat(fd)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink==1)
                b=f.read()
                need(len(b)==st.st_size)
                return b
        return audit(read,PINS)

if __name__=='__main__':
    try:answer=station()
    except Exception:answer=dict(match=False,error='station')
    print(packed(answer).decode('ascii'),flush=True)
    sys.exit(0 if answer['match'] else 1)

K7_CPU_ONLY
