"""CL986 descriptive post-reader. Use formal products only under a separate owner release."""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


REHEARSAL = Path('/mnt/evo/thsxw/cl436_a_dev35_02/run')
BASE = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
PKG = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35')
sys.path.insert(0, str(PKG))
from womdr import draws as dr


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def bound_ratio(num, den):
    return float(num / den) if den else None


def scene_data(root, seed, config):
    with (root / f'seed/{seed}/ARM_GAINS.csv').open() as f:
        rows = list(csv.DictReader(f))
    ids = [r['scenario_id'] for r in rows]
    check(len(set(ids)) == len(ids) and [int(r['compact_ordinal']) for r in rows] == list(range(len(ids))), 'compact order')
    led = config['ledgers'][str(seed)]
    directory = BASE / ('phase_b_s3' if seed == 20261008 else 'phase_b_r3') / f'ledger_{seed}'
    check(str(directory) == led['dir'], 'ledger root')
    for name in ['HEADER','INDEX']:
        check(digest(directory / (name+'.json')) == led[name.lower()+'_sha256'], name)
    index = json.loads((directory/'INDEX.json').read_bytes())
    by_id = {r['scenario_id']:r for r in index}
    check(len(by_id) == len(index), 'unique ledger ids')
    check([by_id[s]['superset_index'] for s in ids] == sorted(by_id[s]['superset_index'] for s in ids), 'ledger order')
    x = np.array([[float(r['S_F0_total_mm']) - float(r[col]) for col in ('C_eval_minus_S0_mm','N6_F0_total_mm')] for r in rows])
    action = np.array([int(r['S_F0_action_row']) for r in rows])
    acting = action >= 0
    distance = np.zeros(len(ids))
    flags = np.zeros((len(ids),2),bool)
    for i in np.flatnonzero(acting):
        item = by_id[ids[i]]
        path = (directory/item['file']).resolve(strict=True)
        check(directory in path.parents and digest(path)==item['sha256'], 'ledger shard')
        with np.load(path,allow_pickle=False) as z:
            native, = np.flatnonzero(z['a_type']==0)
            a = action[i]
            probs = z['probs']
            native_mode, selected_mode = np.argmax(probs[[native,a]],axis=1)
            traj = z['traj'][[native,a]].astype(np.float64)
            dist = np.linalg.norm(traj[0]-traj[1,selected_mode],axis=-1).mean(axis=-1)
            distance[i] = 1000*dist[native_mode]
            flags[i] = selected_mode!=native_mode, np.argmin(dist)!=native_mode
    return ids,x,acting,distance,flags


def grouping(a,d):
    cut = float(np.quantile(d[a],0.8,method='linear')) if a.any() else None
    g = a & (d>cut) if cut is not None else a.copy()
    return cut,g,bound_ratio(d[g].sum(),d[a].sum())


def direction(a,d,g,cut):
    if not g.any():
        return True
    return bool((d[g]>cut).all() and (d[a & ~g]<=cut).all() and d[g].sum()/d[a].sum() >= g.sum()/a.sum())


def banded(D,v):
    samples,_,_ = dr.mean_draws(D,v,D.R)
    band,_ = dr.strict_band(samples,'A95')
    return {'point':dr.point_mean(v)[0],'A95':band}


def anchor(D,x,ref):
    out = []
    for j,key in enumerate(('W1','W2')):
        b = banded(D,x[:,j])
        target = ref[key]
        out.extend(abs(np.array([b['point'],*b['A95']])-np.array([target['point'],*target['A95']])))
    return float(max(out))


def cell(mask):
    n = int(mask.sum())
    return {'support':n,'suppressed':n<=4}


def placebo(D,seed,a,d,x,g):
    result={'reportable':0,'fraction_excluding_zero':None}
    if g.sum() <= 4 or not d[a].sum():
        return result
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261204,905,seed])))
    pool=np.flatnonzero(a)
    outside=0
    # Batch columns through the frozen weighted-sum operator.
    for _ in range(10):
        values=[]
        for _ in range(20):
            group=np.zeros(len(a),bool)
            group[rng.choice(pool,size=int(g.sum()),replace=False)]=True
            values.append(x*(group-d[group].sum()/d[a].sum()*a))
        sums,counts=D.sums(np.column_stack(values))
        for draws in (sums/counts).T:
            band,_=dr.strict_band(draws,'A95')
            if band is not None:
                result['reportable']+=1
                outside+=int(band[0]>0 or band[1]<0)
    result['fraction_excluding_zero']=bound_ratio(outside,result['reportable'])
    return result


def summaries(D,data):
    union_a=np.logical_or.reduce([r[1] for r in data])
    union_g=np.logical_or.reduce([r[3] for r in data])
    result={'A':cell(union_a),'G':cell(union_g),'passing':len(data)}
    if not union_g.any() and all(r[4] is not None for r in data):
        result['grouping_note']='分组无区分力'
    if union_a.sum()>4:result['violations']=0
    for name,idx in [('A',1),('G',3)]:
        row=result[name]
        if row['suppressed']:
            continue
        contributions=np.mean([r[0]*r[idx][:,None] for r in data],axis=0)
        denom=sum(r[2][r[idx]].sum() for r in data)
        row['per_mm']=[bound_ratio(v,denom) for v in contributions.sum(axis=0)*len(data)]
        row['contribution']=[banded(D,col) if name=='A' else dr.point_mean(col)[0] for col in contributions.T]
    if result['G']['suppressed'] or result['A']['suppressed'] or any(r[4] is None for r in data):
        result['V']=None
    else:
        v=np.mean([r[0]*(r[3]-r[4]*r[1])[:,None] for r in data],axis=0)
        result['V']=[banded(D,col) for col in v.T]
    return result


def interpretation(pooled,j):
    if pooled.get('grouping_note'):return None
    if pooled['A']['suppressed']:return None
    b=pooled['A']['contribution'][j]['A95']
    if b is None:return None
    if b[0]<=0:return ['出手场景的选择净贡献尚未确立为正','出手场景的超出修正净贡献尚未确立为正'][j]
    if pooled['V'] is None:return None
    v=pooled['V'][j]['A95']
    if v is None:return None
    if v[0]<=0<=v[1]:
        return [['数据不能区分高于或低于该比例参照。','相对 N6 的净收益贡献与该比例参照的差异方向未定。'][j],(v[1]-v[0])/2]
    if v[0]>0:
        return ['按所登记的种子合并方式，大位移组的选择净收益贡献高于按其位移份额分配的参照。','在选择出手的场景内，大位移组相对 N6 的净收益贡献高于按选择位移份额分配的参照。'][j]
    return ['大位移组的选择净收益贡献低于该比例参照。','在选择出手的场景内，大位移组相对 N6 的净收益贡献低于该比例参照。'][j]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('config',type=Path)
    parser.add_argument('--root',type=Path,default=REHEARSAL,choices=[REHEARSAL, Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')])
    args=parser.parse_args()
    check(digest(args.config)=='1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1','config')
    cfg=json.loads(args.config.read_bytes())
    ref=json.loads((args.root/'joint/READINGS.json').read_bytes())
    seeds=ref['census']['passing']
    if not seeds:
        print(json.dumps({'passing':0}));return
    data=[]; rows={}; first=None
    for seed in seeds:
        ids,x,a,d,flags=scene_data(args.root,seed,cfg)
        if first is None:
            first=ids;D=dr.Draws(dr.build_matrix(len(ids)))
        check(ids==first,'scenario identity')
        cut,g,sigma=grouping(a,d)
        violations=int(np.count_nonzero(a & (np.abs(x[:,0])>d+1e-6)))
        if a.sum()>4:
            print(json.dumps({'seed':seed,'constraint_violations':violations,'direction':direction(a,d,g,cut) if g.sum()>4 else None}),flush=True)
        check(not violations,'displacement bound')
        check(direction(a,d,g,cut),'group direction')
        record=(x,a,d,g,sigma); data.append(record)
        row=summaries(D,[record])
        if not row['A']['suppressed']:row['cut_mm']=cut
        if not row['G']['suppressed']:row.update(pi=bound_ratio(g.sum(),a.sum()),sigma=sigma)
        row['cells']={}
        for u in (0,1):
            for v in (0,1):
                mask=a & (flags[:,0]==u) & (flags[:,1]==v)
                c=cell(mask);row['cells'][f'{u},{v}']=c
                if not c['suppressed']:
                    total=x[mask].sum(axis=0)
                    c.update(count_share=bound_ratio(mask.sum(),a.sum()),distance_share=bound_ratio(d[mask].sum(),d[a].sum()),contribution=(total/len(ids)).tolist(),per_mm=[bound_ratio(z,d[mask].sum()) for z in total])
        rows[seed]=row
    result={'seeds':rows,'interval_label':'描述性 95% 带；以通过的 checkpoint 为条件，假定场景彼此独立。'}
    if len(seeds)>=2:
        result['pool']=summaries(D,data)
    if len(seeds)>=2 and len(first)>4:
        pooled=np.mean([r[0] for r in data],axis=0)
        error=anchor(D,pooled,ref['endpoints'])
        print(json.dumps({'anchor_max_abs_mm':error}),flush=True)
        check(error<=1e-9,'anchor')
        result['reading']=[interpretation(result['pool'],j) for j in range(2)]
    for seed,(x,a,d,g,sigma) in zip(seeds,data):
        rows[seed]['placebo']=placebo(D,seed,a,d,x[:,0],g) if g.sum()>4 else cell(g)
    print(json.dumps(result,allow_nan=False,ensure_ascii=False),flush=True)
    if args.root==REHEARSAL and len(seeds)>=2 and len(first)>4:
        negative=pooled.copy();negative[:,0]*=-1
        check(anchor(D,negative,ref['endpoints'])>1e-9,'sign mutation survived')
        print('negative_a: anchor rejected',flush=True)
        shifted=sum(np.count_nonzero(r[1] & (np.abs(r[0][:,0])>np.roll(r[2],1)+1e-6)) for r in data)
        check(shifted>0,'alignment mutation survived')
        print('negative_b: shifted ledger displacement rejected',int(shifted),flush=True)
        wrong=[]
        for x,a,d,g,sigma in data:
            mask=np.zeros_like(g);active=np.flatnonzero(a)
            mask[active[np.argsort(d[a],kind='stable')[:g.sum()]]]=True
            wrong.append(direction(a,d,mask,grouping(a,d)[0]))
        check(not all(wrong),'group mutation survived')
        print('negative_c: group direction rejected',flush=True)
        original=dr.MATRIX_SEED
        try:
            dr.MATRIX_SEED=original+1
            altered=dr.Draws(dr.build_matrix(len(first)))
        finally:dr.MATRIX_SEED=original
        check(anchor(altered,pooled,ref['endpoints'])>1e-9,'matrix mutation survived')
        print('negative_d: anchor band rejected',flush=True)


if __name__=='__main__':
    main()
