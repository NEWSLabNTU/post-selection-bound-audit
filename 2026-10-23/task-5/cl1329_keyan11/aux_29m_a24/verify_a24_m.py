from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1630": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "2441": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "3988": [
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from dataclasses import replace
import sys, importlib
import numpy as np
for j in ref:
    raw(j)
    sys.path.insert(0,str((T/ref[j][0]).parent))
for j,(rel,h) in ref.items():
    p=T/rel
    mod=importlib.import_module(p.stem)
    ck('loaded '+j,Path(mod.__file__).resolve(),p.resolve())
import a24_m as v
from entry29l import Header
from cell_k import SEEDS, fold_of
from axis_nd import ordered_sha

def reject(name, expected, f):
    try: f()
    except ValueError as exc: observed=str(exc)
    else: observed='accepted'
    ck('single edit '+name,observed,expected)

def fixture(model,route,lock=False):
    n,l={'AutoBot':(14,1),'NDPNet':(2,4),'Wayformer':(31,1)}[model]
    k=n*l
    keys=('synthetic-A','synthetic-B','synthetic-off')
    gates=(True,True,True) if model=='Wayformer' else (True,False,True)
    # A,A,B and B,B,off. One exact, preassigned full table, no RNG.
    m=np.tile(np.array([[0,0,1],[1,1,2]],dtype='<i8'),(10000,1))
    m.flags.writeable=False
    h=Header('fixture',model,'v1',ordered_sha(keys),hashlib.sha256(m.tobytes()).hexdigest(),
             SEEDS,gates,tuple(range(20000)),m,keys)
    source=replace(h)
    ws=tuple(v.Window(key,fold_of(key),a<2,n,l if a<2 else 0,
             1+n+(n if model=='NDPNet' else 0)+(k if a<2 else 0),'layout-'+key)
             for a,key in enumerate(keys))
    scope=v.Scope(ws,2,route)
    packets=[]
    for s,(seed,passed) in enumerate(zip(SEEDS,gates)):
        rows=[]
        factor=(1,2 if gates[1] else 5,3)[s]
        for i,w in enumerate(ws):
            if i==2:
                rows.append(v.Row(w))
                continue
            idx=(0,)+tuple(range(n+1,n+1+k))
            first=(2,3)[i]
            stamp=(h.batch,h.model,h.version,seed,w.key,fold_of(w.key),w.menu_ref)
            err=np.full(k+1,1000.+factor)
            err[0]=1000.
            err[k if i==0 else 1]=1000.-factor*(k-1)*(1+i)
            if lock and i==0:
                err[k]=1000.+factor
                err[first]=1000.-factor*7
            errors=v.Field(stamp,idx,'error_mm',err)
            if route=='columns':
                reps=(0,first)+tuple(j for j in range(1,8) if j!=first)
                choice=v.Field(stamp,idx,'selection',v.Selection(first,reps,n+first))
            else:
                t=np.zeros((k+1,30,2))
                t[first,:,0]=2.
                choice=v.Field(stamp,idx,'top1_m',t)
            rows.append(v.Row(w,errors,choice))
        if model!='NDPNet' or s:rows.reverse()
        packets.append((seed,passed,rows))
    return h,source,scope,packets

def one_use(pack):
    return ((seed,gate,iter(rr)) for seed,gate,rr in pack)

def field_sample(t):
    return (t['n'],*[t[key]['point'] for key in ('greedy','locked_random','H','greedy_minus_random')],
            t['greedy_over_H'],t['random_over_H'],t['greedy_minus_random']['A95'],
            t['greedy_minus_random']['invalid_draws'])

for model,run,d in [('NDPNet',v.ndpnet,7),('AutoBot',v.autobot,13),('Wayformer',v.wayformer,30)]:
    # Analytic witness: the unique winning row is not the first. Inclusion
    # chance 6/d. The equally weighted active seeds have mean scale two.
    goal=(2,2*d,18.,3*d,2*d-18.,2/3,6/d,((4*d-48)/3,4*d-24),0)
    actual=[]
    for route in ('columns','top1'):
        a,b,c,p=fixture(model,route)
        out=run(a,b,c,one_use(p))
        ck(model+' '+route+' direct',field_sample(out),goal)
        actual.append(out)
    ck(model+' same two routes',actual[0],actual[1])
    a,b,c,p=fixture(model,'columns')
    keypos=0 if model=='NDPNet' else 2
    r=p[0][2][keypos]
    def edited(new):
        pp=list(p)
        rr=list(pp[0][2])
        rr[keypos]=new
        pp[0]=(*pp[0][:2],rr)
        return run(a,b,c,one_use(pp))
    err=r.errors
    sel=r.choice
    reject(model+' raw/block', 'block-size',lambda:edited(replace(r,window=replace(r.window,action_count=r.window.action_count+1))))
    reject(model+' native', 'physical-rows',lambda:edited(replace(r,errors=replace(err,rows=(1,)+err.rows[1:]))))
    reject(model+' compressed ordinal', 'locked-row',lambda:edited(replace(r,choice=replace(sel,value=replace(sel.value,first_row=sel.value.first)))))
    if model!='NDPNet': continue
    reject('fold','fold',lambda:edited(replace(r,window=replace(r.window,fold=(r.window.fold+1)%5))))
    reject('menu','menu-binding',lambda:edited(replace(r,window=replace(r.window,menu_ref='other'))))
    reject('wrong seed on error','field-source',lambda:edited(replace(r,errors=replace(err,stamp=(*err.stamp[:3],SEEDS[2],*err.stamp[4:])))))
    reject('legal order','physical-rows',lambda:edited(replace(r,choice=replace(sel,rows=(0,)+sel.rows[:0:-1]))))
    reject('repeat rep','rep-order',lambda:edited(replace(r,choice=replace(sel,value=replace(sel.value,reps=sel.value.reps[:-1]+(2,))))))
    reject('wrong eligibility','support-flag',lambda:edited(replace(r,window=replace(r.window,eligible=False))))
    reject('denominator','denominator',lambda:run(a,b,replace(c,denominator=3),one_use(p)))
    wrong=replace(a,draw_ref='wrong')  # one bad commitment even if both views share the header
    reject('non-original matrix','draw-commitment',lambda:run(wrong,wrong,c,one_use(p)))
    reject('draw id','binding-draw_ids',lambda:run(a,replace(b,draw_ids=b.draw_ids[::-1]),c,one_use(p)))
    reject('gate','seed-gate',lambda:run(a,b,c,one_use([(SEEDS[0],False,p[0][2])]+p[1:])))
    reject('wrong route','field-kind',lambda:run(a,b,replace(c,route='top1'),one_use(p)))
    reject('missing selection','field-kind',lambda:edited(replace(r,choice=None)))
    aa,bb,cc,pp=fixture(model,'top1')
    u=pp[0][2][0]
    def bad_top(field):
        pp[0][2][0]=replace(u,choice=field)
        return run(aa,bb,cc,one_use(pp))
    reject('mode is not trajectory','top1-frames',lambda:bad_top(replace(u.choice,value=u.choice.value[:,0,0])))
    reject('precision','top1-precision',lambda:bad_top(replace(u.choice,value=u.choice.value.astype(np.float32))))
    aa,bb,cc,pp=fixture(model,'columns',True)
    y=run(aa,bb,cc,one_use(pp))
    ck('locked row changes both sides',(y['greedy']['point'],y['locked_random']['point'],y['H']['point']),(21.,19.,21.))
for j in ref:raw(j)
print('RESULT: PASS')
