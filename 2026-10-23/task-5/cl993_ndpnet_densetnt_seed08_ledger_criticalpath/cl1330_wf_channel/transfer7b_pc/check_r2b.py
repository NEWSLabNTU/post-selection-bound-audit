"""PC synthetic differential only, no data inputs or state."""
from pathlib import Path
from collections import defaultdict
from copy import deepcopy
import hashlib
import json
import math
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
WP = HERE.parents[2] / 'wayformer_posttraining_ports'
MT = WP / 'policy31/cl1206_7b/cl1330'
sys.path[:0] = [str(HERE), str(MT), str(WP)]
from wf_k31_day_mt.secondary22 import secondary as sec
import cl168_kernel as old
import cl172_analysis_kernel as fit
import cl176_kernel as cross
import transfer7b_r2 as new

S = new.SEEDS
scale = dict(seed=S[1], reading='main', S0_top1_day_equal_mm=100.)
meta, valid = [], []
W, A, reference = ({s: [] for s in S} for _ in range(3))
rng = np.random.default_rng(7341)
for v in range(40):
    for j in range(1 + v%3):
        i = len(meta)
        L = [0, 1, 2, 3, 2, 1, 2, 2][i%8]
        key = dict(recording_id='rec-%d'%v, center_id='ego', anchor_us=i)
        wid = hashlib.sha256(json.dumps(key,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        r = dict(key=json.dumps(list(key.values())[:1]+[i,'ego']), city=sec.day.CITIES[v%5],
                 day='day-%d'%v, vehicle='car-%d'%(v%8), date='date-%d'%(v//8),
                 recording=key['recording_id'], excess=L)
        meta.append(r)
        valid.append(i != 21)
        n = 31 if L or i%16 else 2
        slots = ['ego'] + ['obj-%d'%x for x in range(n)] + [None]*(31-n)
        ids = ['b','é','外'][:L]
        acts = [dict(kind=kind,slot=o,candidate=k,object_id=slots[o] if o>=0 else None,
                     candidate_id=ids[k] if k>=0 else None)
                for kind,o,k in [('S0',-1,-1)]+[('D',o,-1) for o in range(1,n+1)]
                +[('R',o,k) for o in range(1,32) for k in range(L)]]
        w = dict(window_id=wid, key=key, slot_ids=slots, candidate_ids=ids, actions=acts, vehicle_day=r['day'])
        for ix,s in enumerate(S):
            W[s].append(deepcopy(w))
            if not valid[-1]:
                A[s].append(None)
                reference[s].append(None)
                continue
            d = rng.normal(size=31*L)*5
            if i%8 == 1:
                d[:] = -1
            if i%8 in (2,3):
                d[:] = -2.
                d[:3] = [5., 5., 5.] if ix==0 else ([1., -1., 4.] if i%8==2 else [-1., 4., 0.])
            if i%8 == 4:
                d[0] = 50
            metrics = np.full((len(acts),3), 9876.)
            metrics[:,0] = 100.
            metrics[32:,0] -= d
            entry = new.extract(r,w,metrics)
            A[s].append(entry)
            rows = [(wid,['S0','D','R'].index(a['kind']),a['slot'],a['object_id'],
                     a['candidate_id'],float(m[0]),float(100.-m[0])) for a,m in zip(acts,metrics)]
            summary = dict(L_w=L,n_occ=n,H_w_mm=max(0.,float(max(d,default=0))),
                           J_S0_mm=100.,max_G_del_mm=0.,best_swap=-1,vehicle_day=r['day'],
                           recording_id=r['recording'])
            reference[s].append((rows,summary))
            metrics.fill(0.)
            assert not np.shares_memory(metrics,entry[3])

def build(a=A, w=W, sc=scale, valid_mask=valid):
    return new.prepare(meta,valid_mask,w,a,sc,sec)

def refused(f):
    try:
        f()
    except (ValueError, KeyError):
        return
    raise AssertionError('expected rejection')

def check(a,b):
    assert (a is None and b is None) or (a is not None and b is not None and abs(a-b)<=1e-10)

def daily(samples):
    days = defaultdict(list)
    for i, x in samples:
        if x is not None:
            days[meta[i]['day']].append(x)
    return math.fsum(math.fsum(v)/len(v) for v in days.values())/len(days) if days else None

def oldpair(s,t):
    result = {}
    for i in range(len(meta)):
        if valid[i]:
            x,u = reference[s][i]
            y,v = reference[t][i]
            counters = defaultdict(int)
            counters['seed_'+old.SEED_S] = defaultdict(int)
            counters['seed_'+old.SEED_T] = defaultdict(int)
            result[i] = old.pair_window(x[0][0],x,y,u,v,counters)
    return result

batch = build()
other = sec.Population(meta,valid).daily(np.arange(len(meta)),np.array(valid))
bindings = sec.allocate(batch.series + [other])
assert len(batch.series)==51 and len(bindings)==1
out = batch.finish(bindings)
refused(lambda: batch.finish(bindings))
assert not batch.series and not batch.plans
assert len(out['directions'])==6 and len(out['self_checks'])==3 and not out['missing_directions']
assert out['counts']['valid_days']==40 and out['counts']['valid']==len(meta)-1
assert out['positive_tie_windows'][str(S[0])] > 0
serialized = json.dumps(out, allow_nan=False)
assert not any(k in serialized for k in ('obj-', 'day-', 'rec-', 'candidate_id', 'window_id'))
for s,t in new.PAIRS:
    p = out['pairs'][new._name(s,t)]
    R = oldpair(s,t)
    rep = {i:r for i,r in R.items() if r['L_w']}
    for name, data in [('H_rho_replaceable',rep),('H_rho_all',R)]:
        check(p[name],old.spearman([r['H_s'] for r in data.values()],[r['H_t'] for r in data.values()]))
    check(p['D_rho_mean'],daily((i,r['rho_D']) for i,r in rep.items()))
    assert p['D_rho_excluded']==sum(r['rho_D'] is None for r in rep.values())
    assert p['same_winner']==sum(r['same_a'] for r in rep.values())
    assert p['both_abstain']==sum(r['both_abstain'] for r in rep.values())
    assert p['same_winner'] and p['both_abstain'] and p['D_rho_excluded']

tested = 0
for s,t in new.DIRS:
    cell = out['directions'][new._name(s,t)] if s!=t else out['self_checks'][str(s)]
    R = oldpair(s,t)
    expected = daily((i,r['g_st']) for i,r in R.items())
    target = daily((i,r['H_t']) for i,r in R.items())
    check(cell['mean_mm'],expected)
    check(cell['H_target_mm'],target)
    check(cell['ratio'],expected/target)
    if s!=t:
        assert cell['mean']['day']['index_sha256']==next(iter(bindings.values())).bundle.sha256
        check(cell['mean']['point'],expected)
        assert cell['mean']['day']['usable'] and cell['mean']['cluster']['usable']
        g = [r['g_st'] for r in R.values() if r['a_s'] is not None]
        assert cell['acted_counts']==dict(n=len(g), at_boundary=sum(abs(x)==1 for x in g),
            **{name:sum(old.classify(x,1)==k for x in g) for name,k in zip(('win','flat','loss'),('>m','within','<-m'))})
    split = cell['split']
    assert split['usable'] and split['cl176_no_positive_ties']==(S[0] not in (s,t))
    check(split['sum_mm'],expected)
    byterm = defaultdict(list)
    for i,r in R.items():
        L = r['L_w']
        vals = [0.]*5
        src = 100.-A[s][i][3]
        dst = 100.-A[t][i][3]
        j,ties = cross.oracle(src)
        if j is not None:
            x,y=divmod(j,L)
            if L==1:
                vals[-1] = float(dst[j])
            else:
                f=fit.full_fit(dst.reshape(31,L))
                vals[:4]=[f['mu'],f['alpha'][x],f['beta'][y],dst[j]-f['Dhat'][x,y]]
        for k,z in zip(new.TERMS,vals):
            byterm[k].append((i,float(z)))
    for k,x in byterm.items():
        check(split['terms'][k]['point'],daily(x))
        tested+=1
assert tested==45
assert out['directions'][new._name(S[0],S[1])]['acted_counts']['at_boundary']>0
print('SYNTHETIC_ONLY PASS 5 cities, 40 days, unequal windows, 1 masked; 3 pairs, 6 directions, 3 self, 45 terms vs CL168/172/176, 51 shared day/cluster effects, 10000 draws')
print('PASS exact positive tie, negative transfer, closed +/-m, constant exclusions, structural zero, abstain, L1, shared winner, no per-window return, one finish')
def prefix(count):
    return {s:A[s][:count] for s in S},{s:W[s][:count] for s in S}
a,w = prefix(4)
def small(a,w,sc=scale,ok=None):
    return new.prepare(meta[:4], [True]*4 if ok is None else ok, w,a,sc,sec)
def done(b):
    return b.finish(sec.allocate(b.series))
z=done(small(a,w,None))
row=z['directions'][new._name(S[0],S[1])]
assert row['acted_counts']['reason']=='missing dev07 scale'
# Day means are 0, (0+1)/2, -1. Equal-window averaging would give zero.
check(row['mean_mm'], -1/6)
assert not row['mean']['day']['usable'] and row['split']['usable']
a[S[0]][1]=None
z=done(small(a,w))
assert len(z['missing_directions'])==4 and z['directions'][new._name(S[1],S[2])]['split']['usable']
a,w=prefix(4)
for i in range(4):
    k,wid,base,raw=a[S[1]][i]
    a[S[1]][i]=(k,wid,base,np.full_like(raw,base))
z=done(small(a,w))
row=z['directions'][new._name(S[0],S[1])]
assert row['ratio'] is None and row['mean_mm']==0 and row['ratio_reason']
z=done(small({s:[None]*4 for s in S},w,ok=[False]*4))
assert len(z['missing_directions'])==6
for fault in ('slot','candidate_id','key','wid','dtype','length','finite','scale','valid','bindings'):
    a,w=prefix(4)
    w=deepcopy(w)
    sc=scale.copy()
    k,wid,base,raw=a[S[1]][2]
    if fault=='slot': w[S[0]][2]['actions'][32]['slot']=3
    if fault=='candidate_id': w[S[0]][2]['actions'][32]['candidate_id']='other'
    if fault=='key': k='wrong'
    if fault=='wid': wid='wrong'
    if fault=='dtype': raw=raw.astype('f4')
    if fault=='length': raw=raw[:-1]
    if fault=='finite': raw=raw.copy();raw[0]=np.nan
    if fault=='scale': sc['seed']=S[0]
    a[S[1]][2]=(k,wid,base,raw)
    if fault=='bindings':
        refused(lambda:small(a,w).finish({}))
    else:
        refused(lambda:small(a,w,sc,[True,False,True,True] if fault=='valid' else None))
print('PASS missing scale isolated, missing prediction 4 directions unavailable, zero H, no valid days, 10 integrity rejections')
