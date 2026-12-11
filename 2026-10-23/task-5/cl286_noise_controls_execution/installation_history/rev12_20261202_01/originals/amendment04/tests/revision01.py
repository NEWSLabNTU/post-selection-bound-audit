"""Local fault injection for CL391. Every process, journal and input belongs to a synthetic fixture."""
import test_support as TS
import base64
import contextlib
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
import cl286_controller as CT
import cl286_truth as TR
import cl286_preflight as PF
from cl286_constructed import Checks
from new_acceptance import linux_exclusive
from transport04 import receipt, check_error, session_inputs
import lifecycle04 as L


def torn_journal(C, root):
    prefix='## 第 4 条（本机合成）\n'.encode()
    r=receipt();stamp='2026-11-20T12:00:00+08:00'
    entry=CT.receipt_entry(prefix,5,r,stamp)
    # Every byte, hence all header/key/JSON boundaries and every split UTF-8 character.
    for cut in range(len(entry)+1):
        folder=root/str(cut);folder.mkdir(parents=True)
        log=folder/'synthetic.md';log.write_bytes(prefix)
        pending=dict(original_length=len(prefix),original_sha256=hashlib.sha256(prefix).hexdigest(),number=5,
                     local_time=stamp,entry_base64=base64.b64encode(entry).decode(),entry_sha256=hashlib.sha256(entry).hexdigest())
        CT.durable_local_record(CT.pending_directory(log)/'000005.json',pending)
        pid=os.fork()
        if pid==0:
            with log.open('ab') as stream:
                stream.write(entry[:cut]);stream.flush();os.fsync(stream.fileno())
            os._exit(79)
        _,status=os.waitpid(pid,0)
        with patch.object(CT,'exclusive_writer',linux_exclusive):
            ack=CT.append_receipt(log,r,idempotent=True)
            twice=CT.append_receipt(log,r,idempotent=True)
        C.eq('torn byte %d'%cut,[os.waitstatus_to_exitcode(status),log.read_bytes()==prefix+entry,ack==twice,ack['number']], [79,True,True,5])
    folder=root/'conflict';folder.mkdir();log=folder/'synthetic.md';log.write_bytes(prefix+b'WRONG')
    CT.durable_local_record(CT.pending_directory(log)/'000005.json',pending)
    before=log.read_bytes()
    with patch.object(CT,'exclusive_writer',linux_exclusive):
        C.true('foreign torn tail fails closed',bool(check_error(lambda:CT.append_receipt(log,r,True),'tail conflict')))
    C.eq('foreign tail never truncated or rewritten',log.read_bytes(),before)


def process_cases(C, root):
    root.mkdir();end=root/'bound_training_run'/'end.json';end.parent.mkdir();end.write_text('{}')
    cfg=dict(training_watch=dict(end_record=str(end)))
    original=dict(pid=588710,state='S',command='python train --run bound_training_run',started_epoch=end.stat().st_mtime-10)
    for label, row, expected in [('original',original,True),('gone',None,False),('zombie',dict(original,state='Z'),False),
        ('reused command',dict(original,command='unrelated'),False),('reused birth',dict(original,started_epoch=end.stat().st_mtime+10),False)]:
        with patch.object(TR,'process_identity',return_value=row),patch.object(os,'kill') as kill,patch.object(os,'killpg') as killpg:
            C.eq('training identity '+label,PF.training_process_present(cfg),expected)
            C.eq('no training signal '+label,[kill.call_count,killpg.call_count],[0,0])
    with patch.object(TR,'process_identity',return_value=dict(pid=588710,state='unknown')):
        C.true('training permission refusal is explicit',bool(check_error(lambda:PF.training_process_present(cfg),'permission denied')))
    record=dict(pid=42,process_group=42,session=42,start_ticks='100',boot_id='boot')
    member=dict(record,pid=43,state='S',start_ticks='101')
    for label,boot,leader,child,want in [('own child','boot',None,member,True),('gone','boot',None,None,False),
        ('zombie child','boot',None,dict(member,state='Z'),False),('reused group','boot',dict(record,state='S',start_ticks='200'),None,False),
        ('reboot','new',None,member,False),('permission','boot',dict(state='unknown'),None,'process ownership unresolved for PID 42: basic identity unreadable')]:
        def identity(pid, **unused):return leader if pid==42 else child
        with patch.object(Path,'read_text',return_value=boot),patch.object(Path,'iterdir',return_value=iter([Path('/proc/43')])),patch.object(TR,'process_identity',side_effect=identity),patch.object(os,'kill') as kill,patch.object(os,'killpg') as killpg:
            C.eq('group identity '+label,check_error(lambda:TR.group_present(record),'PID 42') if label=='permission' else TR.group_present(record),want)
            C.eq('no group signal '+label,[kill.call_count,killpg.call_count],[0,0])
    with patch.object(Path,'read_text',side_effect=PermissionError('synthetic denied')):
        C.eq('group permission exception is contained',check_error(lambda:TR.group_present(record),'cannot read /proc'),'cannot read /proc ownership metadata: synthetic denied')
    for token,want in [('old',True),('another-run',False)]:
        with patch.object(Path,'read_text',return_value='boot'),patch.object(Path,'iterdir',return_value=iter([Path('/proc/43')])),patch.object(TR,'process_identity',side_effect=lambda p,**kw:None if p==42 else member),patch.object(Path,'read_bytes',return_value=('CL286_RUN_OWNER='+token+'\0').encode()),patch.object(os,'killpg') as signals:
            C.eq('leader gone session owner '+token,TR.group_present(dict(record,owner_token='old')),want)
            C.eq('leader gone no signal '+token,signals.call_count,0)


def data_cases(C, root):
    root.mkdir();data=root/'data';data.mkdir();work=root/'work';work.mkdir()
    cfg=dict(paths=dict(data=str(data)),free_bytes=0);auth=('f','f'*64,'b','b'*64)
    sha=TR.persist_role_result(work,'A1',None,cfg,auth);reference=TR.load(work/'A1.result.json')
    C.eq('WORK contains metadata only',set(reference),{'path','sha256','freeze_sha256','bindings_sha256','role'})
    C.true('payload belongs to bound DATA continuation',Path(reference['path']).resolve().is_relative_to(data/'continuation'))
    r=dict(receipt(),resume_result_sha256=sha)
    C.eq('DATA payload recovers without truth',TR.recover_role_result(work,r,cfg,auth),None)
    before=sorted(str(p) for p in data.rglob('*'))
    with patch.object(TR.shutil,'disk_usage',return_value=SimpleNamespace(free=0)):
        C.true('capacity checked before DATA write',bool(check_error(lambda:TR.persist_role_result(work,'A2',None,dict(cfg,free_bytes=1),auth),'capacity')))
    C.eq('capacity failure adds no files',sorted(str(p) for p in data.rglob('*')),before)
    # Fetch uses a fixed metadata list and never includes either side of the continuation payload.
    import inspect
    fetch=inspect.getsource(CT.fetch_reports)
    C.eq('fetch excludes scalar continuation payload','result.json' in fetch or 'continuation/' in fetch,False)
    C.true('fetch remains an explicit allowlist',"names = [" in fetch or "names = (" in fetch)


def committed_request(C, root):
    root.mkdir();auth,cfg=session_inputs(root);directory=TR.run_directory(cfg,'truth_run_01',False);directory.mkdir()
    identity=TR.run_identity(auth,'truth_run_01',False);nonce='c'*32
    launch=dict(identity,pid=99999999,boot_id='synthetic',start_ticks='1',session=99999999,process_group=99999999,generation=1,request=nonce)
    with TR.startup_lock(directory) as folder:TR.atomic_record(folder/'identity.json',identity)
    TR.atomic_record(directory/'launches/0001.json',launch)
    request=dict(identity,request=nonce,**{'continue':False})
    before=TR.digest(directory/'launches/0001.json')
    with patch.object(TR.subprocess,'run',side_effect=AssertionError('duplicate spawn')):
        result=TR.transport_operation(auth,cfg,'launch',request)
    C.eq('same committed request reuses generation',result['committed_generation'],1)
    C.eq('same committed request retains history',TR.digest(directory/'launches/0001.json'),before)
    C.eq('missing current record repaired from commit',TR.load(directory/'launch.json'),launch)
    C.eq('no second history member',len(list((directory/'launches').glob('*.json'))),1)


def stopped_access(C, base, scenario):
    f=L.setup(base,scenario);p=L.start(f);path=L.run_path(f)
    C.eq('first controller stops',L.finish(f,p),1)
    time.sleep(1)
    before=(f['remote']/'events.txt').read_text().splitlines().count('open')
    p=L.start(f,['--continue','truth_run_01']);rc=L.finish(f,p)
    completable=scenario in ('parent_after_actual','parent_before_journal')
    C.eq('continue completion eligibility',rc,0 if completable else 1)
    body=f['log'].read_text();key='CL286-amendment04/'+f['auth'][1]+'/A1\n'
    C.eq('orphan A1 logged exactly once',body.count(key),1)
    if completable:
        L.completed(C,f,path)
        C.eq('completed orphan A1 never reopened',TR.load(path/'A1.actual.json')['opens'],1)
    else:
        C.eq('stopped orphan never reopened',(f['remote']/'events.txt').read_text().splitlines().count('open'),before)
        C.eq('stopped orphan blocks next role',(path/'A2.draft.json').exists(),False)
        env=TR.load(path/'journal/001_A1.receipt.json')
        C.eq('stopped access status',env['payload']['status'],'stopped')
        if scenario=='constructor_exit':
            C.eq('constructor exit has no marker',(path/'A1.opened.json').exists(),False)
            C.eq('constructor uncertainty never reported zero',[env['payload']['opens'],env['payload']['read_state']],[None,'可能已打开，次数不明'])
    p=L.start(f,['--attach','truth_run_01']);L.finish(f,p)
    C.eq('repeat attach never duplicates A1',f['log'].read_text().count(key),1)


def timeout_continue(C, base):
    f=L.setup(base,'ack_timeout_revision01');f['env']['CL286_TEST_SCENARIO']='long_step';p=L.start(f);path=L.run_path(f)
    L.until(lambda:(f['control']/'long_step_started').exists());L.kill_controller(f,p,'local timeout test')
    (f['control']/'release').write_text('release')
    terminal=L.until(lambda:TR.optional_record(path/'terminal.json'),120)
    C.eq('timeout classified separately',terminal['status'],'ack_timeout')
    stop=TR.digest(path/'STOP_REPORT_CL286.md');envelope=TR.digest(path/'journal/001_A1.receipt.json')
    p=L.start(f,['--continue','truth_run_01']);C.eq('direct continue reconciles expired receipt',L.finish(f,p),0)
    L.completed(C,f,path)
    C.eq('expired receipt and deadline unchanged',TR.digest(path/'journal/001_A1.receipt.json'),envelope)
    C.eq('original timeout STOP retained',TR.digest(path/'STOP_REPORT_CL286.md'),stop)
    C.eq('old timeout terminal retained',TR.load(path/'terminals/0001.json')['status'],'ack_timeout')


def startup_case(C, base, fault):
    f=L.setup(base,'startup');f['env']['CL286_TEST_CRASH_AFTER']=fault
    p=L.start(f);C.eq('startup injected exit controller',L.finish(f,p),1)
    path=f['remote']/'truth_run_01'
    history={p.name:TR.digest(p) for p in (path/'launches').glob('*.json')}
    p=L.start(f,['--continue','truth_run_01']);C.eq('startup safely continues',L.finish(f,p),0)
    L.completed(C,f,path)
    C.eq('committed launch history bytes retained',{n:TR.digest(path/'launches'/n) for n in history},history)
    launches=sorted((path/'launches').glob('*.json'))
    C.eq('no launch generation collision',[TR.load(p)['generation'] for p in launches],list(range(1,len(launches)+1)))


def probe_case(C, base):
    f=L.setup(base,'probe_exit',preflight=True);p=L.start(f);path=L.run_path(f)
    C.eq('probe injected exit',L.finish(f,p),1)
    before={n:TR.digest(path/(n+'.json')) for n in 'abcd'}
    old={str(p):TR.digest(p) for p in (path/'e_attempts').rglob('*') if p.is_file()}
    C.eq('unfinished e checkpoint absent',(path/'e.json').exists(),False)
    p=L.start(f,['--continue',path.name]);C.eq('probe continuation succeeds',L.finish(f,p),0)
    L.completed(C,f,path)
    C.eq('a-d exact bytes retained',{n:TR.digest(path/(n+'.json')) for n in 'abcd'},before)
    C.eq('prior probe bytes retained',{n:TR.digest(n) for n in old},old)
    C.eq('fresh e attempt directory',len(list((path/'e_attempts').iterdir())),2)


def preflight_identity_case(C, base):
    f=L.setup(base,'startup',preflight=True);f['env']['CL286_TEST_CRASH_AFTER']='preflight_identity'
    p=L.start(f);path=L.run_path(f);C.eq('preflight identity crash stops controller',L.finish(f,p),1)
    identity=TR.digest(path/'preflight.identity.json');history=TR.digest(path/'launches/0001.json')
    C.eq('preflight crash was before a',(path/'a.json').exists(),False)
    p=L.start(f,['--continue',path.name]);C.eq('preflight identity crash resumes',L.finish(f,p),0)
    L.completed(C,f,path)
    C.eq('preflight identity retained',TR.digest(path/'preflight.identity.json'),identity)
    C.eq('preflight startup commit retained',TR.digest(path/'launches/0001.json'),history)


def cross_case(C, base, scenario):
    f=L.setup(base,scenario)
    if scenario=='cross_checkpoint':f['env']['CL286_TEST_CRASH_AFTER']='cross_checkpoint'
    p=L.start(f);path=L.run_path(f);C.eq('cross injected exit',L.finish(f,p),1)
    receipts={r:TR.digest(path/(r+'.actual.json')) for r in ('B1','C1')}
    outputs={k:v for r in receipts for k,v in TR.load(path/(r+'.actual.json'))['products'].items()}
    p=L.start(f,['--continue','truth_run_01']);C.eq('cross continuation succeeds',L.finish(f,p),0)
    L.completed(C,f,path)
    C.eq('B C receipts never regenerated',{r:TR.digest(path/(r+'.actual.json')) for r in receipts},receipts)
    C.eq('B C output digests unchanged',{p:TR.digest(p) for p in outputs},outputs)
    calls=(f['control']/'cross_calls').read_text().splitlines()
    C.eq('only incomplete wrapper reruns',len(calls),7 if scenario in ('cross_staging','cross_authorized') else 6)
    crossbase=Path(next(iter(outputs))).parent.parent
    C.eq('incomplete wrapper evidence archived',bool(list((crossbase/'cross_attempt_history').glob('*'))),scenario in ('cross_staging','cross_authorized'))


def serial(value):
    if isinstance(value,bytes):return hashlib.sha256(value).hexdigest()
    if isinstance(value,set):return sorted(value)
    raise TypeError(type(value))


def main():
    root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=False);C=Checks();errors=[]
    cases=sys.argv[2:] or ['process','data','torn','mid_open','parent_after_marker','parent_after_actual','worker_after_actual','parent_before_journal','constructor_exit','timeout','probe']+['startup_'+f for f in ('intent','request_intent','request','history','current','heartbeat','before_prepared','prepared')]+['cross_staging','cross_authorized','cross_promoted','cross_checkpoint']
    for case in cases:
        first=len(C.items);os.environ['CL286_CASE']='revision01 '+case
        try:
            if case=='process':process_cases(C,root/case)
            elif case=='data':data_cases(C,root/case)
            elif case=='committed':committed_request(C,root/case)
            elif case=='torn':torn_journal(C,root/case)
            elif case=='timeout':timeout_continue(C,root/case)
            elif case=='probe':probe_case(C,root/case)
            elif case=='preflight_identity':preflight_identity_case(C,root/case)
            elif case.startswith('startup_'):startup_case(C,root/case,case[8:])
            elif case.startswith('cross_'):cross_case(C,root/case,case)
            else:stopped_access(C,root/case,case)
        except BaseException:
            errors.append(dict(case=case,error=traceback.format_exc()));print(errors[-1]['error'],flush=True)
        for row in C.items[first:]:row.setdefault('case','revision01 '+case)
        result=dict(passed=not errors and all(x['ok'] for x in C.items),checks=C.items,exceptions=errors)
        (root/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=serial)+'\n',encoding='utf-8')
        print(case,len(C.items),'assertions',result['passed'],flush=True)
        if not result['passed']:break
    return int(not result['passed'])


if __name__=='__main__':raise SystemExit(main())
