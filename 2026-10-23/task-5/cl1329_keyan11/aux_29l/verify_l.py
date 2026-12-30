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
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3708": [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3710": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "3711": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "3712": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import importlib,sys
from dataclasses import replace
import numpy as np
which=sys.argv[1]
nd,ab,wf=(which==t for t in ('nd','ab','wf'))
model,request_id={'nd':('NDPNet',3710),'ab':('AutoBot',3711),'wf':('Wayformer',3712)}[which]
core=[1641,1714,5125,1939,5124,5123,3709]
addon=[] if nd else [5121,3708]
pins=core+addon+[request_id]
def file(i):return T/ref[str(i)][0]
for i in pins:
    raw(i)
    sys.path.insert(0,str(file(i).parent))
mods={}
for i in pins:
    m=importlib.import_module(file(i).stem)
    ck('load '+str(i),Path(m.__file__).resolve(),file(i).resolve())
    mods[i]=m
P,E,K,C=mods[request_id],mods[3709],mods[5123],mods[5124]
ck('cell',P.MODEL,model)
def manifest(use):
    ids=core+(addon if use else [])
    members={file(i).name:ref[str(i)] for i in ids}
    ck('exact package '+str(use),P.required(use)==members,True)
    return {file(i).name:file(i).read_bytes() for i in ids}
base=manifest(False)
full=base if nd else manifest(True)
n=5858
keys=tuple('fabricated-'+str(n-i) for i in range(n))
seeds=('20261006','20261007','20261008')
gates=(True,False,True)
ids=('art-A','art-B','art-C')
def table(bad=False):
    d=np.tile(np.arange(n),(3,1))
    d[1]=np.arange(n-1,-1,-1)
    d[2,1]=0
    if bad:d[0,0]=1
    d.flags.writeable=False
    return d
def header():
    return E.Header('test-only',model,'mock-v','mock-order','mock-draw',seeds,gates,ids,table(),None if nd else keys)
def simple_rejection(label,fn,reason):
    try:fn()
    except ValueError as err:ck(label,str(err),reason)
    else:ck(label,'accepted',reason)
def verify(change='',reject=None,partial=False):
    print('CASE',model,change or ('partial' if partial else 'joint'),flush=True)
    dst,src=header(),header()
    if change=='version':src=replace(src,version='different')
    if change=='draw':src=replace(src,draws=table(True))
    if change=='seedgate':src=replace(src,passed=(True,True,True))
    if change=='no-order':dst,src=replace(dst,keys=None),replace(src,keys=None)
    native=not nd and not partial
    members=dict(full if native else base)
    if change=='byte':members['entry29l.py']+=b' '
    allowed=P.FIELDS
    if change=='scope':allowed=allowed|{'extra-column'}
    held=P.FIELDS
    if partial:
        held=held-{'F0-29.N6_abstain','S_F0_action_row','window_quantities.H_top1','b7.row[3]'}
    fields=held-{'window_quantities.H_top1','b7.row[3]'}
    calls=[];hits=[0,0,0];saved=[];shared=[];grants=[]
    kw=dict(members=members)
    if nd:kw['publish_order']=shared.append
    if native:
        adapter=mods[3708]
        kw['existing']=adapter.Existing(E._bound(dst,dst.keys),adapter.FIELD[model],
            'm' if change=='unit' else 'mm',adapter.DEFINITION,'held-in-same-decoded-buffer')
    if ab and partial:
        axis=E._bound(dst,keys[::-1] if change=='group' else keys)
        kw['support']=K.Masks(axis,np.isin(np.arange(n),[1,2]),np.arange(n)==0)
    def confirm(a,b,it,req,have):
        grants.append(1)
        return (change!='permit' and a is dst and b is src and req==allowed and have==held
                and it==(('A25','A26','A27') if ab else ('A25','A27')))
    def values(i,j):
        return ( (12 if j==1 else 6) if i==0 else 0,
                  2 if i<2 else 0, 2 if i==0 else 0, 8 if i==0 else 4 if i==1 else 0)
    def count(i):return i+1 if i<3 else 0
    def make(j):
        order=range(n) if nd and j==0 else range(n-1,-1,-1)
        counts={key:((count(i),int(i<3)) if nd else count(i)) for i,key in enumerate(keys)}
        def rows():
            for i in order:
                hits[j]+=1
                key=keys[0] if change=='duplicate' and j==0 and i==1 else keys[i]
                x,y,z,h=values(i,j)
                b=16
                if nd:
                    f=dict(C_eval=b,S=x+b,N6=y+b,W1=x,W4=y,W2=x-y,
                           other_totals={'CG|F0':z+b},S_abstain=not x)
                    if not partial:f['N6_abstain']=not y
                    yield {'id':key,'fold':C.fold_of(key),'F0-29':f}
                elif ab:
                    r=dict(scenario_id=key,fold=C.fold_of(key),C_eval_minus_S0_mm=b,
                        S_F0_increment_mm=x,N6_F0_increment_mm=y,S_F0_total_mm=x+b,
                        N6_F0_total_mm=y+b,CG_F0_total_mm=z+b,replaceable=int(i<3))
                    if not partial:r['S_F0_action_row']=0 if x else -1
                    if native:r['window_quantities']=dict(window_id=key,L_w=int(i<3),H_top1=h)
                    yield r
                else:
                    yield (key,int(i<3),None,h) if native else (key,int(i<3))
        if wf:
            class Stream:
                def __len__(self):return n
                def __iter__(self):return rows()
            a=np.zeros((n,18))
            for k,i in enumerate(order):a[k,2],a[k,12],a[k,1],_=values(i,j)
            payload=(Stream(),a,np.full(n,16))
        else:payload=rows()
        return seeds[j],gates[j],payload,counts
    def take(f):
        calls.append(f)
        ck('one source only',len(calls),1)
        ck('projection only',sorted(f),sorted(fields))
        return tuple(make(j) for j in range(3))
    def invoke():return P.dispatch(dst,src,allowed,held,take,confirm,saved.append,**kw)
    if reject:
        simple_rejection(change,invoke,reject)
        ck('take/keep/axis on refusal',(len(calls),len(saved),len(shared)),(int(change=='duplicate'),0,0))
        return
    ck('public return',invoke(),None)
    ck('grant/take/keep/order',(len(grants),len(calls),len(saved),len(shared)),(1,1,1,int(nd)))
    ck('stream rows',hits,[n]*3)
    if nd:
        axis=shared[0]
        ck('order fields',tuple(vars(axis)),('order_ref','draw_ref','keys','draw_ids','draws'))
        ck('first order unchanged',axis.keys==keys,True)
        ck('original table',(axis.draw_ids,np.array_equal(axis.draws,table())),(ids,True))
        if not partial:
            for m in ('AutoBot','Wayformer'):
                target=replace(header(),model=m,passed=(False,True,True),version='own-version')
                h=E.bind_order(target,axis)
                ck('order only '+m,(h.keys==keys,h.passed,h.version),(True,(False,True,True),'own-version'))
                simple_rejection('table identity '+m,lambda:E.bind_order(target,replace(axis,draw_ref='bad')),'order-draw_ref')
    out=saved[0]
    ck('output set',sorted(out),sorted(['A25','A27',E.TAG]+(['A26'] if ab else [])))
    a=out['A25']
    if partial and not wf:
        ck('flag absence',a,dict(missing=('F0-29.N6_abstain' if nd else 'S_F0_action_row',)))
    else:
        ck('A25 kind',(a['n'],a['comparator'],a['sources'],a['G_matched']),
           (n,'N6',('proxy' if wf else 'record','record' if nd else 'proxy'),False))
        for k,v in [('B_S',0),('D_I',4),('O_k',-2),('D_A',4),('S-k',2)]:
            ck(k,a[k]['point'],v/n)
        ck('multiplicity A25',a['S-k']['A95'],tuple(np.quantile([2/n,2/n,8/n],[.025,.975])))
    groups=out['A27']['layers']
    ck('layer n W2 S-CG',[(g['n'],g['W2']['point'],g['S-CG']['point']) for g in groups],[(1,4,4),(1,-2,0),(1,0,0)])
    ck('empty middle draw',groups[1]['W2']['invalid_draws'],1)
    if partial and not wf:
        ck('no missing rate inferred',groups[0]['rates']['N6' if nd else 'S'],dict(source='missing',rate=None))
    if ab:
        if partial:
            c=out['A26']
            ck('bound partition',(c['common']['n'],c['other']['n'],c['common_minus_other']['S-N6']['point']),(2,1,-5))
        else:ck('no group supplied',out['A26'],dict(missing='original-H-or-bound-same-set'))
    if native:
        ck('native ratio',out[E.TAG],dict(point=1/3,A95=tuple(np.quantile([1/3,1/3,1/2],[.025,.975])),invalid_draws=0))
    else:ck('no H',out[E.TAG],dict(missing='H_native_mm'))
bad=[('byte','member-bytes'),('scope','request-scope'),('permit','custody'),
     ('version','binding-version'),('seedgate','binding-passed'),('draw','binding-draws')]
bad+=([('duplicate','primary-order')] if nd else [('no-order','original-order-needed'),('unit','native-scale')])
if ab:bad.append(('group','axis-keys'))
verify()
verify(partial=True)
for change,reason in bad:verify(change,reason,change=='group')
for i in pins:raw(i)
print('joint and partial',2,'rejections',len(bad),'order-attachment rejections',2 if nd else 0)
print('RESULT: PASS')
