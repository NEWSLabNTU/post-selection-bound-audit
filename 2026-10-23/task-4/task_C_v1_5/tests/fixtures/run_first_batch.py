#!/usr/bin/env python3
from __future__ import annotations

import hashlib, json, os, pickle, subprocess, sys, time
from pathlib import Path

ROOT=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
RUN=ROOT/'runtime/task_D_train_s02_batch_0001_v0_7_attempt2'
SCENES=ROOT/'data/scenarionet/train-s02-batch-0001'
H5={'autobot':ROOT/'data/h5/train-s02-batch-0001-autobot-sample-gate','wayformer':ROOT/'data/h5/train-s02-batch-0001-wayformer-sample-gate'}
PKG=RUN/'package'; CONFIG=ROOT/'configs/task_C_cross_stage_ledger_v1_0/production.json'
C=ROOT/'code/task_C_cross_stage_ledger_v1_2/production_entry.py'
CPY=ROOT/'env/miniforge3/envs/convert_nuplan/bin/python'; UPY=ROOT/'env/miniforge3/envs/unitraj_cu128/bin/python'
DB=ROOT/'data/extracted/nuplan_v1.1_split_v2'; MAP=ROOT/'data/raw/nuplan/maps/extracted/nuplan-maps-v1.0'
UNITRAJ=ROOT/'isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()

def atomic(path,obj):
    data=(json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode(); tmp=path.with_name('.'+path.name+'.tmp')
    with tmp.open('xb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
    os.rename(tmp,path)

def cmd(argv,stdout=None,stderr=None,env=None):
    return subprocess.run([str(x) for x in argv],check=True,text=True,stdout=stdout or subprocess.PIPE,stderr=stderr or subprocess.PIPE,env=env)

def cjson(*args):
    r=cmd([CPY,'-B',C,'--config',CONFIG,*args]); return json.loads(r.stdout)

def phase(name,**extra):
    atomic(RUN/'state.json',{'schema':'task-d-first-batch-live-state-v0.1','batch_id':'train-s02-batch-0001','phase':name,'updated_at_epoch':time.time(),'continuation_authorized':False,**extra})

def tree_alloc(root): return sum(p.stat().st_blocks*512 for p in [root,*root.rglob('*')] if p.exists())

def main():
    os.environ.update({'CUDA_VISIBLE_DEVICES':'','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'})
    for p in (SCENES,*H5.values()):
        if p.exists(): raise RuntimeError(f'refuse existing production output: {p}')
    plan=PKG/'config/FIRST_BATCH_PLAN.json'; approval=PKG/'config/FIRST_BATCH_APPROVAL.json'; source=PKG/'inputs/train-s02-batch-0001.anchors.csv.gz'
    for p in (plan,approval,source,PKG/'code/bind_first_batch.py',PKG/'code/run_sample_h5_gate.py'):
        if not p.is_file(): raise FileNotFoundError(p)
    pjson=json.loads(plan.read_text()); aj=json.loads(approval.read_text())
    if sha(plan)!=aj['plan_sha256'] or not aj['approved'] or aj['approved_batch_ids']!=['train-s02-batch-0001'] or aj['continuation_authorized']:
        raise RuntimeError('approval/plan binding rejected')
    if sha(source)!=pjson['inputs']['first_batch_csv_sha256'] or pjson['execution']['maximum_conversion_processes']!=1 or pjson['execution']['load_data_workers']!=1 or pjson['authorization']['continuation_authorized']:
        raise RuntimeError('plan control mismatch')
    for name, expected in pjson['code_sha256'].items():
        if sha(PKG/'code'/name)!=expected: raise RuntimeError('code hash mismatch: '+name)
    status=cjson('status'); unsettled=[r for r in status['reservations'] if r['state'] in ('RESERVED','HELD')]
    if unsettled: raise RuntimeError('unsettled production reservation exists: '+str([(x['token'],x['state']) for x in unsettled]))
    free=os.statvfs(ROOT); free_bytes=free.f_bavail*free.f_frsize
    if free_bytes < pjson['budget']['minimum_free_bytes_before_start']: raise RuntimeError('fresh df budget gate failed')
    phase('BINDING',free_bytes=free_bytes,plan_sha256=sha(plan))
    bound=RUN/'lists/train-s02-batch-0001.cbound.json'; sample=RUN/'lists/train-s02-batch-0001.sample.json'; bound.parent.mkdir()
    with (RUN/'logs/bind.stdout').open('x') as so,(RUN/'logs/bind.stderr').open('x') as se:
        cmd([CPY,'-B',PKG/'code/bind_first_batch.py','--source',source,'--dbroot',DB,'--output',bound,'--sample-output',sample],so,se)
    bound_obj=json.loads(bound.read_text())
    if len(bound_obj['rows'])!=1416 or len({r['recording_id'] for r in bound_obj['rows']})!=8: raise RuntimeError('bound list closure failed')
    phase('CONVERSION_RESERVED',bound_sha256=sha(bound),sample_sha256=sha(sample))
    reserve=cjson('reserve','--task-id','task-d-train-s02-batch-0001','--stage','scenes','--component','registered_train_s02_batch_0001','--output-root',SCENES,'--bytes',str(pjson['budget']['scene_reservation_bytes']))
    atomic(RUN/'results/scenes.reserve.json',reserve); token=reserve['token']
    phase('CONVERTING',reservation_token=token,bound_sha256=sha(bound))
    with (RUN/'logs/convert.stdout').open('x') as so,(RUN/'logs/convert.stderr').open('x') as se:
        cmd([CPY,'-B',C,'--config',CONFIG,'convert-scenarios','--list',bound,'--list-sha256',sha(bound),'--reservation-token',token,'--dbroot',DB,'--map-root',MAP,'--output',SCENES,'--runtime-root',SCENES/'.runtime'],so,se)
    expected={f"sd_nuplan_v1.1_{r['start_token']}.pkl" for r in bound_obj['rows']}; actual={p.name for p in (SCENES/'scenarios').glob('*.pkl')}
    summary=pickle.loads((SCENES/'dataset_summary.pkl').read_bytes()); mapping=pickle.loads((SCENES/'dataset_mapping.pkl').read_bytes()); manifest=json.loads((SCENES/'production_manifest.json').read_text())
    checks={'scenario_files_exact':actual==expected,'summary_exact':set(summary)==expected,'mapping_exact':set(mapping)==expected,'identity_count':manifest.get('identity_count')==1416,'list_hash_bound':sha(bound) in [x.get('sha256') for x in manifest.get('list_inputs',[])]}
    if not all(checks.values()): raise RuntimeError('full cheap identity closure failed: '+str(checks))
    artifacts=[]
    for p in sorted((SCENES/'scenarios').glob('*.pkl')): artifacts.append({'path':str(p),'sha256':sha(p),'allocated_bytes':p.stat().st_blocks*512})
    for p in (SCENES/'dataset_summary.pkl',SCENES/'dataset_mapping.pkl',SCENES/'production_manifest.json'): artifacts.append({'path':str(p),'sha256':sha(p),'allocated_bytes':p.stat().st_blocks*512})
    index={'schema':'task-d-first-batch-index-v0.1','batch_id':'train-s02-batch-0001','rows':1416,'recordings':8,'bound_list_sha256':sha(bound),'checks':checks,'artifacts':artifacts}
    atomic(RUN/'results/batch_index.json',index); index_sha=sha(RUN/'results/batch_index.json')
    phase('SCENES_COMPLETE_SAMPLE_GATING',index_sha256=index_sha,scene_tree_allocated_bytes=tree_alloc(SCENES))
    model_reports={}
    for model in ('autobot','wayformer'):
        reserve=cjson('reserve','--task-id',f'task-d-train-s02-batch-0001-{model}-sample-gate','--stage',f'{model}_h5','--component',f'train_s02_batch_0001_{model}_fixed_sample_gate','--output-root',H5[model],'--bytes',str(pjson['budget']['sample_h5_reservation_bytes'][model]))
        atomic(RUN/f'results/{model}.reserve.json',reserve)
        env=dict(os.environ); env['PYTHONPATH']=str(C.parent)
        with (RUN/f'logs/{model}.stdout').open('x') as so,(RUN/f'logs/{model}.stderr').open('x') as se:
            cmd([UPY,'-B',PKG/'code/run_sample_h5_gate.py','--model',model,'--sample',sample,'--scenario-root',SCENES,'--output',H5[model],'--unitraj-root',UNITRAJ,'--ledger-config',CONFIG,'--reservation-token',reserve['token'],'--authorized-next-bytes',str(pjson['budget']['sample_h5_reservation_bytes'][model])],so,se,env)
        report=json.loads((H5[model]/'gate_report.json').read_text()); model_reports[model]=report
        if report['status']!='PASS': raise RuntimeError(model+' sample gate failed')
    final={'schema':'task-d-first-batch-final-gate-v0.1','status':'PASS','batch_id':'train-s02-batch-0001','plan_sha256':sha(plan),'approval_sha256':sha(approval),'continuation_authorized':False,'next_batch_started':False,'cheap_identity_check':{'status':'PASS','checks':checks,'index_sha256':index_sha},'preprocess_target_check':{'status':'PASS','models':model_reports},'production_usage':'index is readable for this gate; this exact index becomes approved-for-training only with this PASS; consumers must use the registered path and verify manifest/index hashes'}
    atomic(RUN/'results/FINAL_GATE.json',final); phase('COMPLETE_PASS_NO_CONTINUATION',final_gate_sha256=sha(RUN/'results/FINAL_GATE.json'))

if __name__=='__main__':
    try: main()
    except BaseException as e:
        try: phase('FAILED_NO_CONTINUATION',error=f'{type(e).__name__}: {e}')
        except Exception: pass
        raise
