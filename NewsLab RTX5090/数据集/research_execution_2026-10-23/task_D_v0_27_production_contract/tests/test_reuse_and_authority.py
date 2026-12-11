"""Local immutable evidence checks and pure authorization fixtures. No RPC/H5."""
import argparse,copy,json,sys
from pathlib import Path

PKG=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PKG/'code'))
from bound_io import binding,write_new,Rejected
from completed_batch_proof import validate_completed
from production_cli import authorize


def main():
    p=argparse.ArgumentParser();p.add_argument('--official',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    a.output.mkdir();ws=PKG.parent;results=[]
    source=json.loads((a.official/'task_D_v0_24_frozen_sample_runtime_binding/outputs/MACHINE_PLAN_V0_24.json').read_text(encoding='utf-8'))
    first=source['batches'][0];sample=json.loads(Path(first['sample']['path']).read_text(encoding='utf-8'))
    exp=json.loads(Path(first['models']['autobot']['path']).read_text(encoding='utf-8'))
    expected={first['batch_id']:{'triples':exp['expected_training_triplets'],
      'sample_ids':[(r['recording_id'],int(r['actual_anchor_timestamp_us'])) for r in sample['anchors']]}}
    mr=ws/'task_D_v0_7_first_batch_limited_plan/morning_readback_v0_1'
    spec={'batch_id':first['batch_id'],'scene_root':'/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001',
      'conversion_evidence':binding(mr/'MORNING_READBACK.json'),
      'corrected_gate_evidence':binding(ws/'task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture/evidence/CORRECTED_GATE_EVIDENCE.json'),
      'scene_identity_evidence':binding(ws/'task_D_v0_14_ego_gate_readonly_diagnosis/evidence/READONLY_REASSESSMENT_RESULT.json'),
      'batch_index':binding(mr/'results/batch_index.json'),'manifest':binding(mr/'production_manifest.json')}
    base={'mode':'PRODUCTION','already_completed_batch_ids':[first['batch_id']],'first_batch_reuse':spec}
    for case in ('reuse_exact','wrong_target_digest','wrong_sdc_detail','uncommitted_scene'):
        plan=copy.deepcopy(base);status=None
        if case=='wrong_target_digest':
            doc=json.loads(Path(spec['corrected_gate_evidence']['path']).read_text());doc['observed_target_ids_sha256']='0'*64
            path=a.output/'bad_target_evidence.json';write_new(path,doc);plan['first_batch_reuse']['corrected_gate_evidence']=binding(path)
        if case=='wrong_sdc_detail':
            doc=json.loads(Path(spec['scene_identity_evidence']['path']).read_text());doc['ego_scene_identity']['evidence'][0]['checks']['track_metadata_object_id_matches_sdc']=False
            path=a.output/'bad_sdc_evidence.json';write_new(path,doc);plan['first_batch_reuse']['scene_identity_evidence']=binding(path)
            gate=json.loads(Path(spec['corrected_gate_evidence']['path']).read_text());gate['corrected_result_sha256']=binding(path)['sha256']
            path=a.output/'bad_sdc_gate.json';write_new(path,gate);plan['first_batch_reuse']['corrected_gate_evidence']=binding(path)
        if case=='uncommitted_scene':status={'reservations':[]}
        try:proof=validate_completed(plan,source,expected,status);accepted=True;err=None
        except Rejected as exc:proof=None;accepted=False;err=str(exc)
        results.append({'case':case,'pass':accepted==(case=='reuse_exact'),'accepted':accepted,'proof':proof,'error':err})
    # These documents are local pure-function fixtures, not executable production plans.
    plan={'mode':'PRODUCTION','batch_ids':['FIXTURE-ONLY-batch-2'],
      'endpoint':{'kind':'tcp','host':'127.0.0.1','port':1},'scheduler_config':{'sha256':'f'*64},
      'output_namespace':str(a.output/'NEVER_EXECUTED')}
    plan_sha='a'*64
    approved={'approved':True,'mode':plan['mode'],'plan_sha256':plan_sha,'batch_ids':plan['batch_ids'],
      'endpoint':plan['endpoint'],'scheduler_config_sha256':'f'*64,'output_namespace':plan['output_namespace'],
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
    cases={'exact':{},'false':{'approved':False},'isolation_as_production':{'mode':'ISOLATION_E2E'},
      'wrong_plan':{'plan_sha256':'b'*64},'wrong_batches':{'batch_ids':['FIXTURE-ONLY-batch-3']},
      'extra_scope':{'training':True},'bool_worker':{'cpu_processes':True}}
    for name,delta in cases.items():
        path=a.output/('PURE_FUNCTION_FIXTURE_'+name+'.json');write_new(path,{**approved,**delta})
        try:authorize(plan,plan_sha,path,binding(path)['sha256']);ok=True;err=None
        except Rejected as exc:ok=False;err=str(exc)
        results.append({'case':'authority_'+name,'pass':ok==(name=='exact'),'accepted':ok,'error':err})
    report={'status':'PASS' if all(r['pass'] for r in results) else 'FAIL','cases':results,
      'rpc_calls':0,'new_H5_or_preprocessing':False,'production_execution':False,
      'scope':'Existing first-batch proof semantic validation and local pure-function authorization; not E production branch validation'}
    write_new(a.output/'RESULT.json',report);print(json.dumps({'status':report['status'],'passed':sum(r['pass'] for r in results),'total':len(results)}))
    return 0 if report['status']=='PASS' else 1


if __name__=='__main__':raise SystemExit(main())
