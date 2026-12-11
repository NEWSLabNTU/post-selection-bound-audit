"""Real read2 worker/CLI, gate and runner; only SSH Popen is substituted."""
import argparse
import ast
import base64
import copy
import gzip
import hashlib
import importlib.util
import io
import json
import os
import sqlite3
import subprocess
import sys
import uuid
from datetime import datetime,timedelta,timezone
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent))
import k_read2_common_v1 as c
import k_read2_gate_v1 as gate
import k_read2_runner_v1 as runner
import k_read2_remote_v1 as remote

OUT=None
EVENTS=[]


def pin(path):return {'path':str(path.resolve()),'sha256':c.sha(path)}
def put(path,value,lf=False):
    path.write_bytes(c.canon(value) if lf else c.canon(value).rstrip(b'\n'));return path


def cli(tool,args,label,expected=0):
    result=subprocess.run([sys.executable,'-I','-B',str(tool),*args],capture_output=True,timeout=650)
    file=OUT/(label+'.stdout.json');file.write_bytes(result.stdout);file.with_suffix('.stderr').write_bytes(result.stderr)
    EVENTS.append({'label':label,'tool':pin(tool),'exit':result.returncode,'expected':expected,'stdout':pin(file)})
    assert result.returncode==expected,(label,result.stderr.decode(errors='replace'))
    if expected==2:assert result.stdout==b''
    return file


class Sink(io.BytesIO):
    def close(self):self.saved=self.getvalue();super().close()


class SSH:
    def __init__(self,raw,timeout=False):
        self.stdin=Sink();self.stdout=io.BytesIO(raw);self.stderr=io.BytesIO(b'');self.timeout=timeout;self.killed=False
    def wait(self,timeout):
        if self.timeout and not self.killed:raise subprocess.TimeoutExpired('ssh',timeout)
        return -9 if self.killed else 0
    def kill(self):self.killed=True


def fixture():
    path=c.HERE.parent/'POST_20261103_K_IDEAL_GRID_ALIGN_V1/test_ideal_grid_align_v1.py'
    loader=importlib.util.spec_from_file_location('read2_production_writer_fixture',path)
    kg=importlib.util.module_from_spec(loader);loader.loader.exec_module(kg)
    kg.ROOT=OUT/'source';kg.ROOT.mkdir();(kg.ROOT/'actions').mkdir();(kg.ROOT/'commands').mkdir()
    fx,cert,accept,d1=kg.synthetic_fixture()
    parent='2021.05.14.00.00.02_veh-3';db=OUT/'A.db'
    con=sqlite3.connect(db)
    con.executescript('CREATE TABLE log(logfile TEXT); CREATE TABLE ego_pose(token BLOB PRIMARY KEY,timestamp INTEGER); CREATE TABLE lidar_pc(token BLOB PRIMARY KEY,timestamp INTEGER,ego_pose_token BLOB);')
    con.execute('INSERT INTO log VALUES (?)',(parent,));con.execute('INSERT INTO ego_pose VALUES (?,?)',(b'poseA001',3000000));con.execute('INSERT INTO lidar_pc VALUES (?,?,?)',(b'lidarA01',3000000,b'poseA001'));con.commit();con.close()
    spec=json.loads(fx.db_spec.read_bytes());spec['roles']=['A','D0','V0'];spec['parents']=[{'role':'A','parent_log':parent},*spec['parents']]
    spec['db_files'].insert(0,{'role':'A','parent_log':parent,'path':str(db),'size_bytes':db.stat().st_size,'mtime_ns':db.stat().st_mtime_ns})
    sp=put(OUT/'db_with_A_spec.json',spec)
    report=cli(c.HERE.parent/'POST_20261102_K_READ_TOOLS_V1/formal_k_db_metadata_read_v2.py',
        ['--spec',str(sp),'--spec-sha256',c.sha(sp)],'fixture_full_D2',3)
    checker=c.HERE.parent/'POST_20261102_K_READ1_EXEC_PREP_V1/verify_read1_d2_certificate_v2.py'
    accept=cli(checker,['--spec',str(sp),'--spec-sha256',c.sha(sp),'--report',str(report),'--report-sha256',c.sha(report),
        '--certificate',str(cert),'--certificate-sha256',c.sha(cert)],'fixture_MATCH')
    aroot=OUT/'A_store/A';(aroot/'exclusions').mkdir(parents=True)
    boundary=c.load_exact(c.TOOLS/'formal_data_boundary_v3.py','4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b','read2_fixture_boundary')
    ex=aroot/'exclusions'/(parent+'.json')
    ex.write_bytes(boundary.canonical({'parent_log':parent,'exclusions':[{'parent_log':parent,'grid_timestamp_us':8000000,'reason':'missing_history_grid'}],'A_future_validity':'UNCHECKED'}))
    rec={'schema':'skillformer_parent_engineering_receipt_v2','contract_id':c.CONTRACT,'status':'ENGINEERING_ACCEPTED',
        'role':'A','parent_log':parent,'numeric_arrays_read_by_receipt':False,'role_output_dir':str(aroot),
        'records':7,'exclusion_count':1,'exclusions':{**pin(ex),'count':1,'size_bytes':ex.stat().st_size},
        'manifests':{'inputs':{'path':str(aroot/'MUST_NOT_READ_A_MANIFEST.json'),'sha256':'0'*64}},'numeric_artifacts':[]}
    ap=OUT/'A_receipt.json';ap.write_bytes(boundary.canonical(rec))
    catalog={'schema':'skillformer_read2_receipt_catalog_v1','parents':spec['parents'],
        'receipts':[{'role':'A','parent_log':parent,**pin(ap)},*fx.receipts],
        'A_acceptance_snapshot':{'schema':'skillformer_read2_A_acceptance_snapshot_v1',
            'as_of_utc':datetime.now(timezone.utc).isoformat(),'source_description':'SYNTHETIC acceptance snapshot',
            'parents':[{'parent_log':parent,'status':'ENGINEERING_ACCEPTED'}]}}
    local={'d2_report':pin(report),'acceptance':pin(accept),'certificate':pin(cert),'certificate_action':pin(fx.cert_action)}
    return catalog,local


class Case:
    def __init__(self,label,catalog,local):
        self.root=OUT/label;self.root.mkdir();self.token=uuid.uuid4().hex[:8]
        self.catalog=catalog;self.local=local
        self.policy=self.root/'execution_policy.synthetic.copy.json'
        self.policy.write_bytes(b'{"other_mainline": {"revision": 1}}\n')
        self.request=self.root/'SYNTHETIC_NOT_AUTHORIZED.md';self.request.write_bytes(b'SYNTHETIC ONLY; no actual action authorized.\n')
        cat=put(self.root/'catalog.json',catalog);loc=put(self.root/'local_inputs.json',local)
        self.bundle=self.root/'bundle'
        cli(c.HERE/'prepare_read2_bundle_v1.py',['--catalog',str(cat),'--catalog-sha256',c.sha(cat),
            '--local-inputs',str(loc),'--local-inputs-sha256',c.sha(loc),'--out',str(self.bundle),
            '--remote-root',c.WORK+'/k_read2_synthetic_20261103_'+self.token,'--entry-prefix','k_read2_test_'+self.token,
            '--seconds','600','--synthetic'],label+'_prepare')
        self.plans={a:(self.bundle/(a+'_plan.json'),json.loads((self.bundle/(a+'_plan.json')).read_bytes())) for a in ('upload','read')}
        now=datetime.now(timezone.utc)-timedelta(seconds=1)
        self.clock=put(self.root/'clock.json',{'schema':'skillformer_server_clock_offset_measurement_v1','contract_id':c.CONTRACT,
            'server_clock_offset_seconds':-242,'round_trip_seconds':1.093,'measured_at_utc':now.isoformat(),
            'local_before_utc':now.isoformat(),'server_output':'1793620079.068985238'},True)
    def gate(self,mode,action,**opts):
        path,plan=self.plans[action];audit=self.root/(uuid.uuid4().hex[:8]+'.audit.json')
        args=[mode,'--policy',str(self.policy),'--before-sha256',c.sha(self.policy),'--plan',str(path),
              '--plan-sha256',c.sha(path),'--audit',str(audit)]
        for k,v in opts.items():args.extend(['--'+k.replace('_','-'),str(v)])
        gate.run(args);return audit
    def open(self,action,bad=False,bad_completion=False,bad_coexist=False):
        self.gate('init',action,request=self.request,request_sha256=c.sha(self.request))
        path,plan=self.plans[action];expires=datetime.now(timezone.utc)+timedelta(hours=3)
        a={'schema':'skillformer_k_read2_approval_v1','attempt_number':1,'plan_sha256':c.sha(path),
            'request_document_sha256':c.sha(self.request),'review_status':'PASS','review_response_sha256':'1'*64,
            'user_approval_verbatim':'SYNTHETIC ONLY','occupancy_window_id':'synthetic-hold',
            'occupancy_hold_user_guaranteed':True,'occupancy_released_user_confirmed':False,
            'vpn_connected_user_confirmed':True,'local_awake_user_confirmed':True,
            'other_mainline_server_action_running_user_confirmed':False,
            'other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed':180,
            **{key:None for key in c.evidence().APPROVAL_FIELDS},'clock_measurement':pin(self.clock),
            'expires_at':expires.isoformat(),'server_expires_at':(expires-timedelta(seconds=242)).isoformat(),
            'all_D0_including_historical_first_and_all_V0_accepted_and_all_currently_accepted_A_enumerated_user_confirmed':not bad_completion,
            'K_mainline_mutex_released_user_confirmed':not bad}
        if bad_coexist:a['coexistence_other_mainline_job_name']='T9'
        ap=put(self.root/(action+'_approval.json'),a,True)
        return self.gate('open',action,approval=ap,approval_sha256=c.sha(ap))
    def response(self,action,worker,oversize=False,change_anchor=False,bad_A_count=False):
        path,plan=self.plans[action];now=datetime.now(timezone.utc)-timedelta(seconds=242)
        sample={'load1':1.,'mem_available_kib':12*1024*1024,'io_some_avg60':0.,'io_full_avg60':0.,
            'at_utc':now.isoformat(),'hard_pass':True,'conservative_pass':True}
        later=(now+timedelta(seconds=30)).isoformat()
        v={'schema':'skillformer_k_read2_remote_result_v1','action':action,'server_started_at':now.isoformat(),
            'server_finished_at':later,'gate_samples':[sample,dict(sample,at_utc=later)],'status':'UPLOAD_VERIFIED',
            'reader_exit':None,'report_size':0,'report_sha256':None,'report_b64':None,'reader_seconds':None,
            'verified_uploads':{n:p['sha256'] for n,p in plan['uploads'].items()}}
        if action=='read':
            data=copy.deepcopy(worker);data['spec_sha256']=plan['reader_spec']['sha256']
            if change_anchor:data['d1_source']['rows'][0]['anchor_timestamp_us']+=1
            if bad_A_count:data['reason_counts']['by_parent'][0]['records']+=1
            raw=c.canon(data).rstrip(b'\n')
            v.update(status='READ_COMPLETE',reader_exit=0,reader_seconds=0.1,report_size=c.REPORT_CAP+1 if oversize else len(raw),
                report_sha256=c.digest(raw),report_b64=base64.b64encode(raw).decode('ascii'))
        return c.canon(v)
    def execute(self,action,worker,timeout=False,**fault):
        audit=self.open(action);path,plan=self.plans[action]
        fake=SSH(self.response(action,worker,**fault),timeout)
        with patch.object(runner.subprocess,'Popen',return_value=fake) as popen:
            rc=runner.main(['--policy',str(self.policy),'--plan',str(path),'--plan-sha256',c.sha(path)])
        assert popen.call_count==1 and popen.call_args.kwargs['shell'] is False
        assert str(popen.call_args.args[0][0]).lower().endswith('ssh.exe')
        assert 'CUDA_VISIBLE_DEVICES=' in popen.call_args.args[0][-1]
        conf=ast.literal_eval(fake.stdin.saved.split(b'\n',1)[0][7:].decode('ascii'))
        if action=='upload':
            files=remote.decode_package(conf)
            assert all(files[name]==c.read_pin(p,4<<20) for name,p in plan['uploads'].items())
        self.gate('close',action,open_audit=audit,open_audit_sha256=c.sha(audit),execution_started='yes')
        self.gate('record-result',action)
        entry=json.loads(self.policy.read_bytes())[plan['entry']]
        assert entry['execution_forbidden'] is True and all(entry[k] is False for k in c.AUTH)
        assert entry['attempts_started']==1
        EVENTS.append({'label':self.root.name+'_'+action,'runner_exit':rc,'status':entry['status'],
            'SSH_Popen_substitutions':popen.call_count,'policy_copy':str(self.policy),'record':str(c.record_path(plan))})
        return rc,entry


def main():
    catalog,local=fixture()
    good=Case('positive',catalog,local)
    real_policy_snapshot=(c.HANDOFF/'config/execution_policy.json').read_bytes()
    copied=json.loads(real_policy_snapshot)
    assert '__read2_synthetic_other_entry__' not in copied
    copied['__read2_synthetic_other_entry__']={'revision':1}
    good.policy.write_bytes(c.canon(copied))
    ws=json.loads((good.bundle/'worker_spec.json').read_bytes())
    # Local actual worker uses physical synthetic paths. SSH fixture projects the
    # same report onto its synthetic remote spec SHA; no production code patched.
    physical={ (r['role'],r['parent_log']):r for r in catalog['receipts'] }
    for action,key in [('d1_action','accepted_parent_receipts'),('count_action','receipts')]:
        ws[action][key]=[{k:r[k] for k in ('role','parent_log','path','sha256')} for r in catalog['receipts']
            if action=='count_action' or r['role'] in {'D0','V0'}]
    sp=put(OUT/'physical_worker_spec.json',ws)
    wp=cli(c.HERE/'formal_read2_worker_v1.py',['--spec',str(sp),'--spec-sha256',c.sha(sp),'--local-synthetic-test'],'real_worker')
    worker=json.loads(wp.read_bytes());assert worker['reason_counts']['by_parent'][0]['records_meaning']=='INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A'
    cp=put(OUT/'physical_count_spec.json',ws['count_action'])
    cli(c.HERE/'formal_exclusion_reason_counts_v3.py',['--spec',str(cp),'--spec-sha256',c.sha(cp)],'real_counts_D0_V0_A')
    assert good.execute('upload',worker)[0]==0
    # Simulate an unrelated legal policy update in the COPY between actions.
    p=json.loads(good.policy.read_bytes());p['__read2_synthetic_other_entry__']['revision']=2;good.policy.write_bytes(c.canon(p))
    assert good.execute('read',worker)[1]['status']=='COMPARISON_REQUIRES_USER'
    actual_record=c.record_path(good.plans['read'][1])
    acceptance=json.loads((actual_record/'LOCAL_ACCEPTANCE.json').read_bytes())
    assert acceptance['difference_count']==2 and acceptance['K_frozen'] is False
    assert all(row['lidar_proxy_rows']==2 and row['full_time_rule_rows']==2
        for row in json.loads((actual_record/'comparison.json').read_bytes())['parent_row_counts'])
    assert json.loads(good.policy.read_bytes())['__read2_synthetic_other_entry__']['revision']==2
    preserved=json.loads(good.policy.read_bytes())
    preserved.pop('__read2_synthetic_other_entry__')
    preserved.pop(good.plans['upload'][1]['entry']);preserved.pop(good.plans['read'][1]['entry'])
    assert preserved==json.loads(real_policy_snapshot)
    for label,fault in [('timeout',{'timeout':True}),('return_cap',{'oversize':True}),
        ('changed_anchor',{'change_anchor':True}),('A_count_fault',{'bad_A_count':True})]:
        case=Case(label,catalog,local)
        if label!='timeout':case.execute('upload',worker)
        rc,e=case.execute('upload' if label=='timeout' else 'read',worker,**fault)
        assert rc==2 and e['status']=='FAILED_NO_RETRY'
    for label,badmutex in [('read_prerequisite',False),('mutex_not_released',True),
                           ('completion_not_confirmed',False),('false_with_coexist_field',False)]:
        case=Case(label,catalog,local)
        with patch.object(runner.subprocess,'Popen') as popen:
            try:case.open('read' if label=='read_prerequisite' else 'upload',badmutex,
                label=='completion_not_confirmed',label=='false_with_coexist_field')
            except ValueError:pass
            else:raise AssertionError('gate failed to reject '+label)
            popen.assert_not_called()
        EVENTS.append({'label':label,'gate_rejected_before_SSH':True})
    padded=json.loads(Path(catalog['receipts'][0]['path']).read_bytes())
    padded['padding_for_resource_fault']=os.urandom((3<<20)//2).hex()
    large=put(OUT/'large_receipt.json',padded,True);largecat=copy.deepcopy(catalog)
    largecat['receipts'][0].update(pin(large));cat=put(OUT/'large_catalog.json',largecat)
    loc=put(OUT/'local_inputs_for_large.json',local)
    failure=cli(c.HERE/'prepare_read2_bundle_v1.py',['--catalog',str(cat),'--catalog-sha256',c.sha(cat),
        '--local-inputs',str(loc),'--local-inputs-sha256',c.sha(loc),'--out',str(OUT/'oversize_bundle'),
        '--remote-root',c.WORK+'/k_read2_synthetic_oversize_v1','--entry-prefix','k_read2_test_big',
        '--seconds','600','--synthetic'],'payload_cap_before_SSH',2)
    assert b'2MiB' in failure.with_suffix('.stderr').read_bytes()
    bad=copy.deepcopy(ws);bad['count_action']['receipts'][0]['sha256']='0'*64
    sp=put(OUT/'bad_worker_receipt.json',bad)
    cli(c.HERE/'formal_read2_worker_v1.py',['--spec',str(sp),'--spec-sha256',c.sha(sp),'--local-synthetic-test'],'worker_receipt_SHA_fault',2)
    planpath,plan=good.plans['read'];bad=copy.deepcopy(plan);spec=json.loads(c.read_pin(plan['reader_spec']));spec['mode']='PRODUCTION'
    sp=put(OUT/'partial_production_scope.json',spec);bad['reader_spec']=pin(sp);bad['uploads']['spec.json']=pin(sp);bad['entry']='k_read2_partialr'
    pp=put(OUT/'bad_production_plan.json',bad,True)
    try:c.load_plan(pin(pp))
    except ValueError as exc:assert 'complete D0/V0' in str(exc)
    else:raise AssertionError('partial production scope accepted')
    changed=copy.deepcopy(good.plans['read'][1])
    changed['A_acceptance_snapshot']['parents'].append({'parent_log':'2021.05.14.00.00.03_veh-4','status':'ENGINEERING_ACCEPTED'})
    path=put(OUT/'omitted_accepted_A_plan.json',changed,True)
    try:c.load_plan(pin(path))
    except ValueError as exc:assert 'all and only currently accepted A' in str(exc)
    else:raise AssertionError('accepted A omitted from counts')
    EVENTS.append({'label':'omitted_currently_accepted_A','plan_loader_rejected':True})
    for label,config in [('gzip_bomb',{'package_b64':base64.b64encode(gzip.compress(b'a'*(33<<20))).decode(),'files':{}}),
        ('gzip_invalid',{'package_b64':'AAAA','files':{}})]:
        try:remote.decode_package(config)
        except Exception:pass
        else:raise AssertionError('remote decoder accepted '+label)
        EVENTS.append({'label':label,'real_remote_decoder_rejected':True})
    summary={'status':'PASS','events':EVENTS,'only_SSH_Popen_replaced':True,'real_policy_written':False,
        'real_policy_readonly_snapshot_sha256':c.digest(real_policy_snapshot),
        'actual_policy_snapshot_non_target_entries_preserved_in_copy':True,
        'real_array_or_exclusion_read':False,'actual_worker_CLI_report':pin(wp),'A_has_no_arrays_or_manifest':True,
        'other_mainline_copy_update_preserved':True,'no_cleanup':True}
    c.new_json(OUT/'SUMMARY.json',summary)
    print(json.dumps({'status':'PASS','events':len(EVENTS),'summary':pin(OUT/'SUMMARY.json')},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    OUT=args.out.resolve();OUT.mkdir(parents=True);main()
