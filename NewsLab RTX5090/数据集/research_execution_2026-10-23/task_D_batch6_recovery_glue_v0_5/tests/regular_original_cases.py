"""Run the real CLI as subprocess; all datasets/adapters are clearly synthetic.

These tests prove D orchestration, not real RPC budgets or C/E conversion ability.
The server tiny E2E remains mandatory and is not replaced by these fixtures.
"""
import argparse
import copy
import csv
import gzip
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

PKG=Path(__file__).resolve().parents[1]


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bound(p):return {'path':str(p.resolve()),'sha256':sha(p)}
def write(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,sort_keys=True,indent=2)
    return bound(p)


def fixture(root, case, shared):
    root=root.resolve()
    root.mkdir()
    rows=[];batches=[]
    for n in range(1,4):
        targets=['track'+str(n)] + (['ego'] if n==3 else [])
        rows.append({'recording_id':'SYNTHETIC-rec-'+str(n),'actual_anchor_timestamp_us':n*1000000,
          'actual_anchor_token':'SYNTHETIC-token-'+str(n),'member_path':'SYNTHETIC.db',
          'model_timestamps_sha256':'f'*64,'eligible_vehicle_track_ids_json':json.dumps(targets),
          'eligible_vehicle_target_count':len(targets),'batch_id':'SYNTHETIC-batch-'+str(n)})
    def csvfile(p, data):
        with gzip.open(p,'wt',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
        return bound(p)
    a=csvfile(root/'A.csv.gz',rows);dispatch=csvfile(root/'dispatch.csv.gz',rows)
    rc=write(root/'read_config.json',{'synthetic':True,'load_data_workers':1})
    for r in rows:
        bid=r['batch_id'];sd=root/bid;sd.mkdir()
        ids=write(sd/'ids.json',[[r['recording_id'],r['actual_anchor_timestamp_us']]])
        sample=write(sd/'sample.json',{'batch_id':bid,'anchors':[r]})
        triples=[[r['recording_id'],r['actual_anchor_timestamp_us'],t] for t in sorted(json.loads(r['eligible_vehicle_track_ids_json']))]
        e=write(sd/'expected.json',{'model':'autobot','batch_id':bid,'a_sha256':a['sha256'],
          'sample_sha256':sample['sha256'],'read_config_sha256':rc['sha256'],
          'expected_training_triplets':triples,'expected_target_count':len(triples),
          'expected_ego_training_targets':sum(t[2]=='ego' for t in triples),'expected_scene_sdc_mappings':1})
        batches.append({'batch_id':bid,'recordings':1,'identities':ids,'sample':sample,
                        'a_targets':a,'models':{'autobot':e}})
    formal=write(root/'formal.json',{'a_list':a,'fixed_dispatch':dispatch,'batches':batches,
      'read_configs':{'autobot':rc},'budget':{'strata':{'scenario_allocated_mean_per_anchor_bytes':
      {'Q1':4096,'Q2':4096,'Q3':4096,'Q4':4096}}}})
    out=root/'run';old={'token':'SYNTHETIC-old','task_id':'SYNTHETIC-old','stage':'autobot_h5',
         'component':'SYNTHETIC-old','output_root':str(root/'old_absent'),'state':'HELD',
         'actual_written_bytes':0,'reserved_bytes':1073741824}
    rs=[old]
    for b in batches[1:]:
        bid=b['batch_id']
        for suffix,task,leaf in [('c','convert','scenes'),('e','autobot','autobot_sample')]:
            rs.append({'token':bid+'-'+suffix,'task_id':bid+'-'+task,'output_root':str(out/bid/leaf),
                       'state':'COMMITTED','actual_written_bytes':4096})
    for b in batches[1:]:
        bid=b['batch_id']
        rs.append({'token':bid+'-runtime','task_id':bid+'-runtime','output_root':str(out/bid/'runtime'),
                   'state':'CLOSED_RESIDUAL','actual_written_bytes':4096})
    status={'synthetic':True,'current_free_bytes':8000000000000,'inflight_unwritten_bytes':1073741824,
      'reserve_free_bytes':4000000000000,'reservations':rs,'stages':{s:{'committed_bytes':8192,
      'reserved_bytes':1073741824 if s=='autobot_h5' else 0,'fixed_overhead_bytes':4294967296,
      'cap_bytes':900000000000} for s in ('scenes','autobot_h5','wayformer_h5')}}
    if case=='budget_fail':status['stages']['scenes']['cap_bytes']=1
    if case=='df_fail':status['current_free_bytes']=4000000000000
    if case=='new_held':status['reservations'].append({**old,'token':'SYNTHETIC-new'})
    sb=write(root/'status.json',status)
    endpoint={'kind':'tcp','host':'127.0.0.1','port':1}
    cfg=write(root/'config.json',{'ledger_path':str(root/'isolated.sqlite'),'endpoint':endpoint})
    comp={'entry':bound(PKG/'tests/mock_component.py'),'python':sys.executable,'timeout_seconds':30,'synthetic':True}
    if case=='dispatch_timeout':comp['timeout_seconds']=1
    plan={'schema':'task-d-executable-continuation-v1','mode':'SYNTHETIC_CLI','test_case':case,
      'authorization':{k:False for k in ('production','continuation','wayformer','full_h5','training')},
      'execution':{'maximum_conversion_processes':1,'internal_threads':1,'load_data_workers':1,'gpu':False,'model':'autobot'},
      'controller':bound(PKG/'code/production_cli.py'),
      'controller_support_files':[bound(PKG/'code/bound_io.py'),bound(PKG/'code/budget_forecast.py')],
      'formal_plan':formal,'scheduler_config':cfg,'endpoint':endpoint,'isolation_root':str(root),
      'output_namespace':str(out),'forbidden_production_paths':['/NEVER/PRODUCTION'],
      'components':{'dispatcher':comp,'sample_writer':comp},'corrected_checker':bound(PKG/'tests/mock_component.py'),
      'shared_reservation_function':bound(shared),'batch_ids':[b['batch_id'] for b in batches[1:]],
      'already_completed_batch_ids':[batches[0]['batch_id']], 'synthetic_status':sb,'synthetic_old_held':old,
      'batch_limits':{b['batch_id']:{'autobot_logical_bytes':4096,'autobot_reservation_bytes':69632,
                                'max_recording_reservation_bytes':69632} for b in batches[1:]},
      'budget_policy':{'per_recording_overhead_upper_bytes':4096,'per_batch_index_overhead_upper_bytes':4096}}
    # Fixture-only adaptation for already-existing D0.46 separate runtime/index fields.
    plan['budget_policy']={'future_index_policy':'MAXIMUM_RESERVED_PER_REMAINING_INDEX'}
    for b in batches[1:]:
        plan['batch_limits'][b['batch_id']].update(index_maximum_reservation_bytes=134217728,
            recording_limits={'SYNTHETIC-rec':{'reservation_bytes':69632,'runtime':{'reservation_bytes':67174400}}})
    if case=='sample_hash':
        doc=json.loads(Path(formal['path']).read_text());doc['batches'][1]['sample']['sha256']='0'*64
        plan['formal_plan']=write(root/'formal_bad_sample.json',doc)
    if case=='model_expectation':
        doc=json.loads(Path(formal['path']).read_text());bad=json.loads(Path(batches[1]['models']['autobot']['path']).read_text())
        bad['expected_target_count']=999
        doc['batches'][1]['models']['autobot']=write(root/'bad_expected.json',bad)
        plan['formal_plan']=write(root/'formal_bad_model.json',doc)
    pb=write(root/'plan.json',plan)
    approval={'approved':True,'mode':'SYNTHETIC_CLI','plan_sha256':pb['sha256'],'batch_ids':plan['batch_ids'],
      'endpoint':endpoint,'scheduler_config_sha256':cfg['sha256'],'output_namespace':str(out),
      'cpu_processes':1,'internal_threads':1,'load_data_workers':1,
      **{k:False for k in ('wayformer','full_h5','training','retry','scheduler_restart','close_held')}}
    if case=='approval_wrong_plan':approval['plan_sha256']='0'*64
    ab=write(root/'SYNTHETIC_ONLY_APPROVAL.json',approval)
    return pb,ab,out


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--shared',type=Path,required=True);a=p.parse_args()
    a.output.mkdir()
    results=[]
    cases=('hard_stop','two_batch_loop','plan_hash','sample_hash','model_expectation','approval_wrong_plan',
           'budget_fail','df_fail','new_held','gate_fail','sdc_fail','dispatch_error','receipt_wrong_plan','dispatch_timeout')
    for case in cases:
        pb,ab,out=fixture(a.output/case,case,a.shared)
        argv=[sys.executable,'-B',str(PKG/'code/production_cli.py'),'run','--plan',pb['path'],
              '--plan-sha256', '0'*64 if case=='plan_hash' else pb['sha256'],
              '--approval',ab['path'],'--approval-sha256',ab['sha256']]
        r=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=60)
        calls=sorted(out.glob('*/dispatch.result.CALLED.json')) if out.exists() else []
        gates=sorted(out.glob('*/autobot.result.CALLED.json')) if out.exists() else []
        wanted={'hard_stop':(0,1,0),'two_batch_loop':(0,2,2),'gate_fail':(1,1,1),'sdc_fail':(1,1,1),
                'dispatch_error':(1,1,0),'receipt_wrong_plan':(1,1,0),'dispatch_timeout':(1,1,0)}.get(case,(1,0,0))
        actual=(r.returncode,len(calls),len(gates));ok=actual==wanted
        receipts=[json.loads(x.read_text()) for x in calls]
        if receipts:
            ok=ok and all(x['plan_sha256']==pb['sha256'] for x in receipts)
            ok=ok and [x['batch_id'] for x in receipts]==['SYNTHETIC-batch-'+str(i+2) for i in range(len(receipts))]
        item={'case':case,'pass':ok,'actual':actual,'expected':wanted,'argv':argv,
              'stdout':r.stdout,'stderr':r.stderr,'dispatch_receipts':receipts}
        write(a.output/(case+'.result.json'),item);results.append(item)
        if case=='dispatch_timeout':
            # This synthetic child is bounded to a two-second sleep; wait for its
            # natural exit, no signals, no retry or overlapping next test work.
            time.sleep(2)
    report={'status':'PASS_D_CLI_SYNTHETIC_ONLY' if all(r['pass'] for r in results) else 'FAIL',
            'cases':results,'real_C_E_integration':'NOT_RUN_PENDING_HANDOFF',
            'real_df_RPC_budget':'NOT_VERIFIED_BY_SYNTHETIC_FIXTURES','production_operations':0}
    write(a.output/'RESULT.json',report)
    print(json.dumps({'status':report['status'],'passed':sum(r['pass'] for r in results),'total':len(results)}))
    return 0 if all(r['pass'] for r in results) else 1


if __name__=='__main__':raise SystemExit(main())
