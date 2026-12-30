"""28K. New in-memory interface only. No reader, P5, noise gate, model, or real inputs."""
from pathlib import Path
from dataclasses import dataclass, replace
from math import fsum
from typing import Optional
import ast, hashlib, sys, traceback, types
import numpy as np

W=Path(__file__).resolve().parent
T=W.parents[1]
SOURCES={
 "C3744": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py",
  "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"
 ],
 "C3747": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "C3765": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/ledger.py",
  "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
 ],
 "C3768": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "C3755": [
  "cl1332_mtr_nuplan_118/aux_28i/nm10_i.py",
  "0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9"
 ],
 "C3756": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/nm10_parent.py",
  "f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb"
 ],
 "C3780": [
  "cl1332_mtr_nuplan_118/aux_nm_28k/noise06_window.py",
  "d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495"
 ]
}


def check(label, observed, expected):
    print(label,'observed',observed,'expected',expected,file=out,flush=True)
    if observed!=expected:
        raise AssertionError(label)


def reject(label, why, proc, *args):
    try:
        proc(*args)
    except ValueError as exc:
        check(label,str(exc),why)
    else:
        check(label,'accepted',why)


def verify(stage):
    result={}
    docs={'self':(Path(__file__),sys.argv[1]),
          'plan':(W/'PLAN_NM06_28K.md',sys.argv[2]),
          'receipt':(W/'CLAIMS_PLAN_NM06_28K.txt',sys.argv[3])}
    for key,(name,pin) in {**docs,**SOURCES}.items():
        blob=(T/name).read_bytes()
        check(stage+' '+key,hashlib.sha256(blob).hexdigest(),pin)
        result[key]=blob
    lines=result['receipt'].decode('utf-8-sig').splitlines()
    check(stage+' plan receipt',lines[-1],'RESULT: PASS')
    check(stage+' filled plan',[s for s in lines if s.startswith('draft sha256 after fill:')],
          ['draft sha256 after fill: '+sys.argv[2]])
    return result


def load_defs(source, key, names, **extra):
    module=types.ModuleType('case28k_'+key)
    sys.modules[module.__name__]=module
    module.__dict__.update(dict(np=np,dataclass=dataclass,fsum=fsum,Optional=Optional),**extra)
    filename=SOURCES[key][0]
    raw=source[key]
    if names:
        tree=ast.parse(raw,filename)
        selected=[]
        for node in tree.body:
            if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in names:
                selected.append(node)
            elif isinstance(node,ast.Assign) and any(part.id in names for tgt in node.targets
                    for part in ast.walk(tgt) if isinstance(part,ast.Name)):
                selected.append(node)
        raw=ast.Module(body=selected,type_ignores=[])
    exec(compile(raw,filename,'exec'),module.__dict__)
    check('exports '+key,sorted(n for n in names if n in module.__dict__),sorted(names))
    return module


def cases(blobs):
    h=load_defs(blobs,'C3768',('SLOTS','Action','validate_ids','actions_for'))
    led=load_defs(blobs,'C3765',('QUERIES','KEPT','FRAMES','PROBABILITY_TOLERANCE','Prediction',
                   'action_rows','validate_prediction'),actions_for=h.actions_for)
    scoring=load_defs(blobs,'C3747',('FRAMES','METRICS','T6_TOL_MM','loss_row','descriptive_row','window_best'))
    adapter=load_defs(blobs,'C3744',('score_window',),registered=scoring)
    old=load_defs(blobs,'C3755',('Scope','Item','Member'))
    par=load_defs(blobs,'C3756',('Job',))
    bridge=load_defs(blobs,'C3780',())
    scope=old.Scope('MTR/nuPlan/dev','06','batch','weights','inputs','view','order','rank','main')
    xy=np.zeros((30,2),dtype=np.float64)
    def sample(method,i,amplitude,count):
        task=f'fake-{method}-{i}'
        item=old.Item(task,method,'POS','support')
        member=old.Member(scope,item,'noise',task+'-job',True,True)
        job=par.Job((scope,'queue'),task,'gpu0',item,task+'-job',dict(method=method,amplitude_index=i,
             kind='noise',purpose='production',seed=20261006,zero=False,checkpoint_sha256='weights',
             windows_jsonl_sha256='inputs',order='natural',packing='formal',batch=128))
        wid='fake-w'
        slots=tuple(f's-{j:02d}' for j in range(32))
        cands=tuple(f'c-{j:02d}' for j in range(count))
        view=bridge.Expected(wid,7,slots,cands,'history','shard')
        if method=='N2':
            keys=[(0,-1,-1)]+[(1,o,-1) for o in range(1,32)]
            keys.extend((2,o,c) for o in range(1,32) for c in range(count))
        elif method=='N1':
            keys=[(3,o,c) for o in range(1,32) for c in range(count)]
        else:
            keys=[(3,-1,q) for q in range(31*count)]
        n=len(keys)
        side=dict(seed=20261006,checkpoint_sha256='weights',window_id=wid,input_sha256='history',
                  slot_ids=slots,cand_ids=cands,noise=dict(method=method,amplitude_index=i,
                  amplitude_m=amplitude,zero=False,window_ordinal=7),packing='formal',batch_size=128,
                  n_actions=n,tensor_sha256=['fake']*n,batches=[128]*(n//128)+([n%128] if n%128 else []))
        t=np.zeros((n,64,30,2),dtype=np.float32)
        t[:,:,:,0]=1
        t[:,1,:,0]=0
        if method=='N2' and count:
            t[32,0,:,0]=0
        data=dict(traj=t,probs=np.full((n,64),1/64,dtype=np.float32),top1=np.zeros(n,dtype=np.int64),
                  kept_ids=np.tile(np.arange(1,7),(n,1)),kept_traj=t[:,1:7].copy())
        for a,v in zip(('a_type','o_slot','i_index'),zip(*keys)):
            data[a]=np.array(v,dtype=np.int32)
        return [led,member,job,view,'shard',side,data]

    bind=bridge.bind_window
    for j,m in [(0,.01),(1,.1)]:
        args=sample('N2',j,m,1)
        window=bind(*args)
        check('K1 N2 index '+str(j),window.arm,('N2',j))
    bad=list(args)
    bad[5]=dict(args[5],noise=dict(args[5]['noise'],zero=True))
    reject('K1 zero','ARM',bind,*bad)
    bad=list(args)
    bad[1]=replace(args[1],evidence='different-job')
    reject('K1 wrong member','PROVENANCE',bind,*bad)
    rows,best=bridge.standard_n2(adapter,window,'fake-w',xy)
    check('K2 order',(len(rows),window.keys[0],window.keys[31],window.keys[32]),
          (63,(0,-1,-1),(1,31,-1),(2,1,0)))
    check('K2 gain and selected action',(best['action']['slot'],best['gain_mm']),(1,1000.0))
    no_replacement=bind(*sample('N2',0,.01,0))
    short,abstain=bridge.standard_n2(adapter,no_replacement,'fake-w',xy)
    check('K2 no candidate',(len(short),abstain['choice']),(32,'abstain'))
    bad=list(args)
    bad[6]=dict(args[6],o_slot=args[6]['o_slot'].copy())
    bad[6]['o_slot'][32]=2
    reject('K2 slot','KEYS',bind,*bad)
    reject('K2 wrong target','TARGET',bridge.standard_n2,adapter,window,'other',xy)
    loss=rows[0]['losses']
    check('K3 unkept tied top, min six, weighted 64',
          (loss['top1'],loss['top1_ade_mm'],loss['minade_mm'],loss['weighted_ade_mm']),
          (0,1000.0,0.0,984.375))
    bad=list(args)
    bad[6]=dict(args[6],kept_traj=args[6]['kept_traj'].copy())
    bad[6]['kept_traj'][0,0,0,0]=1
    reject('K3 kept xy','kept trajectories differ from the stored queries',bind,*bad)
    for name,key,prefix in [('N1',(3,1,32),False),('N1b',(3,-1,32),True)]:
        w=bind(*sample(name,0,.1,33))
        draws=bridge.search_draws(scoring,w,'fake-w',xy,scope,'fake-w',0.0)
        check('K4 '+name,(len(draws),len(w.prefix),draws[32][0],32 in w.prefix,draws[0][2]),
              (1023,992,key,prefix,-1000.0))
        reject('K4 '+name+' native window','NATIVE',bridge.search_draws,scoring,w,'fake-w',xy,scope,'other',0.0)
        reject('K4 '+name+' as standard','N2_ONLY',bridge.standard_n2,adapter,w,'fake-w',xy)
    arms=[('N1',0),('N1b',0),('N2',0),('N2',1)]
    missing=(('N1',1),('N1',2),('N1',3),('N1b',1),('N1b',2),('N1b',3))
    check('K5 missing',bridge.missing_search_arms(arms),missing)
    check('K5 mock complete',bridge.missing_search_arms(arms+list(missing)),())
    reject('K5 duplicate','ARM_INVENTORY',bridge.missing_search_arms,arms+[arms[0]])


with (W/'records/accept_k.txt').open('x',encoding='utf-8') as out:
    try:
        inputs=verify('before')
        cases(inputs)
        verify('after')
        print('PASS K1-K5. Synthetic new adapter only. No production, permission, access or scientific verdict.',file=out)
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('28K connector K1-K5, synthetic data only')
