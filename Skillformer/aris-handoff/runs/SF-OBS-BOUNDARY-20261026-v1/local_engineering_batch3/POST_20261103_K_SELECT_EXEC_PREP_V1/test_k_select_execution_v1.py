"""Local production store/worker CLI and real gate/runner SSH boundary."""
import ast,base64,copy,hashlib,importlib.util,io,json,os,shutil,subprocess,sys,uuid
from datetime import datetime,timedelta,timezone
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4];TOOLS=ROOT/'aris-handoff/tools'
OLD=HERE.parent/'POST_20261102_K_PREP_TOOLS_V1'
sys.path[:0]=[str(HERE),str(OLD),str(TOOLS)]
import k_select_common_v1 as c
def write(p,x):p.write_bytes(c.canon(x));return {'path':str(p),'sha256':c.sha(p)}
def cli(script,args,expected,prefix):
    r=subprocess.run([sys.executable,'-I','-B',str(script),*map(str,args)],env=dict(os.environ,CUDA_VISIBLE_DEVICES=''),capture_output=True,timeout=120)
    prefix.with_suffix('.out').write_bytes(r.stdout);prefix.with_suffix('.err').write_bytes(r.stderr)
    assert r.returncode==expected,(r.returncode,r.stderr);return r
def main():
    out=ROOT/'test-evidence'/('KS1_'+uuid.uuid4().hex[:8]);out.mkdir()
    import test_formal_k_gate_v6 as fixture
    import formal_k_boundary_v6 as boundary
    import formal_data_boundary_v5 as db
    from test_k_fixtures_v2 import nested_rows
    from formal_data_store_v5 import pack_inputs,write_group,manifest_bytes,MANIFEST_KEYS,STORE
    entries,extras,output=fixture.build_case('positive',out/'fixture',ROOT,OLD,TOOLS,boundary,db)
    request=json.loads(entries['request'][0].read_bytes());policy=json.loads(entries['policy'][0].read_bytes())
    code=request['code_sha256'];pins={};modules={}
    queue=list(code)+list(boundary.K_FILES)+list(boundary.K_DEPENDENCY_SHA256)+['formal_k_a_filter_integration_v2.py','formal_a_lidar_filter_v4.py','formal_a_lidar_filter_v3.py','interface_observations.py','k_select_worker_v1.py']
    staging=out/'uploaded';staging.mkdir()
    while queue:
        name=queue.pop()
        if name in pins:continue
        source=next((d/name for d in (HERE,OLD,TOOLS,ROOT/'aris-handoff/implementation/s2_observations') if (d/name).is_file()),None)
        if source is None:continue
        raw=source.read_bytes();dest=staging/name;dest.write_bytes(raw)
        pins[name]={'path':str(dest),'sha256':c.sha(dest)};modules[name]=c.sha(dest)
        tree=ast.parse(raw)
        for node in ast.walk(tree):
            names=[node.module] if isinstance(node,ast.ImportFrom) and node.module else [a.name for a in node.names] if isinstance(node,ast.Import) else []
            for n in names:
                if n.startswith('formal_'):queue.append(n+'.py')
            if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value.startswith('formal_') and node.value.endswith('.py'):queue.append(node.value)
    rows_by_role={}
    for role,parent,repeats in [('D0',fixture.PARENT_D0,5),('A',fixture.PARENT_A,1)]:
        rows=nested_rows(parent,repeats);rows_by_role[role]=rows
        store=out/role;group=store/'inputs'/parent;group.parent.mkdir(parents=True)
        files=write_group(group,pack_inputs(rows),'inputs')
        common={k:None for k in MANIFEST_KEYS-{'schema','kind','role','parents','record_count'}}
        common.update(freeze_sha256=entries['freeze'][1],control_sha256={k:entries[k][1] for k in ('freeze','parents','contract')},
            code_sha256=code,store=STORE,sampling_rule='nearest_grid_v3',future_validity='UNCHECKED_A_INPUT_ONLY' if role=='A' else 'D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED')
        path=store/'inputs_manifest.json';path.write_bytes(manifest_bytes('inputs',role,common,[dict(parent_log=parent,records=len(rows),files=files,exclusions_sha256='0'*64)]))
        request['data_artifacts'][role]['inputs'].update(path=str(path),sha256=c.sha(path))
        # No exclusions file is created: a general loader would fail here.
    request['feature_source']=pins['interface_observations.py']
    # Original K gate's exact code set remains the historical set, next to
    # its original source. Uploaded source hashes are identical.
    rp=entries['request'][0];rp.write_bytes(fixture.canonical(request));entries['request']=(rp,c.sha(rp))
    policy['input_only_K']['request_sha256']=c.sha(rp);entries['policy'][0].write_bytes(fixture.canonical(policy));entries['policy']=(entries['policy'][0],c.sha(entries['policy'][0]))
    from test_formal_a_lidar_filter_v3 import timeline,payload
    import formal_a_lidar_filter_v4 as filt
    import formal_k_a_filter_integration_v2 as adapter
    # Real classifier, authentic canonical IDs, synthetic lidar timeline.
    tl=timeline(segments=[[1000000,1000000000]])
    envelope=payload(tl);record=envelope['recordings'][0]
    record['recording_id']=fixture.PARENT_A
    for shard in record['shards']:
        shard['log']['logfile']=fixture.PARENT_A;shard['log']['vehicle_name']='veh-3'
    record['metadata_check']=filt._recompute_metadata(fixture.PARENT_A,record['city'],record['shards'])
    binding=dict(schema=adapter.BINDING_SCHEMA,contract_id=adapter.CONTRACT_ID,
        source_manifest_sha256=request['data_artifacts']['A']['inputs']['sha256'],a_parent_logs=[fixture.PARENT_A],
        filter_tool_sha256=modules['formal_a_lidar_filter_v4.py'],matching_rule_sha256='1'*64,
        timeline_payload_sha256=[c.digest(c.canon(envelope))],formal_comparison_status=adapter.FILTER_REPORT_COMPARISON)
    timelines,provenance=adapter.prepare_binding(binding,a_manifest_sha256=binding['source_manifest_sha256'],
        frozen_a_parents=[fixture.PARENT_A],timeline_entries=[dict(payload=envelope,sha256=binding['timeline_payload_sha256'][0])],matching_rule_sha256_actual='1'*64)
    tl=timelines[fixture.PARENT_A]
    proxy_rows=[]
    for row in rows_by_role['A']:
        d=filt.classify_candidate({k:row[k] for k in ('parent_log','record_id','anchor_timestamp_us')},tl)
        proxy_rows.append({k:d[k] for k in ('parent_log','record_id','anchor_timestamp_us')})
        proxy_rows[-1]['eligible']=d['eligible_for_K_occupancy'];proxy_rows[-1]['reason']=d['reason']
    request['a_filter_binding']=write(out/'adapter_binding.json',binding)
    rp.write_bytes(fixture.canonical(request));entries['request']=(rp,c.sha(rp))
    policy['input_only_K']['request_sha256']=c.sha(rp);entries['policy'][0].write_bytes(fixture.canonical(policy));entries['policy']=(entries['policy'][0],c.sha(entries['policy'][0]))
    proxy=write(out/'proxy.json',dict(schema='skillformer_stored_A_lidar_proxy_v1',binding_sha256=request['a_filter_binding']['sha256'],input_manifest_sha256=request['data_artifacts']['A']['inputs']['sha256'],adapter_sha256=modules['formal_k_a_filter_integration_v2.py'],filter_sha256=modules['formal_a_lidar_filter_v4.py'],A_future_read=False,rows=proxy_rows))
    spec=dict(schema='skillformer_k_select_action_v1',job='K_SELECT',mode='SYNTHETIC_LOCAL_ONLY',
        read_roles=['D0','A'],A_future_read=False,B_access=False,max_seconds=120,max_records=10000,max_output_bytes=c.REPORT_CAP,
        controls={k:{'path':str(v[0]),'sha256':v[1]} for k,v in {**entries,**extras}.items()},
        stored_A_proxy=proxy,output_dir=str(output),module_sha256=modules)
    sp=write(staging/'spec.json',spec)
    # Worker imports its uploaded closure, no function or file reader replaced.
    env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    r=subprocess.run([sys.executable,'-I','-B',str(staging/'k_select_worker_v1.py'),'--spec',sp['path'],'--spec-sha256',sp['sha256']],env=env,capture_output=True,timeout=120)
    (out/'worker.out').write_bytes(r.stdout);(out/'worker.err').write_bytes(r.stderr)
    assert r.returncode==0,(r.returncode,r.stderr)
    report=json.loads(r.stdout);assert report['actual_K_frozen'] is False and report['selection_status']=='SELECTED_PENDING_USER_FREEZE'
    worker_tests=[]
    for name,change in [('future',lambda x:x.update(A_future_read=True)),('missing_proxy',lambda x:x.update(stored_A_proxy=dict(path=str(out/'absent.json'),sha256='0'*64))),('roles',lambda x:x.update(read_roles=['D0','B'])),('resource',lambda x:x.update(max_records=0))]:
        bad=copy.deepcopy(spec);change(bad);p=write(staging/(name+'.json'),bad)
        cli(staging/'k_select_worker_v1.py',['--spec',p['path'],'--spec-sha256',p['sha256']],2,out/name)
        worker_tests.append(name)
    lock=write(out/'dependency_lock.json',{n:v['sha256'] for n,v in pins.items()})
    req=out/'request.md';req.write_bytes(b'SYNTHETIC test execution request only\n')
    pol=out/'policy_copy.json';shutil.copyfile(ROOT/'aris-handoff/config/execution_policy.json',pol)
    # The source snapshot may contain an active mainline entry. In this
    # synthetic copy only, model the future release without altering source.
    pv=json.loads(pol.read_bytes())
    pv['k_select_test_upload']={'status':'PASS','remote_root':c.WORK+'/k_select_20261103_local_boundary','spec_sha256':sp['sha256']}
    for k,v in pv.items():
        if isinstance(v,dict) and k.startswith('scaleout_batch_'):v['execution_forbidden']=True
    pol.write_bytes(c.canon(pv))
    plan=dict(schema='skillformer_k_select_plan_v1',status='READY_FOR_SEPARATE_USER_APPROVAL',entry='k_select_test_'+uuid.uuid4().hex[:8],action='read',upload_entry='k_select_test_upload',
        remote_root=c.WORK+'/k_select_20261103_local_boundary',chain_sha256={n:c.sha(HERE/n) for n in c.FILES},reader_seconds=120,report_cap_bytes=c.REPORT_CAP,wire_cap_bytes=c.WIRE_CAP,reader_spec=sp,dependency_lock=lock,uploads={**pins,'spec.json':sp})
    pp=write(out/'plan.json',plan)
    def gate(mode,extra,label,code=0):return cli(HERE/'k_select_gate_v1.py',[mode,'--policy',pol,'--before-sha256',c.sha(pol),'--plan',pp['path'],'--plan-sha256',pp['sha256'],'--audit',out/(label+'.audit.json'),*extra],code,out/label)
    gate('init',['--request',req,'--request-sha256',c.sha(req)],'init')
    now=datetime.now(timezone.utc);clock=write(out/'clock.json',dict(schema='skillformer_server_clock_offset_measurement_v1',contract_id='SF-OBS-BOUNDARY-20261026-v1',round_trip_seconds=.1,server_clock_offset_seconds=-243,local_before_utc=now.isoformat()))
    approval=dict(schema='skillformer_k_select_approval_v1',attempt_number=1,plan_sha256=pp['sha256'],request_document_sha256=c.sha(req),review_status='PASS',review_response_sha256='b'*64,user_approval_verbatim='SYNTHETIC ONLY',occupancy_window_id='synthetic-hold',occupancy_hold_user_guaranteed=True,occupancy_released_user_confirmed=False,vpn_connected_user_confirmed=True,local_awake_user_confirmed=True,K_mainline_mutex_released_user_confirmed=True,other_mainline_server_action_running_user_confirmed=False,other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=120,clock_measurement=clock,expires_at=(now+timedelta(hours=3)).isoformat(),server_expires_at=(now+timedelta(hours=3,seconds=-243)).isoformat(),**{n:None for n in ('coexistence_decision_path','coexistence_decision_sha256','coexistence_other_mainline_job_name','coexistence_user_decision_verbatim','coexistence_other_mainline_reply_sha256')})
    ap=write(out/'approval.json',approval)
    for label,change in [('mutex',lambda a:a.update(K_mainline_mutex_released_user_confirmed=False)),
                         ('false_fields',lambda a:a.update(coexistence_other_mainline_job_name='BAD'))]:
        bad=copy.deepcopy(approval);change(bad);bp=write(out/(label+'_approval.json'),bad)
        gate('open',['--approval',bp['path'],'--approval-sha256',bp['sha256']],label,2)
    gate('open',['--approval',ap['path'],'--approval-sha256',ap['sha256']],'open')
    import k_select_runner_v1 as runner
    class Reached(BaseException):pass
    calls=[]
    def popen(argv,**kw):
        assert Path(argv[0]).name=='ssh.exe' and kw['shell'] is False
        assert 'CUDA_VISIBLE_DEVICES=' in argv[-1] and c.WORK in argv[-1]
        calls.append(argv);raise Reached()
    try:
        with patch.object(runner.subprocess,'Popen',side_effect=popen):runner.main(['--policy',str(pol),'--plan',pp['path'],'--plan-sha256',pp['sha256']])
    except Reached:pass
    assert len(calls)==1
    gate('close',['--open-audit',out/'open.audit.json','--open-audit-sha256',c.sha(out/'open.audit.json'),'--execution-started','yes'],'close')
    gate('open',['--approval',ap['path'],'--approval-sha256',ap['sha256']],'reopen',2)
    record=c.record_path(plan);assert len(str(record/'SUMMARY.json'))>=len(str(c.HERE.parent/'KS1'/plan['entry']/'ATTEMPT1'/'SUMMARY.json'))
    write(out/'TEST_RESULT.json',dict(status='PASS_LOCAL_ONLY',worker_positive=True,worker_negatives=worker_tests,
        actual_K_frozen=False,real_policy_modified=False,server_connected=False,ssh_popen_calls=1,only_mock='SSH Popen',record=str(record),worker_report_sha256=c.sha(out/'worker.out')))
    print(out)
if __name__=='__main__':main()
