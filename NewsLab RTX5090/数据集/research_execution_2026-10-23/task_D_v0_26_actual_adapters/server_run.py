"""Finite isolated actual CLI test, never production RPC or production write."""
import argparse,hashlib,json,os,shutil,signal,sqlite3,subprocess,sys,time
from pathlib import Path

PROJECT=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
ENV={'CUDA_VISIBLE_DEVICES':'','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def bind(path):return {'path':str(Path(path).resolve()),'sha256':sha(path)}
def save(path,obj):
    with Path(path).open('x',encoding='utf-8') as f:json.dump(obj,f,sort_keys=True,indent=2);f.write('\n')
def ticks(pid):return int((Path('/proc')/str(pid)/'stat').read_text().rsplit(')',1)[1].split()[19])
def command(argv):
    r=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
    return {'argv':argv,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
def production_snapshot():
    db=PROJECT/'runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3'
    with sqlite3.connect(db.as_uri()+'?mode=ro',uri=True) as c:
        c.row_factory=sqlite3.Row;c.execute('BEGIN')
        rows={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    c.close()  # sqlite context ends the transaction; it does not close the handle.
    data=json.dumps(rows,sort_keys=True,separators=(',',':')).encode()
    return {'normalized_records_sha256':hashlib.sha256(data).hexdigest(),'counts':{t:len(v) for t,v in rows.items()},
      'openers':{str(p):command(['fuser',str(p)]) for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),db.with_name('scheduler.sock'))}}

def make_plan(root,pkg,config,sched):
    sys.path.insert(0,str(pkg/'D'))
    from bound_io import load_module
    sizing=load_module(bind(pkg/'C/reservation_semantics_v1.py'),'d_bound_shared_sizing')
    sys.path.insert(0,str(pkg/'E/code'))
    import run_dynamic_autobot_sample as ew
    template=json.loads((pkg/'E/config/runtime_tiny.template.json').read_text())
    registry=json.loads((pkg/'E/config/registered_tiny/REGISTRY.json').read_text())
    batches=[];limits={};cbounds={}
    for row in registry['batches']:
        b=dict(row);bid=b['batch_id']
        for k in ('sample','identities'):b[k]=bind(pkg/'E'/b[k]['path'])
        b['models']={m:bind(pkg/'E'/v['path']) for m,v in b['models'].items()}
        b['a_targets']=bind(pkg/'inputs/A.csv.gz');b['recordings']=2;b['model_window_frames']=81
        batches.append(b)
        ids=json.loads(Path(b['identities']['path']).read_text());order=list(dict.fromkeys(x[0] for x in ids))
        size=sizing.reservation_for_logical_limit(logical_limit_bytes=134217728)
        h5=ew.limits_for(b['targets'],template['limits'])
        limits[bid]={'recording_order':order,'recording_limits':{rid:{'logical_limit_bytes':size.logical_limit_bytes,'reservation_bytes':size.reservation_bytes} for rid in order},
          'max_recording_reservation_bytes':size.reservation_bytes,'index_logical_bytes':16777216,
          'autobot_logical_bytes':h5['logical_limit_bytes'],'autobot_reservation_bytes':h5['reservation_bytes']}
        cbounds[bid]=bind(pkg/'inputs'/(bid+'.cbound.json'))
    source={'schema':'task-d-registered-tiny-view-v1','a_list':bind(pkg/'inputs/A.csv.gz'),
      'fixed_dispatch':bind(pkg/'inputs/dispatch.csv.gz'),'batches':batches,
      'read_configs':{'autobot':bind(pkg/'E/config/autobot_read_config.json')},
      'budget':{'strata':{'scenario_allocated_mean_per_anchor_bytes':{'Q1':2329088,'Q2':3760128,'Q3':3699712,'Q4':4268032}}}}
    source_path=root/'config/TINY_SOURCE_VIEW.json';save(source_path,source)
    cfiles={p.name:sha(p) for p in (pkg/'C').glob('*.py')};efiles={p.name:sha(p) for p in (pkg/'E/code').glob('*.py')}
    convert=str(PROJECT/'env/miniforge3/envs/convert_nuplan/bin/python');gate=str(PROJECT/'env/miniforge3/envs/unitraj_cu128/bin/python')
    uni=PROJECT/'isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
    unitraj={'root':str(uni),'source_sha256':{'unitraj/datasets/base_dataset.py':'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
      'unitraj/datasets/autobot_dataset.py':'620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41'}}
    for rel,digest in unitraj['source_sha256'].items():assert sha(uni/rel)==digest
    cfg=json.loads(config.read_text());identity={'pid':sched.pid,'start_ticks':ticks(sched.pid),'argv':sched.args,'code_files':[bind(pkg/'C'/f) for f in cfiles]}
    plan={'schema':'task-d-executable-continuation-v1','mode':'ISOLATION_E2E','run_id':root.name,
      'cohort_kind':'REGISTERED_TINY_V0_6','registered_tiny_cohort':bind(pkg/'E/config/tiny_test_batches.json'),
      'authorization':{k:False for k in ('production','continuation','wayformer','full_h5','training')},
      'execution':{'maximum_conversion_processes':1,'internal_threads':1,'load_data_workers':1,'gpu':False,'model':'autobot'},
      'controller':bind(pkg/'D/production_cli.py'),'controller_support_files':[bind(p) for p in sorted((pkg/'D').glob('*.py')) if p.name!='production_cli.py'],
      'formal_plan':bind(source_path),'batch_ids':[b['batch_id'] for b in batches],'already_completed_batch_ids':[],
      'scheduler_config':bind(config),'endpoint':cfg['endpoint'],'scheduler_identity':identity,'rpc_timeout_seconds':30,
      'isolation_root':str(root),'output_namespace':str(root/'run'),'gate_environment':'unitraj_cu128',
      'forbidden_production_paths':[str(PROJECT/'runtime/cross_stage_scheduler_v1'/n) for n in ('cross_stage_ledger.sqlite3','cross_stage_ledger.sqlite3-wal','cross_stage_ledger.sqlite3-shm','scheduler.sock')],
      'components':{'dispatcher':{'entry':bind(pkg/'D/c_dispatch_adapter.py'),'python':convert,'timeout_seconds':1200,'synthetic':False,'result_transport':'stdout_json'},
        'sample_writer':{'entry':bind(pkg/'E/code/run_dynamic_autobot_sample.py'),'python':gate,'timeout_seconds':1200,'synthetic':False}},
      'shared_reservation_function':bind(pkg/'C/reservation_semantics_v1.py'),'corrected_checker':bind(pkg/'E/code/corrected_target_gate.py'),
      'completed_batch_evidence':[],'batch_limits':limits,'runtime_cbound':cbounds,
      'budget_policy':{'per_recording_overhead_upper_bytes':1048576,'per_batch_index_overhead_upper_bytes':1048576,'index_scalable_bytes_per_remaining_anchor':5376},
      'native_C':{'code_root':str(pkg/'C'),'code_sha256':cfiles,'dbroot':str(PROJECT/'data/extracted/nuplan_v1.1_split_v2'),
        'map_root':str(PROJECT/'data/raw/nuplan/maps/extracted/nuplan-maps-v1.0')},
      'native_E':{'entry':bind(pkg/'E/code/run_dynamic_autobot_sample.py'),'template':bind(pkg/'E/config/runtime_tiny.template.json'),
        'python':gate,'timeout_seconds':1200,'artifact_root_field':'batch_artifact_root','code_sha256':efiles,
        'read_config':bind(pkg/'E/config/autobot_read_config.json'),'unitraj':unitraj,
        'plan_overrides':{'registered_tiny':{'source':bind(pkg/'E/config/tiny_test_batches.json'),'registry':bind(pkg/'E/config/registered_tiny/REGISTRY.json')}}}}
    path=root/'config/PLAN.json';save(path,plan)
    approval={'approved':True,'mode':'ISOLATION_E2E','plan_sha256':sha(path),'batch_ids':plan['batch_ids'],
      'endpoint':plan['endpoint'],'scheduler_config_sha256':plan['scheduler_config']['sha256'],'output_namespace':plan['output_namespace'],
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
    ap=root/'config/ISOLATED_TEST_APPROVAL.json';save(ap,approval)
    return plan,path,ap

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args();root=a.root.resolve();pkg=Path(__file__).resolve().parent
    assert root.parent==PROJECT/'isolation' and root.name.startswith('d26_e2e_') and pkg==root/'package'
    assert not (root/'run').exists() and not (root/'ledger').exists()
    os.environ.update(ENV)
    # Bootstrap metadata/package/logs are bounded by one fixed-overhead envelope.
    for name in ('ledger','config','bootstrap','work'):(root/name).mkdir(exist_ok=name=='bootstrap')
    for name in ('tmp','mpl','cache'):(root/'work'/name).mkdir()
    os.environ.update({'TMPDIR':str(root/'work/tmp'),'TMP':str(root/'work/tmp'),'TEMP':str(root/'work/tmp'),'MPLCONFIGDIR':str(root/'work/mpl'),'XDG_CACHE_HOME':str(root/'work/cache')})
    pre=command(['nvidia-smi']);assert pre['exit_code']==0;save(root/'bootstrap/nvidia.json',pre)
    files=json.loads((pkg/'FILES.json').read_text())
    for rel,digest in files.items():assert sha(pkg/rel)==digest,rel
    before=production_snapshot();save(root/'bootstrap/production_before.json',before)
    assert all(x['stdout'].split()==['893054'] for x in before['openers'].values())
    assert shutil.disk_usage(root).free>4000000000000+1073741824
    endpoint={'kind':'unix','path':str(root/'s.sock')};assert len(endpoint['path'].encode())<104
    cfg={'schema':'cross-stage-budget-config-v1','project_root':str(root),'ledger_path':str(root/'ledger/isolated.sqlite3'),
      'reserve_free_bytes':4000000000000,'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536,
      'endpoint':endpoint,'budgets':{s:{'cap_bytes':cap,'fixed_overhead_bytes':4294967296} for s,cap in
      [('scenes',900000000000),('autobot_h5',1100000000000),('wayformer_h5',2250000000000)]},'legacy_committed':[]}
    cp=root/'config/isolated.json';save(cp,cfg)
    argv=['/usr/bin/python3','-B',str(pkg/'C/production_entry.py'),'--config',str(cp),'serve']
    out=(root/'bootstrap/scheduler.stdout').open('xb');err=(root/'bootstrap/scheduler.stderr').open('xb')
    sched=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root/'work',start_new_session=True)
    save(root/'bootstrap/scheduler.launch.json',{'pid':sched.pid,'start_ticks':ticks(sched.pid),'argv':argv})
    cli_code=None
    try:
        for _ in range(100):
            if Path(endpoint['path']).exists():break
            if sched.poll() is not None:raise RuntimeError('isolated scheduler exited')
            time.sleep(.1)
        else:raise RuntimeError('isolated socket not ready')
        plan,pp,ap=make_plan(root,pkg,cp,sched)
        sys.path.insert(0,str(pkg/'D'))
        from bound_io import configure_accounting,load_module,run_captured
        from rpc_accounting import AccountedFiles,RPC
        sizing=load_module(plan['shared_reservation_function'],'d_launch_sizing')
        evidence=root/'launch_evidence';evidence.mkdir()
        configure_accounting(AccountedFiles(endpoint,evidence,sha(pp),sizing))
        # No CLI bootstrap ACTIVE token remains when C performs quiescence checks.
        actual=['/usr/bin/python3','-B',str(pkg/'D/production_cli.py'),'run','--plan',str(pp),'--plan-sha256',sha(pp),
          '--approval',str(ap),'--approval-sha256',sha(ap)]
        cli_code,stdout,stderr=run_captured(actual,3600,evidence,'actual_cli',dict(os.environ),sha(pp))
        configure_accounting(None)
        save(root/'bootstrap/ledger_final.json',RPC(endpoint).call('status'))
        after=production_snapshot();save(root/'bootstrap/production_after.json',after)
        assert before['normalized_records_sha256']==after['normalized_records_sha256'],'production business records changed'
        allocated=sum(p.stat().st_blocks*512 for p in root.rglob('*') if p.is_file() and not (root/'run') in p.parents and not evidence in p.parents)
        save(root/'bootstrap/RESULT.json',{'status':'PASS' if cli_code==0 else 'FAIL','cli_exit_code':cli_code,
          'actual_cli':actual,'plan_sha256':sha(pp),'production_records_unchanged':True,'production_operations':False,
          'bootstrap_allocated_bytes':allocated,'bootstrap_fixed_overhead_bytes':4294967296,'bootstrap_within_envelope':allocated<4294967296,
          'run_final':json.loads((root/'run/FINAL.json').read_text()) if (root/'run/FINAL.json').exists() else None})
    finally:
        # Only the newly created isolated scheduler, after our finite direct child exited.
        if cli_code is not None and sched.poll() is None:
            assert ticks(sched.pid)==json.loads((root/'bootstrap/scheduler.launch.json').read_text())['start_ticks']
            sched.terminate();sched.wait(timeout=15)
            save(root/'bootstrap/scheduler.exit.json',{'pid':sched.pid,'exit_code':sched.returncode,'production_touched':False})
        out.close();err.close()
    return 0 if cli_code==0 else 1

if __name__=='__main__':
    try:raise SystemExit(main())
    except Exception as exc:
        print(json.dumps({'status':'STOP','error':type(exc).__name__+': '+str(exc)}),file=sys.stderr);raise
