"""Stand-in comparison. Opens three STAND-IN handoffs of this line only: run a, run b (cuda:0) and the CL1273 one (cpu).
Prints and stores counts and digests; no label, no truth file, no threshold, no decision. CPU only.
A sealed stand-in directory and file have mode 0: each is opened for the owner, read once and set back to its recorded mode."""
import hashlib,json,os,stat,sys
from pathlib import Path as P
import numpy as np
R=P('/home/thsxw/cl788/wfpdiff_cuda_standin')
C='/home/thsxw/cl788/wf1206/code'
OLD=P('/home/thsxw/cl788/cl1273_standin')
KEY='20261006'
FRACTIONS=(10,20,50)
OLD_PUBLIC='1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def open_sealed(folder,want):
    """Read HANDOFF.bin of one sealed stand-in folder; always restore both modes; the digest must be the public one."""
    f=folder/'HANDOFF.bin'
    d0=stat.S_IMODE(os.stat(folder,follow_symlinks=False).st_mode)
    check(d0==0,'sealed folder mode')
    os.chmod(folder,0o500)
    try:
        f0=stat.S_IMODE(os.stat(f,follow_symlinks=False).st_mode)
        check(f0==0,'sealed file mode')
        os.chmod(f,0o400)
        try:raw=f.read_bytes()
        finally:os.chmod(f,f0)
        check(stat.S_IMODE(os.stat(f).st_mode)==f0,'file mode not restored')
    finally:os.chmod(folder,d0)
    check(stat.S_IMODE(os.stat(folder).st_mode)==d0,'folder mode not restored')
    check(sha(raw)==want,'handoff digest')
    return raw
def same(x,y):
    return x.dtype==y.dtype and x.shape==y.shape and np.ascontiguousarray(x).tobytes()==np.ascontiguousarray(y).tobytes()
def flat(o,at=''):
    if type(o) is dict:
        out={}
        for k in o:out.update(flat(o[k],at+'/'+str(k) if at else str(k)))
        return out
    return {at:json.dumps(o)}
def keydiff(a,b):
    a,b=flat(a),flat(b)
    return sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))
def section2(x,y):
    """Every sealed field outside pdiff.* : C-med, N6, N6-1se, S, M1/M2 references and both candidate tables."""
    kx,ky=[sorted(k for k in z if not k.startswith('pdiff.')) for z in (x,y)]
    differ=sorted(set(kx)^set(ky))+[k for k in kx if k in y and not same(x[k],y[k])]
    return dict(fields=len(kx),differing=differ,identical=not differ and len(kx)>0)
# next two functions: verbatim from apply/actions.py 6508c241
def quintiles(scores, excess):
    replaceable = excess > 0
    support = replaceable & np.isfinite(scores)
    q = np.full(len(scores), -1, dtype=np.int8)
    counts = np.zeros((5, 3), dtype=np.int64)
    band = np.where(replaceable, np.searchsorted([19, 44], excess, side='left'), -1)
    cuts = np.quantile(scores[support], [.2, .4, .6, .8], method='linear') if support.any() else None
    if cuts is not None:
        q[support] = np.searchsorted(cuts, scores[support], side='left') + 1
        np.add.at(counts, (q[support] - 1, band[support]), 1)
    return {'cuts': cuts, 'quintile': q, 'L_band': band, 'counts': counts,
            'unavailable': int(np.sum(replaceable & ~support)),
            'status': ('empty' if cuts is None else 'degenerate' if np.ptp(scores[support]) == 0 else 'defined')}
def pdiff_scores(arrays, features, pc):
    import torch

    values = features[:, :20].copy()
    finite = np.isfinite(values).all(axis=1)
    constant = arrays['pdiff.const_mask'].astype(bool)
    standardizer = pc.Standardizer(arrays['pdiff.mean'], arrays['pdiff.sd'], constant)
    net = pc.make_net(20, 0)
    state = {key.removeprefix('pdiff.state.'): torch.from_numpy(value.copy())
             for key, value in arrays.items() if key.startswith('pdiff.state.')}
    net.load_state_dict(state, strict=True)
    net.eval()
    result = np.full(len(values), np.nan)
    with torch.inference_mode():
        result[finite] = net(torch.from_numpy(standardizer.transform(values[finite]))).numpy().astype(np.float64) * 100.0
    return result
def top(scores,keys,percent):
    """Highest score first, ties by window ID in UTF-8 byte order; the first len*percent//100 rows."""
    check(np.isfinite(scores).all(),'nonfinite score')
    order=sorted(range(len(scores)),key=lambda i:(-float(scores[i]),keys[i].encode('utf-8')))
    return set(order[:len(order)*percent//100])
def section4(new,old,features,excess,keys,pc):
    states=sorted(k for k in new if k.startswith('pdiff.state.'))
    check(len(states)==8 and states==sorted(k for k in old if k.startswith('pdiff.state.')),'state keys')
    per={k:float(np.max(np.abs(new[k].astype(np.float64)-old[k].astype(np.float64)))) for k in states}
    s1,s0=pdiff_scores(new,features,pc),pdiff_scores(old,features,pc)
    q1,q0=quintiles(s1,excess),quintiles(s0,excess)
    out=dict(windows=len(keys),weight_max_abs_difference=max(per.values()),weight_max_abs_difference_by_tensor=per,
             quintile_status=[q1['status'],q0['status']],quintile_membership_differs=int(np.sum(q1['quintile']!=q0['quintile'])))
    for pct in FRACTIONS:
        a,b=top(s1,keys,pct),top(s0,keys,pct)
        out['top%d'%pct]=dict(selected=len(a),windows_only_in_one_side=len(a-b),symmetric_difference=len(a^b))
    out['standardizer_and_seeds_identical']=all(same(new[k],old[k]) for k in ('pdiff.mean','pdiff.sd','pdiff.const_mask','pdiff.seed','pdiff.init_seed','pdiff.n_updates'))
    return out
def main():
    check(sys.flags.isolated and os.environ['CUDA_VISIBLE_DEVICES']=='','policy')
    h,ha,hb=sys.argv[1:4]
    raw=(R/(KEY+'.json')).read_bytes()
    check(sha(raw)==h,'binding')
    b=json.loads(raw)
    check(b['mode']=='standin','scope')
    old_public=(OLD/KEY/'public'/('standin1273_'+KEY)/'RECEIPT.json').read_bytes()
    check(sha(old_public)==OLD_PUBLIC,'CL1273 receipt')
    ho=json.loads(old_public)['handoff_sha256']
    sys.path[:0]=[C]+[C+'/frozen/'+x for x in ('cl259','cl162v12','cl131','wfledger')]
    from cl449 import seal,inputs
    from cl162 import core as PC,features_v1 as FV
    from wfledger import ledger as LG,history as HC
    data={n:open_sealed(folder/'sealed'/('s'+KEY),want) for n,folder,want in (('a',R/'run_a',ha),('b',R/'run_b',hb),('cpu',OLD/KEY,ho))}
    parsed={n:seal.parse(x) for n,x in data.items()}
    for n,(meta,_) in parsed.items():
        check(meta['identity']['mode']=='standin' and meta['identity']['standin']==dict(family='A',label_seed=1273),'stand-in identity '+n)
    ident={n:meta['identity'] for n,(meta,_) in parsed.items()}
    A,B,O=(parsed[n][1] for n in ('a','b','cpu'))
    out=dict(binding=h,handoff_sha256=dict(a=ha,b=hb,cpu_cl1273=ho),bytes_length={n:len(x) for n,x in data.items()})
    out['P4_two_launches_identical_bytes']=data['a']==data['b']
    out['P4_fields_differing']=sorted(k for k in set(A)|set(B) if k not in A or k not in B or not same(A[k],B[k]))
    out['P5_section2_against_cpu']=section2(A,O)
    out['identity_keys_differing_from_cpu']=keydiff(ident['a'],ident['cpu'])
    lf=inputs.LabelFree(PC,FV,LG,HC,b,int(KEY))
    X20=np.ascontiguousarray(lf.F0[:,:20])
    keys=[lf.dev.window_id[int(k)] for k in lf.r_idx]
    for n in ident:
        t=ident[n]['pdiff_training']
        check(t['x20_sha256']==sha(X20.tobytes()) and t['window_ids_sha256']==sha('\n'.join(keys).encode('utf-8')) and t['rows']==len(keys),'feature table '+n)
    import torch
    torch.set_num_threads(4)
    out['section4_cuda_a_against_cpu']=section4(A,O,lf.F0,lf.dev.L[lf.r_idx],keys,PC)
    with (R/'RESULT.json').open('x') as f:json.dump(out,f,sort_keys=True)
    print(json.dumps(out,indent=1,sort_keys=True))
if __name__=='__main__':main()
