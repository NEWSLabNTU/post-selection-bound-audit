"""Local-only final binding builder. Never creates an approved document or deploys."""
import argparse,copy,hashlib,importlib.util,json,sys
from pathlib import Path, PurePosixPath

PROJECT=PurePosixPath('/mnt/disk1/thsxw/unitraj_av2_v1')
PACKAGE=PROJECT/'code/task_D_continuation_v0_27'
RUN=PROJECT/'runtime/task_D_train_s02_continuation_v0_27'
FORMAL_SHA='ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4'
CONFIG_SHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,value):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--official',type=Path,required=True)
    ap.add_argument('--e-root',type=Path,required=True);ap.add_argument('--e-template',required=True)
    ap.add_argument('--output-dir',default='outputs_final')
    args=ap.parse_args(); here=Path(__file__).resolve().parent; ws=here.parent; official=args.official
    inventory={}; relocations={}
    def bind(local,remote,digest=None,deploy=True):
        local=Path(local).resolve(); actual=sha(local)
        if digest is not None and actual!=digest:raise ValueError('source hash differs: '+str(local))
        remote=str(remote)
        item={'local_source':str(local),'remote_path':remote,'sha256':actual,'size':local.stat().st_size,'deployment_required':deploy}
        if remote in inventory and inventory[remote]!=item:raise ValueError('conflicting deployment path')
        inventory[remote]=item
        return {'path':remote,'sha256':actual}
    formal_file=official/'task_D_v0_24_frozen_sample_runtime_binding/outputs/MACHINE_PLAN_V0_24.json'
    formal=load(formal_file); formal_bind=bind(formal_file,PACKAGE/'inputs/FORMAL_PLAN.json',FORMAL_SHA)
    def input_file(blob):
        if blob['sha256'] in relocations:return
        item=bind(blob['path'],PACKAGE/'inputs'/blob['sha256']/Path(blob['path']).name,blob['sha256'])
        relocations[item['sha256']]=item['path']
    for item in (formal['a_list'],formal['fixed_dispatch'],*formal['read_configs'].values()):input_file(item)
    for b in formal['batches']:
        for item in (b['identities'],b['sample'],b['a_targets'],*b['models'].values()):input_file(item)
    previous=load(ws/'task_D_v0_25_actual_cli_preparation/outputs/PRODUCTION_INPUT_BINDINGS.json')
    if previous['formal_plan']['sha256']!=FORMAL_SHA:raise ValueError('capacity source formal plan differs')
    dbinds={p.name:bind(p,PACKAGE/'D'/p.name) for p in sorted((here/'code').glob('*.py'))}
    croot=official/'task_C_v1_8/code'; eroot=args.e_root
    cbinds={p.name:bind(p,PACKAGE/'C'/p.name) for p in sorted(croot.glob('*.py'))}
    ebinds={p.name:bind(p,PACKAGE/'E/code'/p.name) for p in sorted((eroot/'code').glob('*.py'))}
    template_file=eroot/'config'/args.e_template; template=load(template_file)
    if template['mode']!='PRODUCTION' or template.get('cohort_kind','FORMAL_20')!='FORMAL_20':
        raise ValueError('E production template is not delivered; do not use isolation template')
    if not template['authorization'] or any(x is not False for x in template['authorization'].values()):
        raise ValueError('E template grants authority')
    template_bind=bind(template_file,PACKAGE/'E/config'/args.e_template)
    read_config=bind(eroot/'config/autobot_read_config.json',PACKAGE/'E/config/autobot_read_config.json',formal['read_configs']['autobot']['sha256'])
    sys.path.insert(0,str(eroot/'code'))
    spec=importlib.util.spec_from_file_location('d_plan_bound_e',eroot/'code/run_dynamic_autobot_sample.py')
    ew=importlib.util.module_from_spec(spec);sys.modules[spec.name]=ew;spec.loader.exec_module(ew)
    from reservation_semantics_v1 import reservation_for_logical_limit
    if ebinds['reservation_semantics_v1.py']['sha256']!=cbinds['reservation_semantics_v1.py']['sha256']:
        raise ValueError('shared reservation functions differ')
    limits=copy.deepcopy(previous['batch_limits'])
    for b in formal['batches'][1:]:
        item=limits[b['batch_id']];size=ew.limits_for(b['sample_targets_per_model'],template['limits'])
        item['autobot_logical_bytes']=size['logical_limit_bytes'];item['autobot_reservation_bytes']=size['reservation_bytes']
        policy=previous['budget_policy']
        item['index_logical_bytes']=max(16777216,policy['reservation_capacity_multiplier']*(policy['per_batch_index_overhead_upper_bytes']+b['anchors']*policy['index_scalable_bytes_per_remaining_anchor']))
        item['index_reservation_bytes']=reservation_for_logical_limit(logical_limit_bytes=item['index_logical_bytes']).reservation_bytes
    config_local=ws/'task_D_v0_24_frozen_sample_runtime_binding/upstream/task_C_v1_2/config/production.json'
    config_remote=PROJECT/'configs/task_C_cross_stage_ledger_v1_0/production.json'
    cfg=load(config_local);config_bind=bind(config_local,config_remote,CONFIG_SHA,False)
    service_files=[]
    for name in ('cross_stage_ledger.py','ledger_client.py','native_h5_ledger_adapter.py','production_entry.py'):
        service_files.append(bind(official/'task_C_v1_2/code'/name,PROJECT/'code/task_C_cross_stage_ledger_v1_2'/name,deploy=False))
    launch=load(ws/'task_D_v0_13_stale_socket_restart_and_gate_failure/server_results/launch_v1_2_held_recovery_retry1_20261024_121342/launch.json')
    tick=launch['proc_stat_field_22']
    if tick!=629264735 or launch['pid']!=893054:raise ValueError('recorded scheduler identity differs')
    old=ws/'task_D_v0_12_held_preserving_gate_recovery'
    held={'binding':bind(old/'config/HELD_EXCEPTION_BINDING.json',PACKAGE/'inputs/HELD_EXCEPTION_BINDING.json','31bc0e9f9758ba82bb42fd99a9357e0fe018155f0dffe995c83698ee513b059e'),
      'checker':bind(old/'code/held_exception.py',PACKAGE/'D_legacy/held_exception.py','8ad80b1232eeb9e6ec56520b83629c43ea69e846a77aea40bef308994fe60c87'),
      'bridge':cbinds['main_controller_held_exception.py']}
    mroot=ws/'task_D_v0_7_first_batch_limited_plan/morning_readback_v0_1'
    first={'batch_id':formal['batches'][0]['batch_id'],'scene_root':str(PROJECT/'data/scenarionet/train-s02-batch-0001'),
      'conversion_evidence':bind(mroot/'MORNING_READBACK.json',PACKAGE/'evidence/MORNING_READBACK.json'),
      'corrected_gate_evidence':bind(ws/'task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture/evidence/CORRECTED_GATE_EVIDENCE.json',PACKAGE/'evidence/CORRECTED_GATE_EVIDENCE.json'),
      'scene_identity_evidence':bind(ws/'task_D_v0_14_ego_gate_readonly_diagnosis/evidence/READONLY_REASSESSMENT_RESULT.json',PACKAGE/'evidence/READONLY_REASSESSMENT_RESULT.json'),
      'batch_index':bind(mroot/'results/batch_index.json',PROJECT/'runtime/task_D_train_s02_batch_0001_v0_7_attempt2/results/batch_index.json',deploy=False),
      'manifest':bind(mroot/'production_manifest.json',PROJECT/'data/scenarionet/train-s02-batch-0001/production_manifest.json',deploy=False)}
    tiny=load(ws/'task_D_v0_26_actual_adapters/server_evidence/config/PLAN.json')
    gate_python=str(PROJECT/'env/miniforge3/envs/unitraj_cu128/bin/python')
    convert_python=str(PROJECT/'env/miniforge3/envs/convert_nuplan/bin/python')
    plan={'schema':'task-d-executable-continuation-v1','mode':'PRODUCTION','cohort_kind':'FORMAL_20',
      'run_id':'task-d-train-s02-continuation-v0-27','authorization':copy.deepcopy(previous['authorization']),
      'controller':dbinds['production_cli.py'],'controller_support_files':[v for k,v in dbinds.items() if k!='production_cli.py'],
      'execution':{'maximum_conversion_processes':1,'internal_threads':1,'load_data_workers':1,'gpu':False,'model':'autobot'},
      'future_four_process_capability':'NOT_IMPLEMENTED_NOT_VERIFIED_NOT_ENABLED',
      'formal_plan':formal_bind,'relocations':relocations,'batch_ids':previous['batch_ids'],
      'already_completed_batch_ids':previous['already_completed_batch_ids'],'first_batch_reuse':first,
      'completed_batch_evidence':[first[k] for k in ('conversion_evidence','corrected_gate_evidence','scene_identity_evidence')],
      'scheduler_config':config_bind,'endpoint':cfg['endpoint'],'rpc_timeout_seconds':30,
      'scheduler_identity':{'pid':893054,'start_ticks':tick,'argv':['/usr/bin/python3','-B',str(PROJECT/'code/task_C_cross_stage_ledger_v1_2/production_entry.py'),'--config',str(config_remote),'serve'],'code_files':service_files},
      'held_exception':held,'output_namespace':str(RUN),'gate_environment':'unitraj_cu128',
      'shared_reservation_function':cbinds['reservation_semantics_v1.py'],'corrected_checker':ebinds['corrected_target_gate.py'],
      'batch_limits':limits,'budget_policy':previous['budget_policy'],
      'components':{'dispatcher':{'entry':dbinds['c_dispatch_adapter.py'],'python':convert_python,'timeout_seconds':21600,'synthetic':False,'result_transport':'stdout_json'},
        'sample_writer':{'entry':ebinds['run_dynamic_autobot_sample.py'],'python':gate_python,'timeout_seconds':3600,'synthetic':False}},
      'native_C':{'code_root':str(PACKAGE/'C'),'code_sha256':{k:v['sha256'] for k,v in cbinds.items()},
        'dbroot':tiny['native_C']['dbroot'],'map_root':tiny['native_C']['map_root']},
      'native_E':{'entry':ebinds['run_dynamic_autobot_sample.py'],'template':template_bind,'python':gate_python,'timeout_seconds':3600,
        'artifact_root_field':'batch_artifact_root','code_sha256':{k:v['sha256'] for k,v in ebinds.items()},'read_config':read_config,
        'unitraj':tiny['native_E']['unitraj'],'plan_overrides':{}},
      'stage_budgets':cfg['budgets'],'reserve_free_bytes':cfg['reserve_free_bytes'],
      'ordinary_sample_expected_not_observed':previous['ordinary_sample_totals'],
      'stop_rules':['No separately approved exact plan -> no run','Existing output -> stop; no automatic resume',
        'Changed hash/identity, new ACTIVE/HELD, exhausted capacity/stage/4TB df -> stop',
        'Child failure or timeout -> stop; no retry; timed-out child may remain alive and requires read-only inspection',
        'Actual AutoBot sample checker failure -> stop before next batch',
        'Completion forecast updated only at successful batch boundaries; exceeding any cap -> stop',
        'End after batch0020; never Wayformer, full H5, training, schema migration or scheduler restart'],
      'consumer_rule':'Only accepted batch receipts generate later input registries; verify exact manifest/index/artifact hashes before use. No tree scanning or every-epoch rehash.',
      'gate_scope':'AutoBot fixed recording-maximum stress samples only, not complete shared-scene semantics. Correct Wayformer gate binding before its H5 stage; common defects remain retrospective.',
      'runtime_work_paths':{'conversion':'each recording/.runtime','writer':'each batch/autobot_sample','controller':'output namespace'},
      'deployment_state':'NOT_DEPLOYED_NO_PRODUCTION_APPROVAL'}
    out=here/args.output_dir;out.mkdir(exist_ok=True)
    path=out/'MACHINE_PLAN_V0_27.json';save(path,plan)
    approval={'approved':False,'mode':'PRODUCTION','plan_sha256':sha(path),'batch_ids':plan['batch_ids'],'endpoint':plan['endpoint'],
      'scheduler_config_sha256':CONFIG_SHA,'output_namespace':str(RUN),'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
    save(out/'PRODUCTION_APPROVAL_PENDING.json',approval)
    inventory[str(PACKAGE/'config/MACHINE_PLAN_V0_27.json')]={'local_source':str(path),'remote_path':str(PACKAGE/'config/MACHINE_PLAN_V0_27.json'),'sha256':sha(path),'size':path.stat().st_size,'deployment_required':True}
    save(out/'DEPLOYMENT_INVENTORY.json',{'schema':'task-d-deployment-inventory-v1','deployment_executed':False,'files':list(inventory.values())})
    save(out/'BUILD_RECEIPT.json',{'plan_sha256':sha(path),'authorization_approved':False,'production_executed':False,
      'ordinary_expected':previous['ordinary_sample_totals'],'files_bound':len(inventory),'source_formal_sha256':FORMAL_SHA,
      'entry_sha256':dbinds['production_cli.py']['sha256'],'native_e_sha256':ebinds['run_dynamic_autobot_sample.py']['sha256'],
      'capacity_domain':'E limits_for operational ceilings; C shared sizing; scene prior/mean not replaced',
      'timeouts_seconds':{'dispatcher_per_batch':21600,'autobot_writer':3600,'rpc':30},
      'index_capacity_rule':'max(16MiB, 2*(24576 + 5376*batch_anchor_count)); operational ceiling, not a population estimate'})
    print(json.dumps({'status':'PENDING_PRODUCTION_APPROVAL_NOT_DEPLOYED','plan_sha256':sha(path),'files':len(inventory)}))


if __name__=='__main__':main()
