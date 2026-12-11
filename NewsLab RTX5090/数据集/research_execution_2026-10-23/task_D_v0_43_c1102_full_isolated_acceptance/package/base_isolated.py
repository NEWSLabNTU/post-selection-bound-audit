"""Finite D v0.34 real conversion/index integration. No production mutations.

Production paths are read-only sources. All server writes and RPC mutations are
confined to one new isolation root. Existing scenes are never recommitted.
"""
import copy, hashlib, json, os, pickle, shutil, sqlite3, subprocess, sys, time, traceback
from pathlib import Path

P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
ROOT=P/'isolation/d34_idx_a1'
PKG=ROOT/'package'
OLD=P/'runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006'
OLDPLAN=P/'code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json'
OLDSHA='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
PY=P/'env/miniforge3/envs/convert_nuplan/bin/python'
MAXIMUM=134217728
ENV={'CUDA_VISIBLE_DEVICES':'','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1',
     'NUMEXPR_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
SERVICES=[]
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}
def load(p):return json.loads(Path(p).read_text())
def save(p,obj):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def ticks(pid):return int(Path('/proc',str(pid),'stat').read_text().rsplit(')',1)[1].split()[19])
def cmd(argv):
    r=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
    return {'argv':argv,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
def rodb(p):
    c=sqlite3.connect(Path(p).as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;return c
def records(p):
    c=rodb(p);c.execute('BEGIN')
    try:
        data={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')]
              for t in ('reservations','artifacts','events','budgets','metadata')}
    finally:c.close()
    return {'sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
            'counts':{t:len(v) for t,v in data.items()},'unsettled':[r for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')]}
def prod_snapshot(cfg):
    db=Path(cfg['ledger_path']);r=records(db)
    r['openers']={str(p):cmd(['fuser',str(p)]) for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path']))}
    assert all(v['exit_code']==0 and v['stdout'].split()==['893054'] for v in r['openers'].values())
    assert ticks(893054)==629264735
    r['server_date']=cmd(['date','--iso-8601=ns'])['stdout'].strip()
    r['free_bytes']=shutil.disk_usage(P).free
    return r
def start_service(label,original_cfg=None,snapshot=None):
    d=ROOT/label;d.mkdir();(d/'work').mkdir()
    cfg=copy.deepcopy(original_cfg) if original_cfg else {'schema':'cross-stage-budget-config-v1','project_root':str(d),
      'reserve_free_bytes':4000000000000,'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536,
      'budgets':{s:{'cap_bytes':n,'fixed_overhead_bytes':4294967296} for s,n in
         [('scenes',900000000000),('autobot_h5',1100000000000),('wayformer_h5',2250000000000)]},'legacy_committed':[]}
    cfg.update(ledger_path=str(d/'test.sqlite3'),endpoint={'kind':'unix','path':str(d/'s')})
    assert len(cfg['endpoint']['path'].encode())<104
    assert all(ROOT in Path(p).parents for p in (cfg['ledger_path'],cfg['endpoint']['path']))
    if snapshot:shutil.copyfile(snapshot,cfg['ledger_path'])
    cp=d/'config.json';save(cp,cfg)
    argv=[str(PY),'-B',str(PKG/'C/production_entry.py'),'--config',str(cp),'serve']
    out=(d/'scheduler.stdout').open('xb');err=(d/'scheduler.stderr').open('xb')
    proc=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=d/'work',start_new_session=True)
    ident={'pid':proc.pid,'start_ticks':ticks(proc.pid),'argv':argv}
    save(d/'scheduler.launch.json',ident);SERVICES.append((proc,ident,d,out,err))
    for _ in range(100):
        if Path(cfg['endpoint']['path']).exists():break
        if proc.poll() is not None:raise RuntimeError('isolated scheduler exited '+label)
        time.sleep(.1)
    else:raise RuntimeError('isolated scheduler not ready')
    from ledger_client import LedgerClient
    client=LedgerClient(cfg['endpoint']);client.status()
    return d,cp,cfg,client,ident
def execute(argv,stem,timeout=1200):
    from bound_io import configure_accounting,run_captured
    configure_accounting(None) # all test bootstrap files covered by fixed envelope
    start=time.time_ns();code,out,err=run_captured(argv,timeout,ROOT/'reports',stem,dict(os.environ))
    save(ROOT/'reports'/(stem+'.receipt.json'),{'exit_code':code,'argv':argv,'started_ns':start,'finished_ns':time.time_ns()})
    return code,out,err
def index_call(spec,label,preflight=False):
    path=ROOT/'config'/(label+'.json');save(path,spec)
    argv=[str(PY),'-B',str(PKG/'C/index_only_entry.py'),'--request',str(path),'--request-sha256',sha(path)]
    if preflight:argv.append('--preflight-only')
    code,out,err=execute(argv,label)
    return code,(json.loads(out) if code==0 else None),err,bind(path)
def semantic_equal(a,b):
    import numpy as np
    if type(a)!=type(b):return False
    if isinstance(a,dict):return list(a)==list(b) and all(semantic_equal(a[k],b[k]) for k in a)
    if isinstance(a,(list,tuple)):return len(a)==len(b) and all(semantic_equal(x,y) for x,y in zip(a,b))
    if isinstance(a,np.ndarray):return a.shape==b.shape and a.dtype==b.dtype and bool(np.array_equal(a,b,equal_nan=True))
    if isinstance(a,float) and np.isnan(a):return bool(np.isnan(b))
    return bool(a==b)
def run_index_tests(snapshot,original_cfg,oldplan):
    d,cp,cfg,client,ident=start_service('idx')
    failed=[]
    for line in (OLD/'dispatch.stderr').read_text().splitlines():
        try:doc=json.loads(line)
        except ValueError:continue
        if isinstance(doc,dict) and doc.get('native_failure'):failed.append(doc['native_failure'])
    assert len(failed)==1 and len(failed[0]['completed_recordings'])==24
    fp=ROOT/'config/original_failure_receipt.json';save(fp,failed[0])
    source={'plan':bind(OLD/'c_execution_view.json'),'dispatch_spec':bind(OLD/'c_dispatch_spec.json'),
            'failure_receipt':bind(fp),'ledger_snapshot':bind(snapshot)}
    # Isolated execution view retains original frozen identities; no authority.
    view=load(OLD/'c_execution_view.json');view['authorization']={'production':False,'continuation':False,'index_only_recovery':False}
    vp=ROOT/'config/index_execution_view.json';save(vp,view)
    spec={'schema':'task-c-index-only-v1','mode':'ISOLATION','batch_id':OLD.name,
      'execution':{'workers':1,'internal_threads':1,'gpu':False},'code_sha256':{p.name:sha(p) for p in (PKG/'C').glob('*.py')},
      'plan':bind(vp),'ledger_config':bind(cp),'endpoint':cfg['endpoint'],'isolation_root':str(ROOT),
      'output_root':str(d/'new_index'),'index':{'task_id':'d34-index-only-real3532','component':'batch_index',
      'allocation_policy':'five-file-rounded-plus-margin-v1','maximum_reservation_bytes':MAXIMUM},
      'admission':{'state':'ADMITTED','next_batch_id':OLD.name,'plan_sha256':sha(vp)},'source':source,
      'authorization':{'production':False,'continuation':False,'index_only_recovery':False}}
    code,pre,err,_=index_call(spec,'index_preflight',True)
    if code:raise RuntimeError('INDEX_SOURCE_PREFLIGHT_REJECTED: '+err.decode()[-2000:])
    required=pre['index_sizing']['required_reservation_bytes']
    # Actual entry over-cap case, before RPC reserve. No output/HELD permitted.
    over=copy.deepcopy(spec);over['index']['maximum_reservation_bytes']=required-4096
    before=records(cfg['ledger_path']);code,_,err,_=index_call(over,'over_maximum')
    after=records(cfg['ledger_path'])
    assert code!=0 and b'INDEX_MAX_BEFORE_RESERVE' in err and before==after and not Path(spec['output_root']).exists()
    save(ROOT/'reports/over_maximum.assertions.json',{'pass':True,'actual_interface':True,'before':before,'after':after,'no_new_held':True})
    # Exact required maximum, actual reserve and five-file commit through CLI.
    exact=copy.deepcopy(spec);exact['index']['maximum_reservation_bytes']=required
    code,result,err,_=index_call(exact,'index_exact')
    if code:raise RuntimeError('INDEX_EXACT_FAILED: '+err.decode()[-2000:])
    assert result['index_sizing']['required_reservation_bytes']==required
    rows=client.status()['reservations'];assert len(rows)==1 and rows[0]['state']=='COMMITTED' and rows[0]['reserved_bytes']==required
    assert result['new_recording_reservations']==0 and result['referenced_committed_bytes']==13609668608
    from rpc_accounting import AccountedFiles
    import reservation_semantics_v1 as sizing
    evidence=d/'evidence';evidence.mkdir()
    from bound_io import configure_accounting,write_new
    configure_accounting(AccountedFiles(cfg['endpoint'],evidence,sha(vp),sizing))
    vr=evidence/'VALIDATED_INDEX.json';write_new(vr,result['index_validation_record']);configure_accounting(None)
    from index_publisher import resolve_validated_index
    validated=resolve_validated_index(bind(vr),batch_id=OLD.name,plan_sha256=sha(vp),requested_root=result['scene_root'])
    try:resolve_validated_index(bind(vr),batch_id=OLD.name,plan_sha256=sha(vp),requested_root=OLD/'scenes/index')
    except Exception as exc:rejected=str(exc)
    else:raise AssertionError('old partial accepted')
    root=Path(result['scene_root'])
    with (root/'dataset_summary.pkl').open('rb') as f:newsummary=pickle.load(f)
    with (OLD/'scenes/index/dataset_summary.pkl').open('rb') as f:oldsummary=pickle.load(f)
    with (root/'dataset_mapping.pkl').open('rb') as f:mapping=pickle.load(f)
    frozen=load(OLD/'c_runtime_batch.json')['rows']
    names=[r['export_name'] for r in load(root/'scene_manifest.json')['scenes']]
    assert semantic_equal(newsummary,oldsummary) and list(newsummary)==list(mapping)==names
    assert [(r['recording_id'],int(r['actual_anchor_timestamp_us'])) for r in load(root/'scene_manifest.json')['scenes']]==[(r['recording_id'],int(r['actual_anchor_timestamp_us'])) for r in frozen]
    original_files=load(root/'scene_manifest.json')['scenes']
    assert all((root/mapping[r['export_name']]/r['export_name']).resolve()==Path(r['path']).resolve() for r in original_files)
    save(ROOT/'reports/index_semantics.json',{'pass':True,'scenes':len(names),'summary_recursive_semantics_differences':0,
      'summary_mapping_frozen_key_order_equal':True,'mapping_resolves_original_scenes':True,'validated_locator':bind(vr),
      'old_partial_rejected':rejected,'sample_gate':'NOT_RUN','index_receipt':result})
    # One-quantum short grant: actual isolated RPC grant + same writer, rejects
    # before mkdir/authorize; this deliberate zero-write ACTIVE is preserved.
    sd,scp,scfg,sclient,_=start_service('short')
    from index_payloads import INDEX_FILES,index_reservation
    from index_publisher import write_reserved_index
    from cross_stage_ledger import LedgerConfig
    payloads={n:(root/n).read_bytes() for n in INDEX_FILES}
    sz=index_reservation(payloads,maximum_reservation_bytes=MAXIMUM)
    grant=sclient.reserve(task_id='d34-short-one-quantum',stage='scenes',component='isolated_negative',output_root=str(sd/'output'),bytes_requested=sz['required_reservation_bytes']-4096)
    prior=records(scfg['ledger_path'])
    try:write_reserved_index(sclient,grant,sd/'output',payloads,sz,LedgerConfig.load(scp))
    except Exception as exc:short_error=str(exc)
    else:raise AssertionError('short grant accepted')
    post=records(scfg['ledger_path'])
    assert 'INDEX_GRANT_TOO_SMALL_BEFORE_WRITE' in short_error and prior==post and not (sd/'output').exists()
    save(ROOT/'reports/short_grant.json',{'pass':True,'error':short_error,'grant':grant,'required':sz['required_reservation_bytes'],
       'before_after_records_equal':True,'output_exists':False,'new_held':0,'deliberate_active_zero_write_preserved':True})
    # Exact legacy checker on work copy of real snapshot. The second HELD must
    # reject before source work/reserve; no business row is edited for this case.
    ed,ecp,ecfg,eclient,_=start_service('extra',original_cfg,snapshot)
    extra=copy.deepcopy(spec);extra.update(ledger_config=bind(ecp),endpoint=ecfg['endpoint'],output_root=str(ed/'forbidden_index'))
    extra['held_exception']={k:oldplan['held_exception'][k] for k in ('binding','checker')}
    before=records(ecfg['ledger_path']);code,_,err,_=index_call(extra,'extra_held')
    after=records(ecfg['ledger_path'])
    assert code!=0 and before==after and not (ed/'forbidden_index').exists()
    assert b'held' in err.lower() or b'unsettled' in err.lower()
    save(ROOT/'reports/extra_held.json',{'pass':True,'exact_legacy_binding':extra['held_exception'],'before':before,'after':after,'new_reservations':0,'stderr_tail':err.decode()[-2000:]})
    return {'status':'PASS','required_reservation_bytes':required,'committed_bytes':result['committed_bytes'],'scene_count':3532,'source_recordings':24,'new_recording_charges':0}

def run_ordinary():
    d,cp,cfg,client,ident=start_service('regular')
    template=P/'isolation/d26_e2e_a2/config/PLAN.json';plan=load(template)
    assert sha(template)=='6ccaa8a0ea3482ff2f5685eb8b0f9fce6f89dd122bc0fb61b356cccc044a6ce6'
    plan['run_id']='d34-real-microbatch';plan['controller']=bind(PKG/'D/production_cli.py')
    plan['controller_support_files']=[bind(p) for p in sorted((PKG/'D').glob('*.py')) if p.name!='production_cli.py']
    plan.update(scheduler_config=bind(cp),endpoint=cfg['endpoint'],isolation_root=str(ROOT),output_namespace=str(d/'run'),isolation_stop_after_index=True)
    plan['scheduler_identity']={**ident,'code_files':[bind(p) for p in sorted((PKG/'C').glob('*.py'))]}
    plan['batch_ids']=['isolated-tiny-01']
    plan['components']['dispatcher'].update(entry=bind(PKG/'D/c_dispatch_adapter.py'),python=str(PY))
    plan['native_C'].update(code_root=str(PKG/'C'),code_sha256={p.name:sha(p) for p in (PKG/'C').glob('*.py')})
    plan['shared_reservation_function']=bind(PKG/'C/reservation_semantics_v1.py')
    from reservation_semantics_v1 import reservation_for_logical_limit
    for limits in plan['batch_limits'].values():
        limits.pop('index_logical_bytes',None);limits.pop('index_reservation_bytes',None)
        limits['index_maximum_reservation_bytes']=MAXIMUM
        for r in limits['recording_limits'].values():
            new=((5*r['logical_limit_bytes']+16383)//16384)*4096
            r.update(logical_limit_bytes=new,reservation_bytes=reservation_for_logical_limit(logical_limit_bytes=new).reservation_bytes)
        limits['max_recording_reservation_bytes']=max(r['reservation_bytes'] for r in limits['recording_limits'].values())
    plan['budget_policy']={'future_index_policy':'MAXIMUM_RESERVED_PER_REMAINING_INDEX','recording_policy':'SUM_EQUAL_INITIAL_MAX_RESERVATIONS'}
    pp=d/'plan.json';save(pp,plan)
    approval={'approved':True,'mode':'ISOLATION_E2E','plan_sha256':sha(pp),'batch_ids':plan['batch_ids'],
      'endpoint':plan['endpoint'],'scheduler_config_sha256':sha(cp),'output_namespace':plan['output_namespace'],
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
    ap=d/'isolated_approval.json';save(ap,approval)
    code,out,err=execute([str(PY),'-B',str(PKG/'D/production_cli.py'),'run','--plan',str(pp),'--plan-sha256',sha(pp),'--approval',str(ap),'--approval-sha256',sha(ap)],'ordinary_cli')
    if code:raise RuntimeError('ORDINARY_CLI_FAILED: '+err.decode()[-3000:])
    final=load(d/'run/FINAL.json')
    assert final['status']=='ISOLATED_REAL_CONVERSION_INDEX_COMPLETE' and final['scenes']==2 and final['recordings']==2
    assert not list((d/'run').rglob('*.h5'))
    save(ROOT/'reports/ordinary_assertions.json',{'pass':True,'final':final,'real_CLI':True,'same_interpreter':str(PY),'H5_run':False,'ledger_status':client.status()})
    return final

def main():
    assert Path(__file__).resolve()==PKG/'run_isolated.py' and Path(sys.executable).resolve()==PY.resolve()
    assert not (ROOT/'reports').exists()
    os.environ.update(ENV)
    gpu=cmd(['nvidia-smi']);assert gpu['exit_code']==0
    for n in ('reports','config','work'): (ROOT/n).mkdir()
    for n in ('tmp','cache','mpl'): (ROOT/'work'/n).mkdir()
    os.environ.update(TMPDIR=str(ROOT/'work/tmp'),TEMP=str(ROOT/'work/tmp'),TMP=str(ROOT/'work/tmp'),MPLCONFIGDIR=str(ROOT/'work/mpl'),XDG_CACHE_HOME=str(ROOT/'work/cache'))
    save(ROOT/'reports/nvidia.json',gpu)
    for rel,digest in load(PKG/'FILES.json').items():assert sha(PKG/rel)==digest,rel
    assert sha(OLDPLAN)==OLDSHA
    oldplan=load(OLDPLAN);original_cfg=load(oldplan['scheduler_config']['path'])
    assert sha(oldplan['scheduler_config']['path'])==oldplan['scheduler_config']['sha256']
    before=prod_snapshot(original_cfg);save(ROOT/'reports/production_before.json',before)
    assert set(x['token'] for x in before['unsettled'])=={'973eb53b534e4845af2ae608751484f2','0c32815340eb493787ceeb2b2bb9c852'}
    assert before['free_bytes']>4000000000000+8*1073741824
    snapshot=ROOT/'source_snapshot.sqlite3'
    src=rodb(original_cfg['ledger_path']);dst=sqlite3.connect(snapshot)
    try:src.backup(dst);assert dst.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    finally:dst.close();src.close()
    save(ROOT/'reports/source_snapshot.json',{'binding':bind(snapshot),'records':records(snapshot),'method':'sqlite3.Connection.backup read-only source','integrity_check':'ok'})
    sys.path[:0]=[str(PKG/'D'),str(PKG/'C')]
    results={}
    # Independent paths: a source receipt rejection must not hide a real micro
    # conversion result. Neither path retries a failed producer invocation.
    for name,fn in [('index_only',lambda:run_index_tests(snapshot,original_cfg,oldplan)),('ordinary',run_ordinary)]:
        try:results[name]=fn()
        except Exception as exc:
            results[name]={'status':'FAIL','error':type(exc).__name__+': '+str(exc),'traceback':traceback.format_exc(),'retry':False}
        save(ROOT/'reports'/(name+'_phase.json'),results[name]);print(json.dumps({name:results[name]},sort_keys=True),flush=True)
    after=prod_snapshot(original_cfg);save(ROOT/'reports/production_after.json',after)
    assert before['sha256']==after['sha256'],'production business records changed'
    for proc,ident,d,out,err in SERVICES:
        from ledger_client import LedgerClient
        save(d/'final_status.json',LedgerClient(load(d/'config.json')['endpoint']).status())
        # Finite test services only; no production signals. Exact identity guard.
        if proc.poll() is None:
            assert ticks(proc.pid)==ident['start_ticks'];proc.terminate();proc.wait(timeout=15)
        save(d/'scheduler.exit.json',{'pid':proc.pid,'exit_code':proc.returncode,'only_new_isolated_service':True});out.close();err.close()
    allocated=sum(p.stat().st_blocks*512 for p in ROOT.rglob('*') if p.is_file())
    result={'status':'PASS' if results['index_only'].get('status')=='PASS' and results['ordinary'].get('status')=='ISOLATED_REAL_CONVERSION_INDEX_COMPLETE' else 'BLOCKED',
       'results':results,'production_records_unchanged':True,'server_isolation_total_allocated_bytes':allocated,
       'bootstrap_fixed_envelope_bytes':4294967296,'no_production_submission':True,'no_H5':True,'no_deletions':True}
    save(ROOT/'reports/FINAL.json',result);print(json.dumps(result,sort_keys=True),flush=True)
    return 0 if result['status']=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())
