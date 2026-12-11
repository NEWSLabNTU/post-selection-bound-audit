"""Local production store/worker CLI and real gate/runner SSH boundary."""
import ast,base64,copy,hashlib,importlib.util,io,json,os,shutil,subprocess,sys,uuid
from datetime import datetime,timedelta,timezone
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4];TOOLS=ROOT/'aris-handoff/tools'
OLD=HERE.parent/'POST_20261102_K_PREP_TOOLS_V1'
sys.path[:0]=[str(HERE),str(OLD),str(TOOLS)]
import k_select_common_v2 as c
def write(p,x):p.write_bytes(c.canon(x));return {'path':str(p),'sha256':c.sha(p)}
def cli(script,args,expected,prefix):
    r=subprocess.run([sys.executable,'-I','-B',str(script),*map(str,args)],env=dict(os.environ,CUDA_VISIBLE_DEVICES=''),capture_output=True,timeout=120)
    prefix.with_suffix('.out').write_bytes(r.stdout);prefix.with_suffix('.err').write_bytes(r.stderr)
    assert r.returncode==expected,(r.returncode,r.stderr);return r
def main():
    out=ROOT/'test-evidence'/('KS2_'+uuid.uuid4().hex[:8]);out.mkdir()
    import test_formal_k_gate_v6 as fixture
    import formal_k_boundary_v6 as boundary
    import formal_data_boundary_v5 as db
    from test_k_fixtures_v2 import nested_rows
    from formal_data_store_v5 import pack_inputs,write_group,manifest_bytes,MANIFEST_KEYS,STORE
    entries,extras,output=fixture.build_case('positive',out/'fixture',ROOT,OLD,TOOLS,boundary,db)
    request=json.loads(entries['request'][0].read_bytes());policy=json.loads(entries['policy'][0].read_bytes())
    code=request['code_sha256'];pins={};modules={}
    queue=list(code)+list(boundary.K_FILES)+list(boundary.K_DEPENDENCY_SHA256)+['formal_k_a_filter_integration_v2.py','formal_a_lidar_filter_v4.py','formal_a_lidar_filter_v3.py','interface_observations.py','k_select_worker_v2.py','k_select_input_stream_v1.py']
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
    # Four parents, each at the real per-parent role_dir layout. No
    # whole-role store, no exclusion or target file is created.
    extra_d0='2021.01.05.00.00.00_veh-5';extra_a='2021.01.06.00.00.00_veh-6'
    role_parents={'D0':[fixture.PARENT_D0,extra_d0],'A':[fixture.PARENT_A,extra_a]}
    parent_file=entries['parents'][0];parent_file.write_bytes(parent_file.read_bytes()+
        (extra_d0+',D0,1\n'+extra_a+',A,1\n').encode())
    entries['parents']=(parent_file,c.sha(parent_file))
    freeze_file=entries['freeze'][0];freeze=json.loads(freeze_file.read_bytes())
    freeze['source_files'][0]['sha256']=entries['parents'][1]
    freeze['roles']['D0']['parent_logs']=2;freeze['roles']['A']['parent_logs']=2
    freeze_file.write_bytes(fixture.canonical(freeze));entries['freeze']=(freeze_file,c.sha(freeze_file))
    policy['role_freeze']['sha256']=entries['freeze'][1]
    policy['input_only_K']['control_sha256']={k:entries[k][1] for k in ('freeze','parents','contract')}
    checks=request['pre_K_checks'];scope=[dict(role=role,parent_log=par,shard_count=1) for role in ('A','D0') for par in role_parents[role]]
    missing_path=Path(checks['missing_ego_pose']['path']);missing=json.loads(missing_path.read_bytes());missing.update(scope=scope,parents_scanned=4)
    missing_path.write_bytes(fixture.canonical(missing));checks['missing_ego_pose']=dict(path=str(missing_path),sha256=c.sha(missing_path));checks['missing_ego_pose_scope']=scope
    comparison_path=Path(checks['anchor_comparison']['path']);comparison=json.loads(comparison_path.read_bytes())
    comparison['parents_by_role']['D0']=role_parents['D0']
    comparison['parent_row_counts'].append(dict(role='D0',parent_log=extra_d0,lidar_proxy_rows=1,full_time_rule_rows=1))
    comparison['parent_row_counts'].sort(key=lambda r:(r['role'],r['parent_log']));comparison.update(proxy_row_count=3,full_row_count=3)
    comparison_path.write_bytes(fixture.canonical(comparison));checks['anchor_comparison']=dict(path=str(comparison_path),sha256=c.sha(comparison_path))
    rows_by_role={};role_dirs=[]
    for role,parents in role_parents.items():
        rows_by_role[role]=[];catalog=[]
        for i,parent in enumerate(parents):
            rows=nested_rows(parent,5 if role=='D0' else 1);rows_by_role[role].extend(rows)
            store=out/'stores'/('batch'+str(i))/parent/'formal_output'/role
            group=store/'inputs'/parent;group.parent.mkdir(parents=True);role_dirs.append(str(store))
            files=write_group(group,pack_inputs(rows),'inputs')
            common={k:None for k in MANIFEST_KEYS-{'schema','kind','role','parents','record_count'}}
            common.update(freeze_sha256=entries['freeze'][1],control_sha256={k:entries[k][1] for k in ('freeze','parents','contract')},
                code_sha256=code,store=STORE,sampling_rule='nearest_grid_v3',future_validity='UNCHECKED_A_INPUT_ONLY' if role=='A' else 'D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED')
            mp=store/'inputs_manifest.json';mp.write_bytes(manifest_bytes('inputs',role,common,[dict(parent_log=parent,records=len(rows),files=files,exclusions_sha256='0'*64)]))
            numeric=[dict(path=str(group/(n+'.npy')),size_bytes=(group/(n+'.npy')).stat().st_size,content_sha256_from_manifest=sh) for n,sh in files.items()]
            receipt=write(out/(role+str(i)+'_receipt.json'),dict(schema='skillformer_parent_engineering_receipt_v2',contract_id=fixture.CONTRACT,
                status='ENGINEERING_ACCEPTED',role=role,parent_log=parent,numeric_arrays_read_by_receipt=False,role_output_dir=str(store),
                records=len(rows),exclusion_count=0,manifests={'inputs':dict(path=str(mp),sha256=c.sha(mp))},numeric_artifacts=numeric))
            catalog.append(dict(parent_log=parent,accepted_receipt=receipt))
        cp=write(out/(role+'_catalog.json'),dict(schema='skillformer_k_role_catalog_v1',contract_id=fixture.CONTRACT,role=role,parents=catalog))
        request['data_artifacts'][role]['inputs']=dict(cp,parent_logs=parents)
    assert len(role_dirs)==len(set(role_dirs))==4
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
    envelopes=[]
    for parent in role_parents['A']:
        parent_tl=tl if parent==role_parents['A'][0] else timeline(segments=[[1000000,4000000],[4200000,1000000000]])
        envelope=payload(parent_tl);record=envelope['recordings'][0];record['recording_id']=parent
        for sh in record['shards']:
            sh['log']['logfile']=parent;sh['log']['vehicle_name']=parent.rsplit('_',1)[1]
        record['metadata_check']=filt._recompute_metadata(parent,record['city'],record['shards'])
        envelopes.append(record)
    envelope['recordings']=envelopes
    tp=write(out/'uploaded_A_timeline.json',envelope)
    rulefile=out/'matching_rule.md';rulefile.write_bytes(b'SYNTHETIC matching-rule document only\n')
    rulepin=dict(path=str(rulefile),sha256=c.sha(rulefile))
    binding=dict(schema=adapter.BINDING_SCHEMA,contract_id=adapter.CONTRACT_ID,
        source_manifest_sha256=request['data_artifacts']['A']['inputs']['sha256'],a_parent_logs=role_parents['A'],
        filter_tool_sha256=modules['formal_a_lidar_filter_v4.py'],matching_rule_sha256=rulepin['sha256'],
        timeline_payload_sha256=[tp['sha256']],formal_comparison_status=adapter.FILTER_REPORT_COMPARISON)
    request['a_filter_binding']=write(out/'adapter_binding.json',binding)
    rp.write_bytes(fixture.canonical(request));entries['request']=(rp,c.sha(rp))
    policy['input_only_K']['request_sha256']=c.sha(rp);entries['policy'][0].write_bytes(fixture.canonical(policy));entries['policy']=(entries['policy'][0],c.sha(entries['policy'][0]))
    spec=dict(schema='skillformer_k_select_action_v1',job='K_SELECT',mode='SYNTHETIC_LOCAL_ONLY',
        read_roles=['D0','A'],A_future_read=False,B_access=False,max_seconds=120,max_records=10000,max_output_bytes=c.REPORT_CAP,
        controls={k:{'path':str(v[0]),'sha256':v[1]} for k,v in {**entries,**extras}.items()},
        a_timelines=[tp],matching_rule=rulepin,output_dir=str(output),module_sha256=modules)
    sp=write(staging/'spec.json',spec)
    # Worker imports its uploaded closure, no function or file reader replaced.
    env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    r=subprocess.run([sys.executable,'-I','-B',str(staging/'k_select_worker_v2.py'),'--spec',sp['path'],'--spec-sha256',sp['sha256']],env=env,capture_output=True,timeout=120)
    (out/'worker.out').write_bytes(r.stdout);(out/'worker.err').write_bytes(r.stderr)
    assert r.returncode==0,(r.returncode,r.stderr)
    report=json.loads(r.stdout);assert report['actual_K_frozen'] is False and report['selection_status']=='SELECTED_PENDING_USER_FREEZE'
    assert len(report['A_proxy_decisions'])==32
    assert {d['parent_log'] for d in report['A_proxy_decisions']}==set(role_parents['A'])
    assert all(type(d['eligible_for_K_occupancy']) is bool for d in report['A_proxy_decisions'])
    assert sum(not d['eligible_for_K_occupancy'] for d in report['A_proxy_decisions'])==1
    assert all(d['reason'] for d in report['A_proxy_decisions'] if not d['eligible_for_K_occupancy'])
    worker_tests=[]
    for name in ('catalog_missing','catalog_duplicate','receipt_sha','manifest_sha','timeline_sha','roles','future','resource'):
        bad=copy.deepcopy(spec);rq=copy.deepcopy(request)
        rq['output_dir']=str(out/('candidate_'+name));bad['output_dir']=rq['output_dir']
        if name.startswith('catalog_') or name in ('receipt_sha','manifest_sha'):
            cat=json.loads(Path(rq['data_artifacts']['D0']['inputs']['path']).read_bytes())
            if name=='catalog_missing':cat['parents'].pop()
            elif name=='catalog_duplicate':cat['parents'][1]=cat['parents'][0]
            elif name=='receipt_sha':cat['parents'][0]['accepted_receipt']['sha256']='0'*64
            else:
                rec=json.loads(Path(cat['parents'][0]['accepted_receipt']['path']).read_bytes())
                rec['manifests']['inputs']['sha256']='0'*64
                cat['parents'][0]['accepted_receipt']=write(out/(name+'_receipt.json'),rec)
            rq['data_artifacts']['D0']['inputs'].update(write(out/(name+'_catalog.json'),cat))
        elif name=='timeline_sha':bad['a_timelines'][0]['sha256']='0'*64
        elif name=='roles':bad['read_roles']=['D0','B']
        elif name=='future':bad['A_future_read']=True
        else:bad['max_records']=0
        rqp=write(out/(name+'_request.json'),rq);po=copy.deepcopy(policy);po['input_only_K']['request_sha256']=rqp['sha256']
        bad['controls']['request']=rqp;bad['controls']['policy']=write(out/(name+'_policy.json'),po)
        bp=write(out/(name+'_spec.json'),bad)
        cli(staging/'k_select_worker_v2.py',['--spec',bp['path'],'--spec-sha256',bp['sha256']],2,out/name)
        worker_tests.append(name)
    pins.update({'uploaded_A_timeline.json':tp,'matching_rule.md':rulepin})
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
    def gate(mode,extra,label,code=0):return cli(HERE/'k_select_gate_v2.py',[mode,'--policy',pol,'--before-sha256',c.sha(pol),'--plan',pp['path'],'--plan-sha256',pp['sha256'],'--audit',out/(label+'.audit.json'),*extra],code,out/label)
    gate('init',['--request',req,'--request-sha256',c.sha(req)],'init')
    now=datetime.now(timezone.utc);clock=write(out/'clock.json',dict(schema='skillformer_server_clock_offset_measurement_v1',contract_id='SF-OBS-BOUNDARY-20261026-v1',round_trip_seconds=.1,server_clock_offset_seconds=-243,local_before_utc=now.isoformat()))
    approval=dict(schema='skillformer_k_select_approval_v1',attempt_number=1,plan_sha256=pp['sha256'],request_document_sha256=c.sha(req),review_status='PASS',review_response_sha256='b'*64,user_approval_verbatim='SYNTHETIC ONLY',occupancy_window_id='synthetic-hold',occupancy_hold_user_guaranteed=True,occupancy_released_user_confirmed=False,vpn_connected_user_confirmed=True,local_awake_user_confirmed=True,K_mainline_mutex_released_user_confirmed=True,other_mainline_server_action_running_user_confirmed=False,other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=120,clock_measurement=clock,expires_at=(now+timedelta(hours=3)).isoformat(),server_expires_at=(now+timedelta(hours=3,seconds=-243)).isoformat(),**{n:None for n in ('coexistence_decision_path','coexistence_decision_sha256','coexistence_other_mainline_job_name','coexistence_user_decision_verbatim','coexistence_other_mainline_reply_sha256')})
    ap=write(out/'approval.json',approval)
    for label,change in [('mutex',lambda a:a.update(K_mainline_mutex_released_user_confirmed=False)),
                         ('false_fields',lambda a:a.update(coexistence_other_mainline_job_name='BAD'))]:
        bad=copy.deepcopy(approval);change(bad);bp=write(out/(label+'_approval.json'),bad)
        gate('open',['--approval',bp['path'],'--approval-sha256',bp['sha256']],label,2)
    gate('open',['--approval',ap['path'],'--approval-sha256',ap['sha256']],'open')
    import k_select_runner_v2 as runner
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
        actual_K_frozen=False,real_policy_modified=False,server_connected=False,ssh_popen_calls=1,only_mock='SSH Popen',record=str(record),worker_report_sha256=c.sha(out/'worker.out'),parent_count=4,distinct_role_dirs=role_dirs,proxy_decision_rows=32))
    print(out)
if __name__=='__main__':main()
