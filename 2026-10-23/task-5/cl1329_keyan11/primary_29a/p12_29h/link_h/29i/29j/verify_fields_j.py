from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3226": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "3230": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3235": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3237": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3250": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 "3259": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 "3260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3287": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3289": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "3463": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "3473": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py",
  "ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde"
 ],
 "3483": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "3484": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py",
  "0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1"
 ],
 "3485": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/profile_fields_j.py",
  "cf1e94722592d0fe3bfd77375e65e4c0ff7032e1d83ed035ac53d5aeda7a7fb6"
 ],
 "3486": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/menu_fields_j.py",
  "9cf54852b9f6c037e4e88b3c53c3356686ef44d61c96693a4d09f31adeea0fae"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import sys
from types import SimpleNamespace as NS
for i in ref:raw(i)
sys.path.insert(0,str(D.parent))
import packet_fields_j as packet
import training_j as tr
import ledger_fields_j as le
import profile_fields_j as pr
import menu_fields_j as me
import numpy as np
from fractions import Fraction as Q
for i,(p,h) in ref.items():
    mod=sys.modules.get(Path(p).stem)
    if mod is not None:ck('origin '+Path(p).name,Path(mod.__file__).resolve(),T/p)
def reject(label,fn,reason):
    try:fn()
    except ValueError as e:ck(label,str(e),reason)
    else:ck(label,'accepted',reason)
def xy(x,y=0):
    return np.tile(np.array([x,y],dtype=float),(30,1))
speed=np.array([2,3,7,9])
train=np.array([True,True,True,False])
z=np.zeros((4,30,2))
s=np.stack([xy(1)]*4)
u=np.stack([xy(k) for k in (1,1,-1,0)])
fit=tr.bind(u,z,z,s,z,s,speed,train)
ck('old and new membership',(tr.groups(speed,2).tolist(),tr.groups(speed,3).tolist()),([0,1,1,1],[0,1,2,2]))
ck('mutant high boundary',tr.groups(speed,3).tolist()==[0,1,1,2],False)
ck('ten fits',(len(fit.audit[2]),len(fit.audit[3]),fit.unresolved),(5,5,()))
ck('student instance',fit.student is s,True)
ck('same field inherited',all(np.array_equal(w['joint'][:,:-1],w['J']) and
    not w['joint'][:,-1].any() for w in (fit.weights,fit.fine)),True)
ck('two group training windows not groups',fit.audit[2]['V'].upper,Q(2,3))
ck('three group training windows',fit.audit[3]['V'].upper,Q(1,3))
ck('wrong equal groups',fit.audit[2]['V'].lower==Q(1,2),False)
cols=tr.split(z,z,s,z,s)
changed=u.copy();changed[-1]=xy(99)
other=tr.certify(changed,cols,speed,train,fit.weights,2)
ck('held target masked during certification',other==fit.audit[2],True)
alter={k:v.copy() for k,v in fit.weights.items()};alter['V'][0,-1]=0.
ck('one incorrect submitted weight',tr.certify(u,cols,speed,train,alter,2)['V'].within,False)
reject('stratum 10',lambda:tr.groups(np.array([10]),3),'strata')
# New fold seam: one packet only. Five distinct feature rows, no external fit or stored inputs.
def packet_case():
    n=5;ix=np.arange(n);fold=ix.copy();keys=tuple('s'+str(i) for i in ix)
    rec=tuple(NS(fold=int(i),positions=(1,),actions=('a',),delta=np.stack([xy(0)])) for i in ix)
    cell=NS(name='Wayformer',keys=keys,records=(rec,),live=tuple(range(n)))
    target=np.zeros((n,30,2));target.setflags(write=False)
    bank=tuple((k,'synthetic',target[i]) for i,k in enumerate(keys))
    def arm(own):
        return NS(act=np.zeros(n,dtype=bool),source=ix if own else np.full(n,-1),
            j=np.full(n,0 if own else -1),position=np.full(n,1 if own else -1),executed_position=np.full(n,-1),
            actions=('a' if own else None,)*n,move_mm=target,raw_mm=target,prior_mm=target,score=np.zeros(n))
    arms={k:arm(k!='Sdonor') for k in ('S','Sdonor','CG','N6','C')}
    p=NS(tag=packet.TAGS[0],outer=0,axis=keys,live=cell.live,fold=fold,keep=ix!=0,test=ix==0,
        train_idx=ix[1:],test_idx=ix[:1],x=np.repeat(ix[:,None],36,axis=1).astype(float),
        speed=np.array([0,2,3,7,8]),target_mm=target,u_mm=target,cal_mm=target,arms=arms,T=arm(False),R=arm(True),
        choices={k:dict(alpha=.1,lam=.1,tau=0.) for k in arms})
    packet.verify_wf(p)
    held,t=packet.fold_records(cell,bank,p,0,0,packet.stu.bank(97),packet.c.check_packet)
    ck('new fold keeps one student and both sets',(len(held),len(t.student),len(t.audit),held[0].donor,t.unresolved),
        (1,5,2,-1,()))
    ck('reverse and fine W distinct',set(('W3','fine_W'))<=set(held[0].loss),True)
    ck('drop fine key',set(('W3','fine_W'))<=set(held[0].loss)-{'fine_W'},False)
    p.choices['S']['tau']=-1.
    reject('only changed threshold',lambda:packet.verify_wf(p),'wf-metres-gate')
packet_case()
def make(seed,on):
    u=xy(0 if on else 1);zero=xy(0)
    r=pr.blocks.Row(seed,'b' if on else 'a',int(on),7 if on else 2,False,on,
        0,0,1,1,zero,zero,0.,0,not on,u,zero,zero,zero,0. if on else 1.,zero,zero,zero,u)
    loss=dict.fromkeys(('B','V','W','J','joint','F','CG','S','W1','W2','W3','fine_B','fine_V','fine_J','fine_joint','fine_W'),float(not on))
    loss.update(V=0.,joint=0.,S=0.)
    return NS(row=r,loss=loss,errors=(0.,)*6,student=zero,donor=0 if on else -1,
              same=on,donor_gate=False,t_gate=False)
held=tuple((make(j,False),make(j,True)) for j in range(3))
cell=NS(keys=('a','b'),live=(0,1))
out=NS(held=held,rows=tuple(it.row for row in held for it in row),unresolved=())
ids=np.tile(np.array([0,1],dtype=np.int64),(pr.N,1));ids[-1]=1
ids.setflags(write=False)
rep=pr.assess(cell,out,ids)
a=rep.fixed.point
ck('signed missing vs whole',tuple(a[k] for k in ('off_absent','off_menu','off_whole2','off_total','on_total')),(.5,0.,.5,.5,0.))
ck('student masks and paired change',(a['fv'],a['off_own'],a['change_A'],rep.fixed.draws[-1]['change_A']),(.5,0.,-.5,0.))
ck('zero denominators preserved',(rep.fixed.rho.undefined,rep.fixed.rho.band,rep.fixed.speed[0][1].undefined),(1,None,1))
ck('split minimum and denominator',(rep.lower,len(rep.points),len(rep.originals)),((.5,1999),2001,6))
ck('whole bound with donor absent',rep.points[0]['off'],(Q(1,2),Q(1,2)))
ck('all draw signed identities',all(d['off_total']==d['off_absent'] and
    d['off_menu']==d['off_swap']+d['off_own'] and d['fv']+d['refit']==d['D'] for d in rep.fixed.draws),True)
ck('separate endpoints',le.separate_lower([0]*30+[1]*1970,[1]*30+[0]*30+[1]*1940),(1,1940))
ck('wrong pooled minima',pr.q025([0]*60+[1]*1940)==1,False)
off=rep.originals[0,'low','off']
ck('off geometry',(off.second.change,off.second.aim,off.second.new,off.second.width,off.fifth[0][1].change),(1,1,1,0,1))
ck('weighted short width',pr.width(NS(mean=lambda t:(3*t[0]+t[1])/4),(Q(0),)*4,(Q(1),Q(0),Q(0),Q(0)),Q(0)),Q(3,2))
ck('wrong unweighted width',Q(3,2)==1,False)
reject('missing disguised as complete',lambda:pr.same_limit(Q(1),Q(1),0,0),'equal-support')
reject('subset replaces whole W2',lambda:pr.same_limit(Q(1),Q(0),1,0),'whole-W2')
reject('nonzero missing donor',lambda:le.row_terms(NS(**{**vars(held[0][0]),'donor_gate':True})),'missing-donor')
sign=le.contrasts(dict(B=9,V=7,W=7,J=8,joint=7,S=10,CG=11))
le.identities(sign)
ck('C uses B even when identities hold',sign['C'],-1)
ck('wrong baseline',sign['C']==11-10,False)
menu={i:xy(i) for i in range(1,9)}
scores={i:1.-abs(1-i) for i in menu}
reps=tuple(range(2,9))
def review(x,r=reps):return me.review(x,menu,r,reps,scores,0.,1)
q=review(xy(1))
ck('two oracles, still tie and contributions',(q.HA,q.HR,q.near,q.first,q.second,q.closed),(1.,0.,0,1.,0.,1))
reject('one substituted representative',lambda:review(xy(1),(1,)+reps[1:]),'rep-binding')
def axis(pair):return me.axis(xy(0,1),xy(1),{1:xy(0,1),2:xy(5)},{1:xy(0,-1)},pair)
v=axis((1,1))
ck('pre-gate projection and flip',v,(1.,2.,0.,2.,0.,-2.))
reject('post-gate substitution',lambda:axis((2,1)),'pre-gate-winners')
items={(j,k):((q,v) if k=='a' else (review(xy(0)),me.axis(xy(0),xy(1),menu,None,None)))
       for j in range(3) for k in cell.keys}
ans=me.ratios(cell,items,ids)
ck('ratios of sums, no imputation',(ans.point['Q'],ans.point['A0'],ans.undefined['Q'],ans.undefined['A0']),(0.,2.,1,1))
ck('wrong imputation',ans.draws[-1]['A0']==0.,False)
for i in ref:raw(i)
print('RESULT: PASS')
