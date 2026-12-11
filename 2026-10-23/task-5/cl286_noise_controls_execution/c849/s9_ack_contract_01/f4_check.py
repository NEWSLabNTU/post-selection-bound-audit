"""Evaluate the predeclared F4 conditions against raw independent evidence."""
from pathlib import Path
import hashlib
import json
import sys
from f4_predicates import check, controls, require
ORDER=['A1','A2','A3']+[r+str(i) for i in range(1,7) for r in ('B','C')]
EXPECTED={'F4a':[('capacity_refused',2)],'F4b':[('capacity_refused',2)],'F4c':[('capacity_refused',2),('capacity_refused',5)],'F4d':[('failed',5)],'F4e':[('capacity_refused',2),('capacity_refused',2)],'F4old':[('failed',2)]}
def witness(d,plan,appr,info,rec,label):
    return d.parsed(d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(appr),info['root']+'/f4_witness.py')],label,rec),'F4_WITNESS ')
def validate(CT,row,status,done_count,gen,log,initial,case):
    term=row['terminal']
    assert term['status']==status and term['generation']==gen and row['spawns']==ORDER[:done_count],(term,row['spawns'])
    if status=='capacity_refused':assert 'capacity refusal' in term['error']
    if case=='F4d' and gen==1:assert 'F4 injected CL168' in term['error']
    if case=='F4old':assert ('free space' in term['error']) and status=='failed'
    if case=='F4e' and gen==2:assert any(x.get('kind')=='low' and x.get('role')=='STAGE' and x.get('generation')==2 for x in row['observations'])
    assert CT.last_number(log.read_bytes())==initial+done_count
    for i,r in enumerate(ORDER):
        evidence=row['roles'][r]
        if i<done_count:
            assert evidence['status']=='completed' and evidence['opens']==evidence['closes']==1
            assert all(evidence[k] for k in ('actual','acknowledged','envelope','ack'))
            assert evidence['number']==initial+i+1
        else:assert not any(evidence[k] for k in ('draft','opened','actual','interrupted','acknowledged','envelope','ack'))
    if case=='F4b' and gen==1:
        a=row['roles']['A2']
        assert a['raw']['status']=='not_written' and 0<sum(a['three'])<=64*2**20
        assert any(x.get('kind')=='low' and x.get('generation')==1 and x.get('role')=='A2' and x.get('function')=='persist_role_result' and x.get('caller')=='run_role' and x.get('synthetic_root_none') for x in row['observations'])
    assert row['exit_checks'] and not any(row['exit_checks'][-1].values())
def exercise(d,CT,args,local,rec,log,initial,plan,approval,info):
    task=local/'task';case=info['case'];stages=EXPECTED[case]
    from driver_contract import read_prior,select_arguments
    adopted=read_prior() if case=='F4a' else None
    if adopted:
        previous=adopted['witness'];requests=set(adopted['requests']);base_id=adopted['id']
        if initial!=adopted['initial']:raise ValueError('original baseline')
    else:
        previous=None;requests=set();base_id=None
    for gen,(status,n) in enumerate(stages+([] if case=='F4old' else [('completed',15)]),1):
        if adopted and gen==1:continue
        rc=CT.main(select_arguments(case,gen,args,adopted))
        assert rc==(0 if status=='completed' else 1),(rc,status)
        raw=witness(d,plan,approval,info,rec,'witness_g'+str(gen))
        identity=tuple(raw['terminal'][k] for k in ('run_id','freeze_sha256','bindings_sha256','mode'))
        if base_id is None:base_id=identity
        assert identity==base_id and raw['launch']['request'] not in requests
        requests.add(raw['launch']['request'])
        validate(CT,raw,status,n,gen,log,initial,case)
        logbytes=log.read_bytes()
        with (rec/('synthetic_log_g%d.md'%gen)).open('xb') as f:f.write(logbytes)
        check(CT,case,raw,previous,status,n,gen,logbytes,initial,info)
        failed_controls=controls(CT,case,raw,previous,status,n,gen,logbytes,initial,info)
        d.save(rec/('saved_controls_g%d.json'%gen),dict(positive='accepted',negative=failed_controls))
        if previous is not None:
            for r in previous['spawns']:
                assert raw['roles'][r]==previous['roles'][r],r
            if not (case=='F4e' and gen==2):
                recovered=[x['role'] for x in raw['observations'] if x['kind']=='recovered' and x['generation']==gen]
                assert recovered==previous['spawns'],(recovered,previous['spawns'])
        previous=raw
        print('F4_PROGRESS '+json.dumps(dict(case=case,generation=gen,terminal=status,roles=n)),flush=True)
    if case=='F4old':
        try:CT.main(args+['--continue','truth_run_01'])
        except (RuntimeError,ValueError) as exc:
            message=str(exc)
            assert 'remote launch failed' in message and 'completed/failed run cannot continue' in message,message
        else:raise AssertionError('revision 11 continuation returned')
        after=witness(d,plan,approval,info,rec,'witness_after_denial')
        assert (after['spawns'],after['terminal'],after['roles'],after['launch'],after['source'])==(previous['spawns'],previous['terminal'],previous['roles'],previous['launch'],previous['source'])
        def require_denial(terminal,expected):
            require(terminal==expected and terminal['status']=='failed','old continued')
        require_denial(after['terminal'],previous['terminal'])
        try:require_denial(dict(after['terminal'],status='completed'),previous['terminal'])
        except ValueError as exc:assert str(exc)=='old continued'
        else:raise AssertionError('successful old continuation control accepted')
        d.save(rec/'F4_RESULT.json',dict(passed=True,case=case,expected='resume refused',observed=message))
        return
    assert previous['crosses']==['cross_%d.completed.json'%i for i in range(1,7)]
    assert previous['report_sha']
    if case=='F4d':assert len(previous['archived'])==1,previous['archived']
    primary=task/'truth_run_01'
    sessions=list((primary/'controller_sessions').iterdir())
    assert len(sessions)==len(stages) and all(s.is_dir() for s in sessions)
    publications=[s/'publication.json' for s in [primary]+sessions if (s/'publication.json').exists()]
    assert not (primary/'publication.json').exists()
    assert len(publications)==1 and d.load(publications[0])==dict(appended=True,sha256=previous['report_sha'])
    assert (task/'REPORT_CL286.md').read_bytes().count(b'<!-- CL286 amendment04 report ')==1
    command=d.remote_command(plan,d.sha(approval),info['root']+'/p14_compare.py')
    compared=d.parsed(d.run_saved(d.ssh_argv(plan)+[command],'p14_final_comparison',rec),'P14_COMPARISON ')
    assert compared['case']==case and compared['passed'] and compared['roles']==15 and compared['crosses']==6
    assert compared['payload_comparisons']==ORDER and compared['report_sha256']==previous['report_sha']
    assert compared['real_HDF5_opens']==0
    d.save(rec/'FINAL_COMPARISON.json',compared)
    d.save(rec/'F4_RESULT.json',dict(case=case,passed=True,spawns=previous['spawns'],crosses=previous['crosses'],generation=len(stages)+1,report_sha256=previous['report_sha'],publication=d.load(publications[0]),archived=previous['archived']))
