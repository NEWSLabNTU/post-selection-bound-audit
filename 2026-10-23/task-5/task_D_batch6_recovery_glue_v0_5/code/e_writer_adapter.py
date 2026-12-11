"""D invokes E's actual CLI unchanged, via its actual pre-reserved-token API."""
import json
import os
import sys
from pathlib import Path
from bound_io import Rejected,binding,load_bound,load_module,read_bound,run_captured,write_new
from rpc_accounting import RPC


def prepare_writer(plan,request,work):
    """Accounted request + exact E v0.13 authority derivation, before H5 reserve."""
    native=plan['native_E'];entry=read_bound(native['entry']);template=load_bound(native['template'])
    for name,digest in native['code_sha256'].items():read_bound({'path':str(entry.parent/name),'sha256':digest})
    # E owns its engineering ceilings; D calls that function, not another copy.
    sys.path.insert(0,str(entry.parent))
    try:module=load_module(native['entry'],'task_e_dynamic_limits_bound')
    finally:sys.path.pop(0)
    batch=dict(request['batch']);locations=plan.get('relocations',{})
    for field in ('sample','identities','a_targets'):
        batch[field]={**batch[field],'path':str(read_bound(batch[field],locations))}
    batch['models']={m:{**v,'path':str(read_bound(v,locations))} for m,v in batch['models'].items()}
    expected=load_bound(batch['models']['autobot'])
    limits=module.limits_for(expected['expected_target_count'],template['limits'])
    if limits['logical_limit_bytes']!=request['logical_limit_bytes'] or limits['reservation_bytes']!=request['reservation_bytes']:
        raise Rejected('D plan/E operational capacity mismatch before reserve')
    runtime={**template,**native.get('plan_overrides',{}),'replace_before_run':False,
      'python':native['python'],'isolation_root':plan.get('isolation_root'),
      'ledger_config':plan['scheduler_config'],
      'read_config':native['read_config'],'unitraj':native['unitraj'],'code_sha256':native['code_sha256']}
    runtime['mode']='PRODUCTION' if plan['mode']=='PRODUCTION' else 'REAL_SNAPSHOT_ISOLATION'
    if runtime.get('cohort_kind','FORMAL_20')=='FORMAL_20':runtime['formal_plan']=plan['formal_plan']
    rootfield=native['artifact_root_field']
    batch.update(model_window_frames=81,writer_output_root=request['output_root'],
      scene_manifest=request['scene_manifest'],conversion_binding=request['conversion_binding'],
      scenario_root=request['scenario_root'],dataset_mapping=request['dataset_mapping'],
      logical_limit_bytes=limits['logical_limit_bytes'],reservation_bytes=limits['reservation_bytes'])
    batch[rootfield]=request['artifact_root']
    if (plan.get('continuation_mode')=='batch6_recovery'
        and request['batch_id']=='train-s02-batch-0006' and 'readonly_scene_reuse' in request):
        batch.update(readonly_scene_reuse=request['readonly_scene_reuse'],batch_index=request['batch_index'])
    runtime['batches']=[batch]
    proof=None
    if plan['mode']=='PRODUCTION':
        from production_cli import authorize
        authority=request['external_approval']
        if authority!=request['approval']:raise Rejected('E approval differs from D CLI approval')
        authorize(plan,request['plan_sha256'],authority['path'],authority['sha256'])
        admission=load_bound(request['admission'])
        if (admission.get('state')!='ADMITTED' or admission.get('next_batch_id')!=request['batch_id']
            or admission.get('plan_sha256')!=request['plan_sha256']):
            raise Rejected('E request admission is not bound to this exact plan/batch')
        rp=Path(work)/'e_writer.request.json';write_new(rp,request)
        runtime['controller_plan']=request['plan'];runtime['controller_request']=binding(rp)
        proof=module.validate_production(runtime,batch,authority['path'],authority['sha256'],entry)
        module.validate_boundary(runtime,batch,load_bound(plan['scheduler_config']),proof)
    return runtime,limits,entry,module,proof


def run_writer(plan,request,work):
    native=plan['native_E']
    runtime,limits,entry,module,proof=prepare_writer(plan,request,work)
    ep=Path(work)/'e_runtime_plan.json';write_new(ep,runtime)
    output=Path(request['output_root'])
    if output.exists() or output.is_symlink():raise Rejected('E output already exists')
    rpc=RPC(plan['endpoint'],plan['rpc_timeout_seconds'])
    task=plan['run_id']+'-'+request['batch_id']+'-autobot-sample'
    reserve=rpc.call('reserve',task_id=task,stage='autobot_h5',component='dynamic_autobot_sample',
                     output_root=str(output),bytes_requested=limits['reservation_bytes'])
    token=reserve['token']
    env=dict(os.environ);env.update(module.ENV)
    argv=[native['python'],'-B',str(entry),'--plan',str(ep),'--plan-sha256',binding(ep)['sha256'],
          '--batch-id',request['batch_id'],'--reservation-token',token]
    if plan['mode']=='PRODUCTION':
        argv+=['--approval',request['external_approval']['path'],'--approval-sha256',request['external_approval']['sha256']]
    code,out,err=run_captured(argv,native['timeout_seconds'],work,'e_native',env,binding(ep)['sha256'])
    try:result=json.loads(out.decode())
    except Exception as exc:raise Rejected('E stdout receipt missing/invalid; reconcile token '+token) from exc
    write_new(Path(work)/'e_native_receipt.json',result)
    if code!=0 or result.get('status')!='PASS':
        # E preflight exit 2 happens before its hold handler. Mark only a freshly
        # proven ACTIVE, exited child's reservation; never retry uncertain hold.
        if code==2:
            rows=[r for r in rpc.call('status')['reservations'] if r['token']==token]
            if len(rows)==1 and rows[0]['state']=='ACTIVE':
                adapter=load_module({'path':str(entry.parent/'native_h5_ledger_adapter.py'),
                         'sha256':native['code_sha256']['native_h5_ledger_adapter.py']},'task_e_accounting_read')
                held=rpc.call('hold',token=token,actual_written_bytes=adapter.tree_allocated_bytes(output),
                              reason='E preflight rejected; direct child exited; no retry')
                write_new(Path(work)/'e_preflight_hold.json',held)
        raise Rejected('E failed once; no next batch: '+str(result.get('error')))
    if result.get('writer_sha256')!=native['entry']['sha256'] or result.get('plan_sha256')!=binding(ep)['sha256']:
        raise Rejected('E actual writer/plan binding differs')
    if plan['mode']=='PRODUCTION' and result.get('external_authorization')!=proof:
        raise Rejected('E production parent authority receipt differs')
    if result.get('checker_returncode')!=0:raise Rejected('E checker subprocess did not pass')
    checker=result['checker'];execinfo=checker['checker_execution']
    if execinfo['code_sha256']!=plan['corrected_checker']['sha256']:
        raise Rejected('E actual checker code differs')
    if execinfo['plan_sha256']!=result['checker_evidence']['plan']['sha256']:
        raise Rejected('E checker plan binding differs')
    commit=result['commit']
    if commit['token']!=token or commit['path']!=str(output):raise Rejected('E commit token/root mismatch')
    normalized={'schema':'task-e-autobot-result-v1','status':'PASS','batch_id':request['batch_id'],
      'plan_sha256':request['plan_sha256'],'native_e_receipt':result,
      'source_index_binding':request['batch_index'], 'scene_manifest_binding':request['scene_manifest'],
      'target_artifact':{**result['h5'],'format':'native_h5'},
      'checker_sha256':execinfo['code_sha256'],'checker_result':result['checker_evidence']['stdout'],
      'reservation':{'token':token,'task_id':task,'output_root':str(output),'committed_bytes':commit['committed_bytes']}}
    final=Path(work)/'autobot.result.json';write_new(final,normalized)
    return normalized,binding(final)
