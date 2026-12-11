"""Local-only transport/recovery assertions. No real SSH host, truth, or journal is used."""
import test_support as TS
import contextlib
import copy
import hashlib
import json
import os
from pathlib import Path
import sys
import threading
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch

import cl286_controller as CT
import cl286_preflight as PF
import cl286_truth as TR
from cl286_constructed import Checks
from new_acceptance import linux_exclusive


def check_error(call, words):
    try:
        call()
    except Exception as error:
        assert words in str(error), str(error)
        return str(error)
    raise AssertionError('expected error: ' + words)


def receipt(role='A1'):
    return dict(role=role, seed='20261006', freeze_sha256='f'*64, source_sha256='b'*64,
                opens=1, closes=1, gets=6, unique_windows=6, planned_windows=6, status='completed', products={})


def session_inputs(root, **transport):
    defaults=dict(poll_seconds=.01, reconnect_seconds=.01, ack_wait_hours=.00005, heartbeat_seconds=.02)
    defaults.update(transport)
    cfg=dict(launch=dict(work=str(root)),paths=dict(run=str(root/'truth_run_01')),transport=defaults)
    auth=('synthetic-freeze','f'*64,'synthetic-binding','b'*64)
    return auth,cfg


def wrapped_ack(envelope, value):
    keys=('run_id','freeze_sha256','bindings_sha256','mode','sequence','role','payload_sha256')
    return dict({k:envelope[k] for k in keys},acknowledgement=value)


def unit_cases(C, root):
    case='transport04 durable files';os.environ['CL286_CASE']=case
    p=root/'atomic.json';value=dict(v=1)
    first=TR.atomic_record(p,value)
    C.eq('atomic identical write idempotent',TR.atomic_record(p,value),first)
    C.true('atomic conflicting receipt rejected',bool(check_error(lambda:TR.atomic_record(p,dict(v=2)),'conflicting durable')))
    C.eq('atomic immutable bytes unchanged',TR.digest(p),first)
    C.eq('atomic temporary files removed',list(root.glob('.*.tmp')),[])
    for x in C.items:x.setdefault('case',case)

    case='transport04 authoritative idempotency';start=len(C.items);os.environ['CL286_CASE']=case
    log=root/'synthetic_journal.md';log.write_text('## 第 4 条（合成）\n',encoding='utf-8')
    with patch.object(CT,'exclusive_writer',linux_exclusive):
        r=receipt();a=CT.append_receipt(log,r,idempotent=True);first=CT.digest(log)
        C.eq('same receipt gets original acknowledgement',CT.append_receipt(log,r,idempotent=True),a)
        C.eq('same receipt does not append',CT.digest(log),first)
        CT.append_receipt(log,receipt('A2'),idempotent=True)
        C.eq('old receipt acknowledgement survives later entries',CT.append_receipt(log,r,idempotent=True),a)
        before=CT.digest(log);bad=dict(r,gets=5)
        C.true('same key differing content stops',bool(check_error(lambda:CT.append_receipt(log,bad,idempotent=True),'different authoritative content')))
        C.eq('conflict does not mutate journal',CT.digest(log),before)
        C.true('remote acknowledgement without journal entry stops',bool(check_error(
            lambda:CT.append_receipt(log,receipt('A3'),idempotent=True,existing_ack=a),'no matching authoritative entry')))
        C.eq('missing-entry conflict does not append',CT.digest(log),before)
        C.eq('authoritative number advances only twice',CT.last_number(log.read_bytes()),6)
    for x in C.items[start:]:x.setdefault('case',case)

    case='transport04 file lock and heartbeat';start=len(C.items);os.environ['CL286_CASE']=case
    base=root/'locked';base.mkdir();auth,cfg=session_inputs(base)
    with TR.RunSession(auth,cfg,'truth_run_01',False,request='1'*32) as s:
        first=TR.digest(s.directory/'launch.json');beat_time=(s.directory/'heartbeat.json').stat().st_mtime_ns
        C.true('second process lock acquisition rejected',bool(check_error(
            lambda:TR.RunSession(auth,cfg,'truth_run_01',False).__enter__(),'temporarily unavailable')))
        C.eq('rejected start preserves launch identity',TR.digest(s.directory/'launch.json'),first)
        time.sleep(.07)
        later=TR.load(s.directory/'heartbeat.json')
        C.true('heartbeat refreshes during work',(s.directory/'heartbeat.json').stat().st_mtime_ns>beat_time)
        C.eq('heartbeat identifies original process',[later['pid'],later['run_id'],later['freeze_sha256']],
             [os.getpid(),'truth_run_01','f'*64])
    C.eq('normal terminal record completed',TR.load(s.directory/'terminal.json')['status'],'completed')
    for x in C.items[start:]:x.setdefault('case',case)

    case='transport04 acknowledgement wait';start=len(C.items);os.environ['CL286_CASE']=case
    base=root/'wait';base.mkdir();auth,cfg=session_inputs(base,ack_wait_hours=.01)
    with TR.RunSession(auth,cfg,'truth_run_01',False,request='2'*32) as s:
        journal=TR.FileJournal(s);returned=[];errors=[]
        def wait():
            try:returned.append(journal(receipt()))
            except BaseException as exc:errors.append(str(exc))
        thread=threading.Thread(target=wait);thread.start()
        path=s.directory/'journal/001_A1.receipt.json'
        for _ in range(100):
            if path.exists():break
            time.sleep(.01)
        time.sleep(.05)
        C.eq('no next role before acknowledgement',returned,[])
        C.true('remote waits through missing connection',thread.is_alive())
        env=TR.load(path);ack=wrapped_ack(env,dict(role='A1',after_sha256='a'*64))
        bad=copy.deepcopy(ack);bad['payload_sha256']='0'*64
        C.true('wrong receipt acknowledgement rejected',bool(check_error(lambda:TR.validate_ack(env,bad),'does not identify')))
        response=TR.transport_operation(auth,cfg,'ack',dict(run_id='truth_run_01',mode='truth',stem='001_A1',ack=ack))
        thread.join(2)
        C.eq('wait resumes after durable acknowledgement',returned,[ack['acknowledgement']])
        C.eq('wait has no hidden errors',errors,[])
        C.eq('ack readback digest',response['sha256'],TR.digest(s.directory/'journal/001_A1.ack.json'))
        C.eq('ack resubmission is idempotent',TR.transport_operation(auth,cfg,'ack',dict(run_id='truth_run_01',mode='truth',stem='001_A1',ack=ack)),response)
    for x in C.items[start:]:x.setdefault('case',case)

    case='transport04 acknowledgement timeout';start=len(C.items);os.environ['CL286_CASE']=case
    base=root/'timeout';base.mkdir();auth,cfg=session_inputs(base)
    opened=[]
    def expired():
        with TR.RunSession(auth,cfg,'truth_run_01',False,request='3'*32) as s:
            opened.append('A1')
            TR.FileJournal(s)(receipt())
            opened.append('A2')
    C.true('ack deadline produces a stop',bool(check_error(expired,'acknowledgement deadline expired')))
    C.eq('timeout never reaches next role',opened,['A1'])
    C.true('timeout preserves stop report',(base/'truth_run_01/STOP_REPORT_CL286.md').is_file())
    C.true('timeout retains unacknowledged receipt',(base/'truth_run_01/journal/001_A1.receipt.json').is_file())
    C.eq('timeout terminal is failed',TR.load(base/'truth_run_01/terminal.json')['status'],'ack_timeout')
    for x in C.items[start:]:x.setdefault('case',case)

    case='transport04 training completed guard';start=len(C.items);os.environ['CL286_CASE']=case
    watch=root/'timing.jsonl';end=root/'end.json'
    def timings(seconds):
        watch.write_text(''.join(json.dumps(dict(epoch=e,batch_idx=0,end_s=10000,batch_s=seconds,before_batch_s=0))+'\n' for e in (8,9)))
    cfg=dict(training_watch=dict(path=str(watch),end_record=str(end)))
    timings(1900);end.write_text('{}')
    with patch.object(PF,'training_process_present',return_value=False),patch.object(PF.time,'monotonic',return_value=10000):
        result=PF.training_epoch_check(cfg)
    C.eq('finished training permits old slow epochs',result['epochs_seconds'],{'8':1900,'9':1900})
    C.eq('finished requires bound end record and absent PID',[result['terminal_record_exists'],result['training_process_present'],result['training_finished']],[True,False,True])
    for exists,present in ((True,True),(False,True),(False,False)):
        if not exists and end.exists():end.unlink()
        with patch.object(PF,'training_process_present',return_value=present),patch.object(PF.time,'monotonic',return_value=10000):
            C.true('unproven finish retains 30 minutes '+str((exists,present)),bool(check_error(lambda:PF.training_epoch_check(cfg),'exceeds 30 minutes' if present else '训练状态无法证明已结束')))
    timings(1800)
    with patch.object(PF,'training_process_present',return_value=True),patch.object(PF.time,'monotonic',return_value=10000):
        C.eq('running training exact 1800 seconds still passes',PF.training_epoch_check(cfg)['epochs_seconds'],{'8':1800,'9':1800})
    timings(1800.01)
    with patch.object(PF,'training_process_present',return_value=True),patch.object(PF.time,'monotonic',return_value=10000):
        C.true('running training above 1800 still stops',bool(check_error(lambda:PF.training_epoch_check(cfg),'exceeds 30 minutes')))
    for x in C.items[start:]:x.setdefault('case',case)


def main():
    root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=False)
    C=Checks();errors=[]
    try:
        unit_cases(C,root)
    except BaseException:
        errors.append(traceback.format_exc());print(errors[-1],flush=True)
    result=dict(passed=not errors and all(r['ok'] for r in C.items),checks=C.items,exceptions=errors)
    (root/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(len(C.items),'transport04 unit assertions',result['passed'],flush=True)
    return int(not result['passed'])


if __name__=='__main__':raise SystemExit(main())
