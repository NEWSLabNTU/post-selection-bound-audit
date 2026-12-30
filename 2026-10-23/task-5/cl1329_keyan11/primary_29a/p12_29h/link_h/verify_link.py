from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
import sys,json
from dataclasses import replace
PINS=[
 [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/two_inputs.py",
  "5fef92d177f641320fa55fb782e6a9448fcbb1d0f0ee52524f9620d8dda52346"
 ]
]
def pins():
    for name,h in PINS:
        read(T/name,h)
pins()
import common_link as h, two_inputs as t
import numpy as np
for name,sha in PINS:
    f=T/name
    ck('loaded '+f.name,Path(sys.modules[f.stem].__file__).resolve(),f)

def reject(k,f,reason):
    try:f()
    except ValueError as e:actual=str(e)
    else:actual='not rejected'
    ck('REJECT '+k,actual,reason)

# Expected scene IDs, fold IDs, direct signal IDs, movement signal IDs, eligible IDs.
config={'AutoBot':(20,(0,1,2,3,4),(0,1,2),(2,3),(0,2,3,4)),
        'Wayformer':(36,(0,1,2,3,4,0),(1,3,4),(0,1,5),(0,1,2,3,5))}
worlds=('blank','direct','move','both')
ck('world order',h.WORLDS,worlds)

def altered(field,value,source=t.mock_fit):
    def stream(cell,bank):
        for tag,a,rows in source(cell,bank):
            if (tag,a)==('08',0):
                r=dict(rows[0])
                r[field]=value(r[field])
                rows=(r,)+rows[1:]
            yield tag,a,rows
    return stream

def test_rejections():
    name='AutoBot'
    cell=h.project(t.raw(name))
    view=t.test_view(name)
    bank=h.target_bank(cell,view,'both',t.toy_generate)
    reject('view',lambda:h.bind_view(cell,replace(view,name='F0-29')),'view')
    def cross(c,v,w):
        tag,n,world,rows=t.toy_generate(c,v,w)
        return tag,n,'move',rows
    reject('other world',lambda:h.target_bank(cell,view,'both',cross),'generator-scope')
    def wrong_anchor(c,v,w):
        tag,n,world,rows=t.toy_generate(c,v,w)
        k,p,y=rows[0]
        return tag,n,world,((k,'wrong',y),)+rows[1:]
    reject('pin',lambda:h.target_bank(cell,view,'both',wrong_anchor),'anchor')
    def probe(field,value):
        return tuple(h.align(cell,bank,altered(field,value)))
    reject('private copy',lambda:probe('target',lambda x:h._fixed(x)),'target-ref')
    reject('leak training',lambda:probe('train',lambda d:dict(d,full=True)),'train-outer')
    reject('leak utility',lambda:probe('utility',lambda d:dict(d,all_rows=True)),'utility-outer')
    reject('winner',lambda:probe('arms',lambda d:dict(d,pick=1)),'pick-score')
    reject('missing arm',lambda:h.assemble(cell,bank,altered('arms',lambda x:None),t.toy_weights),'missing-arms')
    def calibration_only(c,b):
        for tag,a,rows in t.mock_fit(c,b):
            yield tag,a,tuple(dict(r,arms=None) for r in rows)
    blocks=list(h.align(cell,bank,calibration_only))
    ck('calibration-only blocks and rows',(len(blocks),sum(len(x.windows) for x in blocks)),(15,75))
    def missing(c,b):
        w,extra=t.toy_weights(c,b)
        if b.a==0:extra.pop(0)
        return w,extra
    reject('lost held row',lambda:h.assemble(cell,bank,t.mock_fit,missing),'held-support')
    trace={}
    def failed(c,v,w):
        return cross(c,v,w) if w=='direct' else t.toy_generate(c,v,w)
    reject('isolated cell',lambda:h.four(lambda:t.raw(name),view,failed,t.mock_fit,t.toy_weights,
           lambda c,r:None,trace),'generator-scope')
    print('ISOLATED',json.dumps(trace,sort_keys=True))
    ck('failure trace',(trace['failure_class'],trace['stages']['total']['status'],
       trace['stages']['direct/generate']['status'],tuple(trace['stages'])),
       ('ValueError','failed','failed',('total','read','blank/generate','blank/fit','blank/downstream','direct/generate')))
    reject('stale report',lambda:h.four(None,None,None,None,None,None,trace),'new-report')

def test_one(name):
    width,folds,d,m,live=config[name]
    keys=tuple(name+'-key'+str(i) for i in range(len(folds)))
    view=t.test_view(name)
    report={}
    banks=[]; masks=[]; counts=[]; seen=[]
    def generate(c,v,w):
        seen.append(w)
        return t.toy_generate(c,v,w)
    def fit(c,bank):
        # Keep references for the identity and independence check only.
        banks.append(bank)
        return t.mock_fit(c,bank)
    def combine(c,b):
        masks.append((b.seed,b.a,b.live,b.held,b.weight_fit,b.training('full',2),b.training('sparse',2),
            b.selection('all_rows'),b.selection('menu'),tuple((r.key,r.fold,r.anchor) for r in b.windows),
            all(r.target is banks[-1][i][2] and not r.target.flags.writeable for i,r in enumerate(b.windows))))
        return t.toy_weights(c,b)
    def downstream(c,rows):
        # Same preparation used in paired_h, without sampling or fitting a plane.
        layout=h.blocks.prepare(rows)
        counts.append((len(c.columns),len(c.keys),len(rows),layout.scenes))
        return tuple((r.seed,r.scene,r.cg,r.s_on,r.u[0].tolist()) for r in rows)
    ans=h.four(lambda:t.raw(name),view,generate,fit,combine,downstream,report)
    print('METER',name,json.dumps(report,sort_keys=True,allow_nan=False))
    ck(name+' coverage',(tuple(seen),tuple(ans),len(banks)),(worlds,worlds,4))
    ck(name+' unique worlds',len({id(x[2]) for b in banks for x in b}),4*len(keys))
    ck(name+' downstream',counts,[(width,len(keys),len(live)*3,tuple(keys[i] for i in live))]*4)
    exp=[]
    for _ in worlds:
        for j in range(3):
            for a in range(5):
                held=tuple(i for i in live if folds[i]==a)
                rest=tuple(i for i in live if folds[i]!=a)
                allrows=tuple(i for i,f in enumerate(folds) if f!=a)
                train=tuple(i for i in allrows if folds[i]!=2)
                exp.append((j,a,live,held,rest,train,tuple(i for i in train if i in d),allrows,rest,
                         tuple((k,folds[i],name+'-anchor'+str(i)) for i,k in enumerate(keys)),True))
    ck(name+' outer x world',len(masks),60)
    ck(name+' complete fold supports and targets',masks==exp,True)
    for w,bank in zip(worlds,banks):
        groups,relayed=ans[w]
        expected=[]
        for i,(key,anchor,y) in enumerate(bank):
            a=i in d and w in ('direct','both')
            b=i in m and w in ('move','both')
            target={(False,False):(1000,500),(True,False):(1500,125),
                    (False,True):(1375,1000),(True,True):(1875,625)}[a,b]
            ck(name+' '+w+' target '+str(i),np.array_equal(y,np.tile(target,(30,1))),True)
            if i in live:expected.append((keys[i],a,b,[target[0]-1000,target[1]-500]))
        ck(name+' '+w+' forwarded',relayed==tuple((j,)+x for j in range(3) for x in expected),True)
        for group,idx in (('low',tuple(i for i in live if i<3)),('high',tuple(i for i in live if i>=3))):
            mass=sum((i in m) and w in ('move','both') for i in idx)
            gain=625*mass/len(idx)
            if not mass:
                ref=[(None,None,0.,0.)]*4
            else:
                ref=[(0.,0.,gain,gain),(.75,1.,0.,gain/2),(1.,0.,gain,0.),(6/7,1/3,2*gain/3,gain/2)]
            obs=groups[group]
            print('GROUP',name,w,group,'observed',obs,'expected',ref)
            ck('group size',len(obs),4)
            ck('group cells',all(len(row)==4 and all(x is None if y is None else x is not None
                    and abs(x-y)<=1.e-10 for x,y in zip(row,r)) for row,r in zip(obs,ref)),True)
    labels=['total','read']+[w+'/'+part for w in worlds for part in ('generate','fit','downstream')]
    stages=report['stages']
    ck(name+' meter labels',list(stages),labels)
    ck(name+' all phases recorded',all(s['end']>=s['start'] and s['tree_peak_rss_bytes']>0 and
       s['samples']>=2 and s['misses']==0 and s['seconds']>=0 and s['max_processes']>=1 and
       s['status']=='ok' for s in stages.values()) and report['resource_error'] is None,True)
    ck(name+' measured once',sum(s['seconds'] for k,s in stages.items() if k!='total')<=stages['total']['seconds'],True)
    return ans,report

test_rejections()
a,ra=test_one('AutoBot')
b,rb=test_one('Wayformer')
ck('cell isolation',a is not b and ra is not rb and ra['stages'] is not rb['stages'],True)
pins()
print('RESULT: PASS')
