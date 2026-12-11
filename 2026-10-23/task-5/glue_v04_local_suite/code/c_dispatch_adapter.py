"""D-owned adapter: C1.10.1 separate runtime lifecycle and five-file index."""
import argparse
import contextlib
import json
import sys
from pathlib import Path
from bound_io import binding, configure_accounting, load_bound, load_module, read_bound, write_new
from rpc_accounting import AccountedFiles
from bind_runtime_rows import bind_rows


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    p.add_argument('--request-sha256',required=True);p.add_argument('--result',type=Path,required=True)
    a=p.parse_args();r=load_bound({'path':str(a.request),'sha256':a.request_sha256})
    plan=load_bound(r['plan']);source=load_bound(plan['formal_plan'])
    from production_cli import authorize,csv_rows,key
    authorize(plan,r['plan_sha256'],r['approval']['path'],r['approval']['sha256'])
    cfg=load_bound(r['scheduler_config']);specbind=plan['native_C']
    sizing=load_module(plan['shared_reservation_function'],'task_d_adapter_sizing')
    configure_accounting(AccountedFiles(plan['endpoint'],plan['output_namespace'],r['plan_sha256'],sizing))
    cdir=Path(specbind['code_root']).resolve()
    for name,digest in specbind['code_sha256'].items():read_bound({'path':str(cdir/name),'sha256':digest})
    sys.path.insert(0,str(cdir))
    from recording_dispatcher import RecordingDispatcher
    # Runtime rows are only bindings of the unchanged registered anchor identity.
    allrows=csv_rows(read_bound(source['fixed_dispatch'],plan.get('relocations')))
    rows=[x for x in allrows if x['batch_id']==r['batch_id']]
    if plan.get('runtime_cbound',{}).get(r['batch_id']):
        bound=load_bound(plan['runtime_cbound'][r['batch_id']])['rows']
        if [key(x) for x in bound]!=[key(x) for x in rows]:raise ValueError('prebound order/identity mismatch')
        for b,x in zip(bound,rows):
            for field in ('recording_id','actual_anchor_token','member_path','eligible_vehicle_track_ids_json'):
                if b[field]!=x[field]:raise ValueError('prebound/A mismatch: '+field)
            if b['expected_timestamps_sha256']!=x['model_timestamps_sha256']:raise ValueError('prebound timestamp mismatch')
    else:bound=bind_rows(rows,specbind['dbroot'])
    work=a.request.parent;batch_list=work/'c_runtime_batch.json'
    write_new(batch_list,{'rows':bound})
    batch=dict(r['batch'])
    for field in ('identities','sample','a_targets'):
        batch[field]={**batch[field],'path':str(read_bound(batch[field],plan.get('relocations')))}
    # C uses a derived execution view. Authority remains the separately verified
    # external approval, not the historical frozen plan or a hand-written flag.
    recovery = plan.get('continuation_mode') == 'batch6_recovery'
    if recovery:
        cp=read_bound(r['plan']);csha=r['plan_sha256']
    else:
        cview={'batches':[batch],'parent_plan':r['plan'],'approval':r['approval'],
               'authorization':{'production':plan['mode']=='PRODUCTION','continuation':plan['mode']=='PRODUCTION'}}
        cp=work/'c_execution_view.json';write_new(cp,cview);csha=binding(cp)['sha256']
    records=[]
    for i,rid in enumerate(r['recording_order']):
        rp=work/('recording-%06d.json'%i);write_new(rp,{'rows':[x for x in bound if x['recording_id']==rid]})
        limit=r['limits']['recording_limits'][rid]['logical_limit_bytes']
        records.append({'recording_id':rid,'list':binding(rp),
          'task_id':plan['run_id']+'-'+r['batch_id']+'-rec-%06d'%i,'component':'registered_scenes',
          'initial_logical_bytes':limit,'maximum_logical_bytes':limit,
          'runtime':{'task_id':plan['run_id']+'-'+r['batch_id']+'-runtime-%06d'%i,
            'component':'recording-runtime-v1.10',
            'initial_logical_bytes':r['limits']['recording_limits'][rid]['runtime']['logical_limit_bytes'],
            'maximum_logical_bytes':r['limits']['recording_limits'][rid]['runtime']['logical_limit_bytes']}})
    spec={'schema':'task-c-recording-dispatch-v1','batch_id':r['batch_id'],'split':'train',
          'mode':'PRODUCTION' if plan['mode']=='PRODUCTION' else 'ISOLATION',
          'isolation_root':plan.get('isolation_root'),'plan_sha256':csha,
          'execution':{'workers':1,'internal_threads':1,'gpu':False},'ledger_config':r['scheduler_config'],
          'output_root':r['output_root'],'code_sha256':specbind['code_sha256'],'batch_list':binding(batch_list),
          'lifecycle':'separate-runtime-preexit-held-postexit-close-v1',
          'sync_font_discovery':plan['sync_font_discovery'],
          'readonly_maps':plan['readonly_maps'],
          'recordings':records,'index':{'task_id':plan['run_id']+'-'+r['batch_id']+'-index',
          'component':'batch_index','allocation_policy':'five-file-rounded-plus-margin-v1',
          'maximum_reservation_bytes':r['limits']['index_maximum_reservation_bytes']},
          'dbroot':specbind['dbroot'],'map_root':specbind['map_root']}
    if recovery:
        spec.update(continuation_mode='batch6_recovery', operation='original_conversion',
                    external_approval=r['approval'], endpoint=r['endpoint'], plan=r['plan'],
                    held_exception=plan['held_exception'])
    sp=work/'c_dispatch_spec.json';write_new(sp,spec)
    held=None
    if plan.get('held_exception'):
        from main_controller_held_exception import ExactHeldExceptionValidator
        h=plan['held_exception'];held=ExactHeldExceptionValidator.approved_d_v0_12(
          database=Path(cfg['ledger_path']),binding_path=read_bound(h['binding']),checker_module_path=read_bound(h['checker']))
    cadmission={'state':'ADMITTED','next_batch_id':r['batch_id'],'plan_sha256':csha,'parent_admission':r['admission']}
    if recovery:cadmission['continuation_mode']='batch6_recovery'
    with contextlib.redirect_stdout(sys.stderr):
        native=RecordingDispatcher(held_exception_validator=held).dispatch(batch_id=r['batch_id'],
          plan_path=cp,plan_sha256=csha,dispatch_spec_path=sp,dispatch_spec_sha256=binding(sp)['sha256'],
          config_path=read_bound(r['scheduler_config']),endpoint=r['endpoint'],output_root=r['output_root'],
          admission=cadmission)
    from index_publisher import resolve_validated_index
    vp=work/'INDEX_VALIDATION_RECORD.json';write_new(vp,native['index_validation_record'])
    validated=resolve_validated_index(binding(vp),batch_id=r['batch_id'],plan_sha256=csha,
                                      requested_root=native['scene_root'])
    prods=validated['products'];manifest=load_bound(prods['scene_manifest.json'])
    costs=[]
    for item in manifest['scenes']:
        file=read_bound(item);st=file.stat()
        costs.append({'recording_id':item['recording_id'],'actual_anchor_timestamp_us':item['actual_anchor_timestamp_us'],
                      'allocated_bytes':st.st_blocks*512 if hasattr(st,'st_blocks') else st.st_size})
    receipts=[{'recording_id':x['recording_id'],'token':x['commit']['token'],
       'task_id':x['reservation']['task_id'],'output_root':x['output_root'],
       'committed_bytes':x['commit']['committed_bytes']} for x in native['recordings']]
    idx=native['index_commit']
    runtimes=[{'recording_id':x['recording_id'],'token':x['runtime_reservation']['token'],
        'task_id':x['runtime_reservation']['task_id'],'output_root':x['runtime_reservation']['output_root'],
        'committed_bytes':x['runtime_close']['committed_residual_bytes']} for x in native['recordings']]
    result={'schema':'task-c-recording-dispatch-result-v1','status':'PASS','request_sha256':a.request_sha256,
      'plan_sha256':r['plan_sha256'],'batch_id':r['batch_id'],'native_receipt':native,
      ('controller_plan' if recovery else 'derived_c_view'):binding(cp),'dispatch_spec':binding(sp),'recordings':receipts,'runtime_reservations':runtimes,
      'index_validation_record':binding(vp),'index_sizing':native['index_sizing'],
      'index_reservations':[{'token':idx['token'],'task_id':spec['index']['task_id'],
         'output_root':idx['path'],'committed_bytes':idx['committed_bytes']}],
      'scene_manifest':prods['scene_manifest.json'],'batch_index':prods['production_manifest.json'],
      'dataset_mapping':prods['dataset_mapping.pkl'],'conversion_binding':prods['conversion_binding.json'],
      'scenario_root':native['scene_root'],'artifact_root':r['output_root'],
      'scene_costs':costs,'total_committed_bytes':native['committed_bytes']}
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    try:main()
    except BaseException as exc:
        print(json.dumps({'status':'FAIL','error':str(exc),'native_failure':getattr(exc,'report',None)}),file=sys.stderr)
        raise
