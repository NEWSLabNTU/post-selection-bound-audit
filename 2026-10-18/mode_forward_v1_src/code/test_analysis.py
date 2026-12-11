"""Synthetic tests for analysis.py (run before the freeze; output goes to tests/test_output.txt and is frozen)."""
import os,sys,io,json
sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
import analysis as A
LOG=[]
def ok(name,cond,detail=''):
    LOG.append(('PASS' if cond else 'FAIL')+'  '+name+('  '+str(detail) if detail!='' else ''))
    if not cond: raise SystemExit('\n'.join(LOG))

rng=np.random.default_rng(0)
# 1. weighting operators
v=[1.,2.,3.,10.]; g=['a','a','a','b']
ok('W recording-equal',abs(A.W(v,g)-(2+10)/2)<1e-15,A.W(v,g)); ok('W_win window-equal',abs(A.Wwin(v)-4.0)<1e-15)
ok('W of zeros kept in denominator',abs(A.W([0.,3.,0.,6.],['a','a','b','b'])-2.25)<1e-15)
# 2. signed rule and labels
G=np.array([1.,1.,1.,1.]); X=np.array([.9,.8,.7,.8]); Y=G-X; gg=['a','a','b','b']
r=A.signed_rule(X,Y,G,gg,'recording_equal',[0.7,0.9]); ok('label X为主',r['label']=='X为主' and r['notes']==[],r)
r=A.signed_rule(Y,X,G,gg,'recording_equal',[0.1,0.3]); ok('label Y为主 (ratio<=1/3)',r['label']=='Y为主',r['ratio_X'])
r=A.signed_rule(G*.5,G*.5,G,gg,'recording_equal',[0.2,0.7]); ok('label 两项都有 + 区间跨越分界',r['label']=='两项都有' and '区间跨越分界' in r['notes'],r)
r=A.signed_rule(np.array([2.,2.,1.,1.]),np.array([-1.,-1.,0.,0.]),G,gg,'recording_equal'); ok('label sign cancellation (W(Y)<0)',r['label']=='存在符号抵消' and r['W_Y']<0,r)
Xc=np.array([3.,-1.,3.,-1.]); Yc=G-Xc
r=A.signed_rule(Xc,Yc,G,gg,'window_equal'); ok('A = W(|X|+|Y|)/W(G); W(Y)=0 still labelled',abs(r['A']-4.0)<1e-12 and r['label']=='X为主' and '窗口层面抵消明显' in r['notes'],r)
Xd=np.array([2.,0.,1.5,0.]); Yd=np.array([-1.,1.,-.5,1.])   # W(X)=0.875>=0, W(Y)=0.125>=0, A=(3+1+2+1)/4=1.75
r=A.signed_rule(Xd,Yd,G,gg,'window_equal'); ok('A>1.5 note when labelled',r['label']=='X为主' and '窗口层面抵消明显' in r['notes'],r)
ok('exact 2/3 boundary is X为主',A.signed_rule(np.full(4,2/3),np.full(4,1/3),G,gg,'window_equal')['label']=='X为主')
# 3. identity and same-slot decomposition on synthetic 16-slot outputs
gt=np.cumsum(rng.normal(size=(30,2)),0)
Y0=gt[None]+rng.normal(scale=2,size=(16,30,2)); perm=rng.permutation(16)
Ya=Y0[perm]+rng.normal(scale=1e-3,size=(16,30,2))      # S_a slot j carries S0 slot perm[j]
top0=np.argsort(-rng.normal(size=16))[:6]; topa=np.argsort(-rng.normal(size=16))[:6]
d=A.wf_pair(Y0,top0,Ya,topa,gt)
ok('identity G=R+Sh',abs(d['G']-(d['R']+d['Sh']))<=1e-12); ok('identity G=R_geo+Sh_geo',abs(d['G']-(d['R_geo']+d['Sh_geo']))<=1e-12)
# 4. Hungarian recovers a known permutation
C=A.pair_cost(Y0,Ya); col=A.hungarian(C); inv=np.empty(16,int); inv[col]=np.arange(16)
ok('Hungarian recovers permutation',np.array_equal(inv,perm),(inv,perm))
ok('jhat = perm[m1]',d['jhat']==perm[int(topa[0])])
ok('identity fraction matches fixed points',abs(d['q']-np.mean(perm==np.arange(16)))<1e-15)
d=A.wf_pair(Y0,top0,Y0.copy(),top0,gt); ok('identical outputs: q=1, d2_hit=1, G=0, s=0',d['q']==1 and d['d2_hit']==1 and d['G']==0 and d['s']==0 and d['dstar']==0)
ok('identical outputs: top6 unchanged, minADE not from outside',d['top6_changed']==0 and d['minade_from_outside']==0)
# same-slot shift: S_a slot m1 = S0 slot m1 moved; slot change: S_a top1 is another S0 slot unchanged
top_a=np.array([int(top0[1])]+[int(x) for x in top0 if x!=top0[1]][:5])
d=A.wf_pair(Y0,top0,Y0.copy(),top_a,gt)
ok('pure slot change: Sh=0, R=G, s=1',d['s']==1 and abs(d['Sh'])<1e-15 and abs(d['R']-d['G'])<1e-15)
Ys=Y0.copy(); Ys[top0[0]]=gt; d=A.wf_pair(Y0,top0,Ys,top0,gt)
ok('pure same-slot shift: R=0, Sh=G',d['s']==0 and d['R']==0 and abs(d['Sh']-d['G'])<1e-15 and d['G']>0)
# minADE from outside S0 top-6
outside=[j for j in range(16) if j not in set(top0.tolist())][0]; Yo=Y0.copy(); Yo[outside]=gt
topo=np.array([outside]+top0[:5].tolist()); d=A.wf_pair(Y0,top0,Yo,topo,gt)
ok('minADE contribution from outside S0 top-6',d['minade_from_outside']==1 and d['top6_changed']==1)
# 5. bootstrap: valid case, invalid handling and the >100 rule
b=A.bootstrap_ratio([1.,1.,2.,2.],[2.,2.,4.,4.],['a','a','b','b']); ok('bootstrap constant ratio',b['invalid']==0 and abs(b['interval'][0]-.5)<1e-12 and abs(b['interval'][1]-.5)<1e-12,b)
gr=[str(i) for i in range(10)]; den=[1.]*9+[-100.]
b=A.bootstrap_ratio([1.]*10,den,gr); ok('bootstrap invalid > 100 -> no interval',b['invalid']>100 and b['interval'] is None and b['no_interval_reason'],b)
den=[1.]*39+[-9.]; gr=[str(i) for i in range(40)]
b=A.bootstrap_ratio([1.]*40,den,gr); ok('bootstrap few invalid dropped, interval kept',0<b['invalid']<=100 and b['interval'] is not None and b['valid']+b['invalid']==2000,b)
b1=A.bootstrap_ratio([1.,3.,2.,5.],[2.,4.,4.,6.],['a','b','c','d']); b2=A.bootstrap_ratio([1.,3.,2.,5.],[2.,4.,4.,6.],['a','b','c','d'])
ok('bootstrap deterministic (seed 20261019)',b1==b2)
# 6. stability verdict rules through wf_analysis on a synthetic file
def synth(nW=30,shuffle=False,s1=True):
    Z={k:[] for k in ['fwd_type','fwd_window','fwd_draw','J_top1','J_minADE6','J_stored_top1','scores','yhat','raw','top6','ret6']}
    win_sid=[];win_rec=[];gts=[];rows=[]
    for w in range(nW):
        gt=np.cumsum(rng.normal(size=(30,2)),0); Y0=gt[None]+rng.normal(scale=2,size=(16,30,2)); a0=A.ade_many(Y0,gt)
        sc0=rng.normal(size=16).astype(np.float32); sc0[int(np.argmax(a0))]=sc0.max()+1   # S0 top-1 = worst slot
        t0=np.argsort(-sc0,kind='stable')[:6]
        Ya=Y0.copy(); sca=sc0.copy()
        if s1: sca[int(np.argmin(a0))]=sc0.max()+1                                       # S_a top-1 = best S0 slot
        if shuffle: Ya=Ya[rng.permutation(16)]
        ta=np.argsort(-sca,kind='stable')[:6]; aa=A.ade_many(Ya,gt)
        if float(a0[t0[0]]-aa[ta[0]])<=0: Ya[ta[0]]=gt+0.01
        win_sid.append('s%03d'%w); win_rec.append('r%d'%(w%7)); gts.append(gt); rows.append(dict(sid='s%03d'%w,recording='r%d'%(w%7)))
        for kind,dr,Y,sc,tp in [('S0',0,Y0,sc0,t0),('oracle',0,Ya,sca,ta)]+[('random',q,Y0,sc0,t0) for q in (1,2,3)]:
            raw=np.concatenate([Y,np.zeros((16,30,3))],-1).astype(np.float32)
            Z['fwd_type'].append(kind);Z['fwd_window'].append(w);Z['fwd_draw'].append(dr);Z['scores'].append(sc);Z['yhat'].append(raw[...,:2]);Z['raw'].append(raw)
            Z['top6'].append(tp);Z['ret6'].append(raw[tp,:,:2]);Z['J_top1'].append(A.ade(raw[tp[0],:,:2],gt));Z['J_minADE6'].append(float(A.ade_many(raw[tp,:,:2],gt).min()))
            Z['J_stored_top1'].append(Z['J_top1'][-1])
    Z={k:np.array(v) for k,v in Z.items()}; Z['fwd_type']=Z['fwd_type'].astype('<U8')
    Z.update(win_sid=np.array(win_sid),win_rec=np.array(win_rec),gt_xy=np.array(gts),G_stored=np.array([float(Z['J_top1'][5*w]-Z['J_top1'][5*w+1]) for w in range(nW)]))
    return Z,rows
r1={'weightings':{'recording_equal':{'P_gap':.8},'window_equal':{'P_gap':.7}},'bootstrap':{'P_gap':{'interval':[.7,.9]}}}
Z,rows=synth(); o,_=A.wf_analysis(Z,rows,r1)
ok('stable reorder: d1=1, d2=1, verdict 支持',o['stability']['d1']==1 and o['stability']['d2']==1 and o['stability']['verdict']=='支持',o['stability']['verdict'])
ok('stable reorder: X为主 (pure reorder, R=G)',o['main']['recording_equal']['label']=='X为主',o['main']['recording_equal'])
ok('random draws identical to S0: W(D)=0',abs(o['descriptives']['random']['recording_equal']['W_D'])<1e-15)
Z,rows=synth(shuffle=True); o,_=A.wf_analysis(Z,rows,r1)
ok('shuffled slots: verdict 不支持',o['stability']['verdict']=='不支持' and o['stability']['d1']<.8,o['stability']['d1'])
Z,rows=synth(nW=12); o,_=A.wf_analysis(Z,rows,r1)
ok('fewer than 20 s=1 windows: d2 样本不足 -> 不支持',o['stability']['d2_status']=='样本不足' and o['stability']['verdict']=='不支持')
Z,rows=synth(); o,pw=A.wf_analysis(Z,rows,r1); json.dumps(o,ensure_ascii=False,allow_nan=False)
ok('WF output JSON-serialisable (allow_nan=False) and per-window rows',len(pw)==30)
# SF synthetic file through sf_analysis
nW=25; Zs={k:[] for k in ['fwd_type','fwd_window','fwd_draw','J_top1','ret','latent']}; gts=[]; Gs=[]; sids=[]; recs=[]
for w in range(nW):
    gt=np.cumsum(rng.normal(size=(30,2)),0); y0=gt+rng.normal(scale=.5,size=(30,2)); z0=rng.normal(size=8)
    gts.append(gt); sids.append('s%03d'%w); recs.append('r%d'%(w%5))
    for kind,dr in [('S0',0),('oracle',0),('random',1),('random',2),('random',3)]:
        y=y0 if kind=='S0' else (0.5*(y0+gt) if kind=='oracle' else y0+rng.normal(scale=.1,size=(30,2)))
        Zs['fwd_type'].append(kind);Zs['fwd_window'].append(w);Zs['fwd_draw'].append(dr);Zs['ret'].append(y.astype(np.float32))
        Zs['latent'].append((z0 if kind=='S0' else z0+rng.normal(size=8)).astype(np.float32));Zs['J_top1'].append(A.ade(y.astype(np.float32),gt))
    Gs.append(Zs['J_top1'][-5]-Zs['J_top1'][-4])
Zs={k:np.array(v) for k,v in Zs.items()}; Zs['fwd_type']=Zs['fwd_type'].astype('<U8')
Zs.update(win_sid=np.array(sids),win_rec=np.array(recs),gt_xy=np.array(gts),G_stored=np.array(Gs))
o,pw=A.sf_analysis(Zs,[dict(sid=x,recording=g) for x,g in zip(sids,recs)]); json.dumps(o,ensure_ascii=False,allow_nan=False)
ok('SF analysis runs, JSON-serialisable, G identity with stored',o['oracle_forwards']==nW and o['random_forwards']==3*nW and o['max_abs_G_new_minus_G_stored_m']<1e-12 and len(pw)==nW,o['delta_yhat_m']['oracle'])
# 7. SF tangent decomposition
y0=np.stack([np.arange(30.),np.zeros(30)],-1); ya=y0+np.array([0.5,0.2])
al=A.along_lateral(y0,ya); ok('along/lateral on a straight line',abs(al['mean_abs_along']-.5)<1e-12 and abs(al['mean_abs_lateral']-.2)<1e-12,al)
y0s=y0.copy(); y0s[:5]=0.0
al=A.along_lateral(y0s,y0s+np.array([0.,0.3])); ok('short leading steps reuse first valid tangent',abs(al['mean_abs_lateral']-.3)<1e-12 and al['reused_steps']>0,al)
ok('no valid tangent -> undeterminable',A.along_lateral(np.zeros((30,2)),np.ones((30,2))) is None)
LOG.append('ALL TESTS PASSED (%d)'%len(LOG))
text='\n'.join(LOG)+'\n'; print(text,end='')
if len(sys.argv)>1: Path(sys.argv[1]).parent.mkdir(parents=True,exist_ok=True); Path(sys.argv[1]).write_text(text,encoding='utf-8')
