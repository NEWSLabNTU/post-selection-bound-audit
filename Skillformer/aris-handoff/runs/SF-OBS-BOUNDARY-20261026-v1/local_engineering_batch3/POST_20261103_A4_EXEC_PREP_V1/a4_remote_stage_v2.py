"""A4 remote stage v2: preserve the original whole-task timeout origin.

The task monotonic clock starts before module pins, plan/control authentication,
or calibration gating.  All other v1 behavior is intentionally unchanged.
"""
import argparse,hashlib,json,sys,time
from pathlib import Path
from datetime import datetime,timezone
REVIEWED = {'formal_a4_calibration_plan_gate_v1.py': '63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692', 'formal_calibration_run_v3.py': '92a938dfef6985f529b50ce9cb3b92c408a03f5a185f9c447e83f3120d2b78c9', 'formal_training_run_v4.py': '11f78031c87091725e16c88baadc846f28ade91dc5619ad97d17b14fdca75216', 'formal_training_boundary_v4.py': 'e2c4ee0cdb03c8cd5085f2b2e8cce336634a6946adcc79d191ff307ff9c730a6', 'formal_native_model_v2.py': 'ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6', 'formal_codec_train_v2.py': '469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26', 'formal_s6_train_v2.py': '3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4', 'formal_data_boundary_v5.py': '89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0', 'formal_data_boundary_v3.py': '4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b', 'formal_data_load_v5.py': '877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac', 'formal_data_load_v3.py': 'a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6', 'formal_data_store_v5.py': 'd5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b', 'formal_data_supervisor_v3.py': 'f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02', 'formal_time_grid_v3.py': '78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538'}
def require(ok,msg):
    if not ok:raise ValueError(msg)
def pin(p,cap=8<<20):
    f=Path(p['path']);require(f.is_absolute() and f.is_file() and not f.is_symlink() and f.stat().st_size<=cap,'pin path/cap differs')
    raw=f.read_bytes();require(len(raw)<=cap and hashlib.sha256(raw).hexdigest()==p['sha256'],'pin SHA differs');return raw
def run(spec,stage,preflight):
    started=time.monotonic()
    require(spec['status']=='READY_FOR_SEPARATE_USER_APPROVAL' and spec['schema']=='skillformer_a4_remote_action_v1'
        and spec['stage']==stage and spec['not_confirmatory'] is True,'A4 draft/identity differs')
    require({k:spec['module_sha256'].get(k) for k in REVIEWED}==REVIEWED,'reviewed A4 modules differ')
    module_root=Path(spec['module_root'])
    require(module_root.is_absolute(),'module root must be absolute')
    for name,expected in spec['module_sha256'].items():
        require(Path(name).name==name,'module name differs');pin({'path':str(module_root/name),'sha256':expected})
    sys.path.insert(0,str(module_root))
    from formal_a4_calibration_plan_gate_v1 import validate_plan
    plan=json.loads(pin(spec['plan']));validate_plan(plan)
    require(len(spec['reuse_conditions'])==5 and [x['condition'] for x in spec['reuse_conditions']]==[1,2,3,4,5]
        and all(x['evidence_locations'] for x in spec['reuse_conditions']),'five reuse evidence entries required')
    from formal_calibration_run_v3 import read_training_controls,calibration_gate,bounded_call,training_worker,accept_candidate
    entries={k:(Path(v['path']),v['sha256']) for k,v in spec['controls'].items()}
    extra={k:entries.pop(k) for k in ('preregistration','old_assets')}
    data,hashes=read_training_controls(entries,extra)
    scope=calibration_gate(data,hashes,Path(spec['output_dir']))
    req=scope['request'];training=req['training']
    require(req['calibration_stage']==stage,'A4 control stage differs')
    pi=plan['stages'][('codec-1','raw','output_only').index(stage)]['training']
    require(all(training[k]==v for k,v in pi.items() if k!='codec_reference_sha256'),'task/plan parameters differ')
    for role,parts in req['data_artifacts'].items():
        for kind,item in parts.items():
            require(plan['data_scope'][role+'_'+kind+'_manifest_sha256']==item['sha256'],'final manifest differs from plan')
    if stage=='codec-1':require(training['epochs']==400,'reuse route requires full registered codec process, not shortened pilot')
    else:
        require(training['updates']==spec['paired_provisional_updates'] and training['updates']<=spec['stage2_update_budget_cap'],'paired U/budget differs')
        completion=json.loads(pin(spec['codec_completion']))
        require(completion['schema']=='skillformer_training_completion_v3' and completion['status']=='ACCEPTED_BY_PARENT_SUPERVISOR'
            and completion['parent_supervision']=='SUCCESS' and completion['child_exit_code']==0
            and completion['checkpoint_sha256']==pi['codec_reference_sha256']==req['codec']['sha256']
            and spec['codec_completion']=={'path':req['codec']['completion_path'],'sha256':req['codec']['completion_sha256']},'same completed codec-1 reference required')
    if preflight:return dict(status='A4_PREFLIGHT_ONLY_NO_EXECUTION',stage=stage,arrays_read=False,gpu_used=False)
    require(spec['per_task_user_execution_authorized'] is True,'task execution not separately approved')
    seconds_left=(datetime.fromisoformat(scope['auth']['expires_at'])-datetime.now(timezone.utc)).total_seconds()
    deadline=min(started+scope['request']['limits']['seconds'],time.monotonic()+seconds_left)
    candidate=bounded_call(training_worker,(scope,deadline),deadline)
    return accept_candidate(scope,candidate,deadline)
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('stage',choices=['codec-1','raw','output_only']);p.add_argument('--spec',required=True);p.add_argument('--spec-sha256',required=True);p.add_argument('--preflight-only',action='store_true');a=p.parse_args(argv)
    try:result=run(json.loads(pin({'path':a.spec,'sha256':a.spec_sha256})),a.stage,a.preflight_only)
    except (OSError,ValueError,KeyError,TypeError,ImportError) as exc:print(str(exc),file=sys.stderr);return 2
    print(json.dumps(result,sort_keys=True));return 0
if __name__=='__main__':raise SystemExit(main())
