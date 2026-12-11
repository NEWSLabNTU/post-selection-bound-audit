"""Read only the finished local S8 execution records. No connections or process operations."""
import hashlib
import json
import os
from pathlib import Path
import stat

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[1]
S7=HERE.parent/'s7_f4_01'
RECORDS=HERE/'records'
CASES=('F4a','F4b','F4c','F4d','F4e','F4old','F4main')
UNKNOWN='UNKNOWN'

def data(path):
    return json.loads(path.read_bytes())

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()

def ledger(folder):
    result={}
    def walk(d):
        for p in sorted(d.iterdir()):
            st=p.lstat()
            if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',1024):
                raise ValueError('reparse entry '+str(p))
            key=p.relative_to(folder).as_posix()
            if stat.S_ISDIR(st.st_mode):
                result[key+'/']=None
                walk(p)
            elif stat.S_ISREG(st.st_mode):
                result[key]=dict(bytes=st.st_size,sha256=digest(p))
            else:raise ValueError('nonregular entry '+str(p))
    walk(folder)
    return result

def checked_pin(path,want):
    got=digest(path) if path.is_file() else None
    return dict(path=str(path),expected=want,observed=got,match=got==want)

def below(base,rel):
    path=(base/rel).resolve()
    if not path.is_relative_to(base):raise ValueError('pin escapes '+str(path))
    return path

def command(folder,stem):
    files={k:folder/(stem+'.'+k) for k in ('before.json','after.json','stdout.txt','stderr.txt')}
    return {k: (dict(path=str(p),sha256=digest(p),**({'value':data(p)} if k.endswith('.json') else {})) if p.is_file() else None) for k,p in files.items()}

def extract(path,tag):
    if not path.is_file():return []
    return [json.loads(line[len(tag):]) for line in path.read_text(encoding='utf8').splitlines() if line.startswith(tag)]

def get_rc(cmd):
    after=cmd.get('after.json')
    return after['value']['rc'] if after else UNKNOWN

def inspect_case(name,base,record):
    folder=HERE/'ssh_records'
    row=dict(case=name,prepared_in_S7=True,prepared_in_S8_readback=name in record,local_wrapper=command(folder,name),
             remote_start=UNKNOWN,remote_terminal=UNKNOWN,latest_witness_quiescent=UNKNOWN,case_acceptance=UNKNOWN,
             generations=[],readback_at_start='no prior launch evidence' if name in record else UNKNOWN)
    if name=='F4main':
        raw=extract(folder/'F4main.stdout.txt','MAIN_MODULE_PASS ')
        row['witnesses']=raw
        if len(raw)==1:
            row['remote_start']='observed by main-module witness'
        if len(raw)==1 and get_rc(row['local_wrapper'])==0:
            row['case_acceptance']='PASS'
            row['remote_terminal']='main authentication witness finished'
        row['started_in_this_execution']=True if raw else (False if not row['local_wrapper']['before.json'] and name in record else UNKNOWN)
        row['case_completed']=row['case_acceptance']=='PASS'
        row['behavioral_acceptance']=row['case_acceptance']
        row['current_process_state']=UNKNOWN
        return row
    if not base.is_dir():
        row.update(started_in_this_execution=False if name in record and not row['local_wrapper']['before.json'] else UNKNOWN,case_completed=False,behavioral_acceptance=UNKNOWN,current_process_state=UNKNOWN)
        return row
    rec=base/'records';root=base/'task/truth_run_01'
    tree=ledger(base);row['local_files']=tree
    connections=[];launches=[]
    for rel,e in tree.items():
        if e is None:continue
        p=below(base,rel)
        if '/connections/' in rel and rel.endswith('.exit.json'):
            connections.append(dict(path=rel,sha256=e['sha256'],result=data(p)))
        if p.name=='remote_launch.json':
            launch=data(p)
            launches.append(dict(path=rel,sha256=e['sha256'],generation=launch.get('generation'),run_id=launch.get('run_id'),request=launch.get('request'),pid=launch.get('pid')))
    row['native_connection_exits']=connections
    row['native_launch_receipts']=launches
    if launches:row['remote_start']='observed in native controller receipt'
    for gen in range(1,4):
        prefix='witness_g'+str(gen)
        call=command(rec,prefix)
        if not any(call.values()):continue
        witnesses=extract(rec/(prefix+'.stdout.txt'),'F4_WITNESS ')
        item=dict(generation=gen,command=call)
        if len(witnesses)==1 and get_rc(call)==0:
            w=witnesses[0];t=w['terminal'];spawns=w['spawns'];exits=w['exit_checks']
            item.update(terminal=t,launch=w['launch'],spawns=spawns,
                        exit_checks=exits,transactions=w.get('crosses'),report_sha=w.get('report_sha'))
            item['role_evidence']={}
            for key,e in w['roles'].items():
                durable=e.get('acknowledged_record')
                item['role_evidence'][key]={'status':e.get('status'),'opens':e.get('opens'),'closes':e.get('closes'),'number':e.get('number'),
                    'records':{label:e.get(label) for label in ('draft','opened','actual','interrupted','acknowledged','envelope','ack')},
                    'acknowledged_record':durable,'acknowledged_top_level_keys':sorted(durable) if isinstance(durable,dict) else [],
                    'acknowledged_run_id_at_root':isinstance(durable,dict) and 'run_id' in durable,
                    'acknowledged_child_object_keys':{k:sorted(v) for k,v in (durable or {}).items() if isinstance(v,dict)}}
            row['remote_start']='observed in independent witness'
            row['remote_terminal']=t['status']
            row['latest_witness_quiescent']=bool(exits) and all(v is False for v in exits[-1].values())
        ctrl=rec/('saved_controls_g%d.json'%gen)
        item['saved_control']=data(ctrl) if ctrl.is_file() else None
        row['generations'].append(item)
    for rel in ('native.before.json','native.after.json','checker_identities.json','initial_copy.json','FINAL_COMPARISON.json','F4_RESULT.json'):
        path=rec/rel
        if path.is_file():row[rel]=data(path)
    if (rec/'witness_after_denial.stdout.txt').is_file():
        call=command(rec,'witness_after_denial')
        row['negative_comparator_readback']=dict(command=call)
        witnesses=extract(rec/'witness_after_denial.stdout.txt','F4_WITNESS ')
        if len(witnesses)==1 and get_rc(call)==0:
            row['negative_comparator_readback']['terminal']=witnesses[0]['terminal']
    if row.get('F4_RESULT.json',{}).get('passed') is True and get_rc(row['local_wrapper'])==0:
        row['case_acceptance']='PASS'
    elif row.get('native.after.json',{}).get('error') or get_rc(row['local_wrapper']) not in (0,UNKNOWN):
        row['case_acceptance']='STOP'
    # A proven terminal applies only to its generation. Failure before independent readback
    # of a later invocation leaves that invocation's remote disposition unknown.
    row['current_process_state']=UNKNOWN
    row['started_in_this_execution']=True if row['remote_start']!=UNKNOWN else UNKNOWN
    row['case_completed']=row['case_acceptance']=='PASS'
    row['behavioral_acceptance']='PASS' if row['case_completed'] else UNKNOWN
    return row

def run(report):
    step=data(RECORDS/'STEP0.json')
    trees={}
    for which,path in [(S7.name,S7),('c849F4a',PROJECT/'c849F4a')]:
        before=step['snapshots'][which];now=ledger(path)
        trees[which]={'compared':len(set(before)|set(now)),'old_count':len(before),'new_count':len(now),'match':before==now,
                      'changed':[dict(path=n,expected=before.get(n),observed=now.get(n),was_present=n in before,is_present=n in now) for n in sorted(set(before)|set(now)) if n not in before or n not in now or before[n]!=now[n]]}
    report['preservation']=trees
    candidates=[]
    roots=[PROJECT/('amendment04_revision%d_candidate'%i) for i in (11,12)]
    for item in step['checks']:
        if item['name']!='candidate member':continue
        p=Path(item['path']).resolve()
        if not any(p.is_relative_to(r) for r in roots):raise ValueError('candidate pin outside allowed roots')
        candidates.append(checked_pin(p,item['expected']))
    report['candidate_members']=candidates
    auth=data(HERE/'LOCAL_CONTINUATION.json');sending=data(HERE/'SENDING_PINS.json')
    pins=[checked_pin(below(HERE,n),h) for n,h in auth['local_pins'].items()]
    pins.extend([checked_pin(HERE/'LOCAL_CONTINUATION.json',sending['local_continuation_sha256']),checked_pin(S7/'APPROVAL.json',auth['remote_approval_sha256']),checked_pin(S7/'ssh_records_retry_01/03_prepare_once.stdout.txt',auth['prepared_stdout_sha256'])])
    for name,key in [('run_s8.py','entry_sha256'),('GUARD_CONTROL_PLAN.md','guard_plan_sha256'),('BINDING_CONTROL_PLAN.md','binding_plan_sha256'),('PREPARED_PROBE_PLAN.md','prepared_plan_sha256')]:
        pins.append(checked_pin(HERE/name,sending[key]))
    report['continuation_pins']=pins
    report['preservation_ok']=all(v['match'] for v in trees.values()) and len(candidates)==len({r['path'] for r in candidates})==41 and all(i['match'] for i in candidates+pins)
    commands=HERE/'ssh_records'
    report['prerequisites']={s:command(commands,s) for s in ('00_nvidia_smi','01_prepared_readback')}
    prepared=extract(commands/'01_prepared_readback.stdout.txt','PREPARED_CASE ')
    readback=get_rc(report['prerequisites']['01_prepared_readback'])==0
    names={r['case'] for r in prepared if r.get('launch_evidence')=='absent'} if readback else set()
    report['prepared_readback']=prepared
    plan=data(HERE/'PLAN.json')
    report['cases']=[]
    for name in CASES:
        base=PROJECT/('c849F4aS8' if name=='F4a' else 'c849'+name)
        if Path(plan['local_roots'][name]).resolve()!=base:raise ValueError('local case mapping differs')
        report['cases'].append(inspect_case(name,base,names))
    diagnosis=RECORDS/'FIRST_FAILURE_DIAGNOSIS.json'
    report['first_failure_diagnosis']=dict(path=str(diagnosis),sha256=digest(diagnosis),value=data(diagnosis)) if diagnosis.is_file() else None
    receipts=[]
    for case in report['cases']:
        for c in case.get('native_connection_exits',[]):
            receipts.append(dict(case=case['case'],kind='native controller SSH',path=c['path'],rc=c['result']['rc']))
    # Only actual subprocess argv with ssh[.exe] as argv[0], and its matching exit, count here.
    for directory in [commands]+[PROJECT/('c849F4aS8' if n=='F4a' else 'c849'+n)/'records' for n in CASES]:
        if not directory.exists():continue
        for first in sorted(directory.glob('*.before.json')):
            before=data(first)
            argv=before.get('argv',[])
            after=first.with_name(first.name.removesuffix('.before.json')+'.after.json')
            if not argv or Path(argv[0]).name.lower() not in ('ssh','ssh.exe') or not after.is_file():continue
            receipts.append(dict(kind='foreground SSH',path=str(first),end=str(after),rc=data(after)['rc']))
    report['observed_ssh_returns']=receipts
    report['observed_ssh_return_count']=len(receipts)
    overall=RECORDS/'ALL_F4_RESULT.json'
    report['published_overall']=data(overall) if overall.exists() else None
    report['workflow_exit_records']={p.name:p.read_text(encoding='utf-8-sig').strip() for p in sorted(RECORDS.glob('*.exit.txt'))}
    report['all_cases_accepted']=all(r['case_acceptance']=='PASS' for r in report['cases']) and (report['published_overall'] or {}).get('passed') is True

def main():
    report={'schema':1,'scope':'local records only; historical observations retain their observation time'}
    try:run(report)
    except Exception as exc:report['audit_error']=repr(exc)
    with (RECORDS/'CLOSEOUT.json').open('x',encoding='utf8') as out:json.dump(report,out,ensure_ascii=True,sort_keys=True,indent=2)
    print(json.dumps(dict(preservation_ok=report.get('preservation_ok'),all_cases_accepted=report.get('all_cases_accepted'),audit_error=report.get('audit_error'),
                          cases=[(r['case'],r['remote_start'],r['remote_terminal'],r['case_acceptance']) for r in report.get('cases',[])])))
    return 0 if report.get('preservation_ok') and 'audit_error' not in report else 1

if __name__=='__main__':
    raise SystemExit(main())
