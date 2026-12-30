"""Synthetic scalar columns, no production root or file-backed input object."""
import importlib.util
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
from hashlib import sha256
import numpy as np


BIND=[
 [
  21,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py",
  "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"
 ],
 [
  22,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py",
  "edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90"
 ],
 [
  23,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/step1a.py",
  "16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244"
 ],
 [
  32,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/route10.py",
  "c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9"
 ],
 [
  33,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py",
  "739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a"
 ],
 [
  34,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py",
  "242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6"
 ],
 [
  45,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/wrappers.py",
  "04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783"
 ],
 [
  46,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/shared_j.py",
  "81c8150c3e85995b9471211db2c39877a520c8821882825bc4eb98fe540c85bb"
 ],
 [
  47,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/w13_j.py",
  "5fadf7a0cbde14efc968e4af2072e170bdbb2b5f9976413c13fac86fbe71157a"
 ],
 [
  48,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/w11_j.py",
  "32324de7464770f506fc11a859f29dd5f6588cb66b067efb368338677193955a"
 ],
 [
  49,
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/ports_j.py",
  "c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f"
 ]
]


def locked():
    # Import only the ordinary, pure function modules declared here.
    table={}
    for k,p,h in BIND:
        cur=Path(p)
        obs=sha256(cur.read_bytes()).hexdigest()
        print('C%02d'%k,'observed='+obs,'expected='+h,flush=True)
        if obs!=h:
            raise RuntimeError('original identity')
        table[k]=cur.resolve()
    return table


def install(i,name):
    spec=importlib.util.spec_from_file_location(name,files[i])
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod


files=locked()
Cpkg=ModuleType('private_womdr_k')
Cpkg.__path__=[]
sys.modules[Cpkg.__name__]=Cpkg
C=install(21,'private_womdr_k.common')
draws=install(22,'private_womdr_k.draws')
step=install(23,'private_womdr_k.step1a')
wr=install(45,'private_womdr_k.wrappers')
wr.K=31                 # only the private copy, matching projected.private_wrappers
ad=install(33,'ad2_join')
ix=install(34,'index10')
r=install(32,'route10')
sh=install(46,'shared_j')
install(49,'ports_j')
install(47,'w13_j')
install(48,'w11_j')
import members_k as mk
api=NS(C=C,draws=draws,step1a=step,WR=wr)
seeds=C.SEEDS
ids=tuple('mock-scene-'+z for z in 'fcbeda') # final T1 order differs from lexical and shard order
matrix=np.tile(np.arange(6,dtype=np.int64),(20000,1))
refs={'checkpoint_sha256':'mock:weight','action_table_sha256':'mock:table',
      'n0_sha256':'mock:entry','action_code_sha256':'mock:actions'}


def check(k,v,e):
    print(k,'observed='+str(v),'expected='+str(e),flush=True)
    if v!=e: raise AssertionError(k)


def reject(k,fn,why):
    try:
        fn()
    except ValueError as err:
        check(k,str(err),why)
        return
    raise AssertionError(k+' unexpectedly accepted')


def scene(sid,slots,outside,own,eps=None):
    # Independent hand geometry. Every nonempty scene has one positive swap.
    n=len(slots); L=len(outside)
    start=(20 if eps is None else [25,30][eps])
    best=4 if eps==0 else own
    keys=['S0']
    a=[(0,-1,'','',-1,float(start),0.)]
    for slot,obj in enumerate(slots,1):
        keys.append('D:%d'%slot)
        a.append((1,slot,str(obj),'',-1,float(start),0.))
    pos=-1
    for slot,obj in enumerate(slots,1):
        for j,inc in enumerate(outside):
            g=0.
            if slot==best and j==0:
                pos=len(a)
                g=2.
            elif eps==0 and slot==own and j==0:
                g=-1.
            keys.append('R:%d:%d'%(slot,j))
            a.append((2,slot,str(obj),str(inc),j,start-g,g))
    w=dict(L_w=L,n_occ=n,J_S0_mm=float(start),H_w_mm=2. if L else 0.,
           max_G_del_mm=0.,best_swap=pos)
    return tuple(keys),a,w


def fixture(s,curve=False):
    roles=(('N1b','2'),('N1','3')) if curve else sh.T3
    src=('mock:B',s,'mock:mode')
    def prod(k,ix):
        role=k+ix
        return ad.Product('DenseTNT',s,k,ix,role+'-seal',(role+'-a',role+'-b'),src,role+'-menu')
    named=tuple(prod(*key) for key in roles)
    assignment={p:tuple(p.members[i%2] for i in range(6)) for p in named}
    own=1+seeds.index(s)
    windows=[ix.Window('mock:filtered',False,0,(),(),(),None)]
    originals=[]
    ledger=dict(label=str(s),windows={},actions={},t1={'H (oracle headroom)':10./6,
              'H^del (policy-legal deletion oracle)':0.})
    rows=[];full=[];winners=[]; body={p:[] for p in named}
    for i,sid in enumerate(ids):
        slots=tuple(range(100,131)) if i<5 else (100,101)
        far=tuple(range(500,533 if curve else 501)) if i<5 else ()
        keys,a,w=scene(sid,slots,far,own)
        ledger['actions'][sid]=a
        ledger['windows'][sid]=w
        rec=dict(scenario_id=sid,seed=s,ledger='original',kind='abstain')
        if far:
            rec.update(kind='swap',a_type=2,o_slot=own,o_id=str(slots[own-1]),
                       i_id='500',i_index=0,positive_ties=1)
        winners.append(rec)
        comm=(('S0',),)+tuple(('D',x) for x in slots)+tuple(('R',x,y) for x in slots for y in far)
        loc=None
        if len(far)>=32:
            loc=ix.U32(sid,'mock:row','mock:span')
            originals.append(r.Original(loc,('mock:old',sid),'mock:old_ci'))
        windows.append(ix.Window(sid,True,len(far),slots,far,comm,loc))
        rows.append(ad.Common(sid,'mock:roster',comm,(),None))
        streams=[]
        for p in named:
            if p.method=='N2':
                ks,acts,win=scene(sid,slots,far,own,int(p.index))
                data=([(sid,)+t for t in acts],win)
                moved=slots+far
                tokens=tuple((p.members[0],sid,k,moved) for k in comm)
            else:
                flat=[]
                if p.method=='N1':
                    for slot,obj in enumerate(slots,1):
                        for q in range(len(far)):
                            val=11. if q==32 else 18. if q==0 else 20.
                            flat.append(('N1:%d:%d'%(slot,q),val,('N1',obj,q),(obj,)))
                else:
                    for q in range(len(slots)*len(far)):
                        val=11. if q==992 else 18. if q==0 else 20.
                        flat.append(('N1b:%d'%q,val,('N1b',q),slots))
                # The draw key travels with its value. SQLite enumeration cannot select the head.
                ks=[t[0] for t in reversed(flat)]
                data=np.asarray([t[1] for t in reversed(flat)],float)
                tokens=tuple((p.members[0],sid,t[2],t[3]) for t in flat)
            if not curve:
                streams.append((p,tokens))
            body[p].append([sid,ks,data])
        if not curve:
            full.append((i+1,sid,tuple(streams)))
    groups=[]
    for p in named:
        amp={'N1':(0.1,0.3,1.0,3.0),'N1b':(0.1,0.3,1.0,3.0),'N2':(0.01,0.1)}[p.method][int(p.index)]
        meta=dict(refs,model='densetnt',seed=s,predictor='model',product=p.method,
                  amplitude=amp,stream_amplitude=amp)
        if p.method=='N2': meta['excluded_actions']='O'
        groups.append(mk.Group(p,[(p.members[i],dict(meta),body[p][i::2][::-1]) for i in (1,0)]))
    x=mk.inputs(s,src,tuple(windows),tuple(originals),ledger,matrix,refs,assignment)
    route=r.Routed(s,'mock:access',ad.Main(s,src,True,True,tuple(rows)),tuple(full),())
    targets={p:dict(ledger['t1']) for p in named if p.method=='N2'}
    return NS(x=x,route=route,groups=groups,named=named,targets=targets,winners=winners,originals=originals)
