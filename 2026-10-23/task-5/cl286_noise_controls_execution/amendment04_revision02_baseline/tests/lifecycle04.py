"""Real local processes + stub SSH exercise detach, reconnect, attach and continue."""
import test_support as TS
from datetime import datetime
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import traceback

import cl286_controller as CT
import cl286_truth as TR
from cl286_constructed import Checks
from fixture import make_inputs


def until(call, seconds=120, description='fixture condition'):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        value=call()
        if value:return value
        time.sleep(.05)
    raise AssertionError('timed out: '+description)


def reuse_setup(base, scenario, preflight, full):
    remote=base/'remote';local=base/'desktop/task';pkg=remote/'amendment04'
    assert not list(remote.glob('preflight_runs/*/launch.json')) and not (remote/'truth_run_01/launch.json').exists()
    cfg=TR.load(pkg/'config.json');freeze=remote/'CODE_FREEZE_CL286_AMENDMENT_04.md';binding=remote/'bindings.json'
    for path in pkg.glob('cl286_*.py'):assert TR.digest(path)==TR.digest(TS.HERE/path.name),path
    auth=(str(freeze),TR.digest(freeze),str(binding),TR.digest(binding),str(pkg))
    log=local.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';assert CT.last_number(log.read_bytes())==4
    control=base/'control'
    env=dict(os.environ,CL286_TEST_LOCAL_TASK=str(local),CL286_TEST_SCENARIO=scenario,
             CL286_TEST_CONTROL_DIR=str(control),CL286_TEST_NETWORK_DOWN=str(control/'offline'),CL286_TEST_SSH_LOG=str(control/'ssh_calls.txt'))
    args=['--freeze-sha',auth[1],'--bindings-sha',auth[3],'--remote-bindings',auth[2]]+(['--preflight'] if preflight else [])
    TR.atomic_record(control/('reused_setup_'+str(time.time_ns())+'.json'),dict(at=datetime.now().astimezone().isoformat(),freeze_sha256=auth[1],bindings_sha256=auth[3],no_previous_launch=True))
    print('reusing completed synthetic input setup',base,flush=True)
    return dict(base=base,remote=remote,local=local,log=log,control=control,env=env,args=args,auth=auth,preflight=preflight,controllers=[],journal_sha=CT.digest(log))


def setup(base, scenario, preflight=False, full=False):
    if base.exists() and os.environ.get('CL286_TEST_REUSE_SETUP')=='1':return reuse_setup(base,scenario,preflight,full)
    base.mkdir();remote=base/'remote';remote.mkdir()
    print('constructing',base.name,'full scale' if full else 'small fixture',flush=True)
    auth,cfg,binding=make_inputs(remote,windows=2915 if full else 7,replaceable=2455 if full else 6)
    pkg=Path(auth[-1]);pkg.rename(remote/'amendment04');pkg=remote/'amendment04'
    freeze=remote/'CODE_FREEZE_CL286_AMENDMENT_04.md';Path(auth[0]).rename(freeze)
    auth=(str(freeze),auth[1],auth[2],auth[3],str(pkg))
    stub=TS.HERE/'tests/ssh_stub.py';stub.chmod(0o755)
    cfg.update(desktop=dict(python=sys.executable,ssh=str(stub),target='fixture',free_bytes=0),
               launch=dict(work=str(remote),python=sys.executable))
    cfg['paths']['run']=str(remote/'truth_run_01')
    cfg['transport']=dict(poll_seconds=.05,reconnect_seconds=.05,ack_wait_hours=2,heartbeat_seconds=.1)
    if scenario=='ack_timeout':cfg['transport']['ack_wait_hours']=.0005
    if scenario=='ack_timeout_revision01':cfg['transport']['ack_wait_hours']=.01
    if scenario=='conflicting_entry':cfg['transport']['ack_wait_hours']=.02
    if full:
        binding['cross_permitted'].update({k:[6,2455] for k in ('rho_D','st','ts')})
    auth=TS.resign(auth,cfg,binding)
    local=base/'desktop/task';local.mkdir(parents=True)
    shutil.copytree(pkg,local/'amendment04');shutil.copyfile(auth[0],local/freeze.name)
    log=local.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    log.write_text('## 第 4 条（合成）\n',encoding='utf-8');(local/'REPORT_CL286.md').write_text('Synthetic report\n')
    control=base/'control';control.mkdir()
    env=dict(os.environ,CL286_TEST_LOCAL_TASK=str(local),CL286_TEST_SCENARIO=scenario,
             CL286_TEST_CONTROL_DIR=str(control),CL286_TEST_NETWORK_DOWN=str(control/'offline'),
             CL286_TEST_SSH_LOG=str(control/'ssh_calls.txt'))
    for key in ('PYTHONPATH','CL286_TRACE'):env.pop(key,None)
    args=['--freeze-sha',auth[1],'--bindings-sha',auth[3],'--remote-bindings',auth[2]]
    if preflight:args+=['--preflight']
    return dict(base=base,remote=remote,local=local,log=log,control=control,env=env,args=args,
                auth=auth,preflight=preflight,controllers=[],journal_sha=CT.digest(log))


def start(f, extra=()):
    n=len(list(f['base'].glob('controller_*.stdout.txt')))+1
    stdout=(f['base']/('controller_%d.stdout.txt'%n)).open('xb')
    stderr=(f['base']/('controller_%d.stderr.txt'%n)).open('xb')
    p=subprocess.Popen([sys.executable,'-S','-B',str(TS.HERE/'tests/controller_fixture_entry.py')]+f['args']+list(extra),
                       env=f['env'],stdout=stdout,stderr=stderr)
    f['controllers'].append((p,stdout,stderr));return p


def finish(f,p,seconds=600):
    rc=p.wait(timeout=seconds)
    for process,out,err in f['controllers']:
        if process is p:out.close();err.close()
    return rc


def kill_controller(f,p,reason):
    pid=p.pid;p.kill();finish(f,p,10)
    path=f['control']/('killed_%d.json'%pid)
    path.write_text(json.dumps(dict(at=datetime.now().astimezone().isoformat(),pid=pid,reason=reason,
                                   only_created_local_controller_killed=True),indent=2)+'\n')


def run_path(f):
    if not f['preflight']:return f['remote']/'truth_run_01'
    return until(lambda:next((p for p in (f['remote']/'preflight_runs').glob('*') if not p.name.startswith('.')),None) if (f['remote']/'preflight_runs').exists() else None,
                 120,'preflight run directory')


def launch_record(path):
    return until(lambda:TR.load(path/'launch.json') if (path/'launch.json').exists() else None,120,'launch metadata')


def completed(C,f,path):
    C.eq('terminal completed',TR.load(path/'terminal.json')['status'],'completed')
    if f['preflight']:
        report=TR.load(path/'PREFLIGHT.json')
        C.eq('preflight a-j passed',[report['checks'][k]['status'] for k in 'abcdefghij'],['通过']*10)
        C.eq('preflight keeps authoritative test journal unchanged',CT.digest(f['log']),f['journal_sha'])
        C.eq('preflight never creates truth output',(f['remote']/'truth_run_01').exists(),False)
        C.eq('preflight zero development opens/gets',[report['development_h5_opens'],report['development_gets']],[0,0])
        return report
    records=[TR.load(p) for p in path.glob('*.actual.json')]
    C.eq('all 15 actual role receipts complete',len(records),15)
    C.eq('every role opens and closes once',sorted((r['opens'],r['closes']) for r in records),[(1,1)]*15)
    events=(f['remote']/'events.txt').read_text().splitlines()
    C.eq('continuity never repeats a truth open',events.count('open'),15)
    C.eq('one H5 identity operation only',events.count('identity'),1)
    C.eq('journal has exactly 15 new entries',CT.last_number(f['log'].read_bytes()),19)
    C.eq('15 durable file receipts',len(list((path/'journal').glob('*.receipt.json'))),15)
    C.eq('15 durable acknowledgements',len(list((path/'journal').glob('*.ack.json'))),15)
    C.eq('A1 authoritative entry occurs once',f['log'].read_text().count('CL286-amendment04/'+f['auth'][1]+'/A1\n'),1)


def kill_attach(C,base):
    f=setup(base,'long_step');p=start(f);path=run_path(f);launch=launch_record(path)
    until(lambda:(f['control']/'long_step_started').exists(),120,'long remote step')
    C.eq('remote has independent session/process group',launch['process_group'],launch['pid'])
    request=dict(run_id='truth_run_01',mode='truth',request='d'*32)
    args=[]
    for name,value in zip(('freeze','freeze-sha','bindings','bindings-sha'),f['auth'][:4]):args+=['--'+name,value]
    duplicate=subprocess.run([sys.executable,'-S','-B',str(TS.HERE/'tests/fixture_entry.py')]+args+
        ['--transport-op','launch','--request-json',base64.b64encode(json.dumps(request).encode()).decode()],
        env=f['env'],capture_output=True)
    (f['control']/'duplicate_start.stderr.txt').write_bytes(duplicate.stderr)
    C.eq('duplicate launch into live run is rejected',duplicate.returncode,1)
    C.eq('duplicate launch preserves original PID',TR.load(path/'launch.json')['pid'],launch['pid'])
    kill_controller(f,p,'controller killed during long remote step')
    C.true('remote survives controller kill',TR.same_process(launch))
    (f['control']/'release').write_text('finish the original step\n')
    until(lambda:(path/'journal/001_A1.receipt.json').exists(),120,'original long step completion')
    C.eq('remote finishes original step without controller',TR.load(path/'A1.actual.json')['status'],'completed')
    p=start(f,['--attach','truth_run_01']);C.eq('attach completes original process',finish(f,p),0)
    C.eq('attach does not create launch request',len(list((path/'launch_requests').iterdir())),1)
    C.eq('attach retains original PID',TR.load(path/'launch.json')['pid'],launch['pid'])
    completed(C,f,path)


def network_wait(C,base):
    f=setup(base,'long_step');p=start(f);path=run_path(f);launch=launch_record(path)
    until(lambda:(f['control']/'long_step_started').exists(),120,'long remote step')
    (f['control']/'offline').write_text('synthetic network unavailable\n')
    (f['control']/'release').write_text('finish original step\n')
    until(lambda:(path/'journal/001_A1.receipt.json').exists(),120,'unacknowledged first receipt')
    until(lambda:list(f['local'].glob('truth_run_01/connections/*/connection_failure.json')),120,'recorded short-SSH failure')
    C.true('remote waits while SSH is unavailable',TR.same_process(launch))
    C.eq('next role remains unopened without ack',(path/'A2.opened.json').exists(),False)
    C.eq('controller does not exit for transient SSH failure',p.poll(),None)
    (f['control']/'offline').unlink()
    C.eq('network reconnection completes original run',finish(f,p),0)
    C.eq('network reconnection retains launch generation',TR.load(path/'launch.json')['generation'],1)
    completed(C,f,path)


def proof_crash(C,base):
    f=setup(base,'proof_crash');p=start(f);path=run_path(f);launch_record(path)
    C.eq('controller crashes after remote ack before local proof',finish(f,p),79)
    C.true('remote acknowledgement already exists',(path/'journal/001_A1.ack.json').exists())
    C.eq('local confirmation proof was not written',(f['local']/'truth_run_01/001_A1.ack_confirmed.json').exists(),False)
    C.eq('authoritative entry committed before remote ack',CT.last_number(f['log'].read_bytes()),5)
    p=start(f,['--attach','truth_run_01']);C.eq('attach after proof crash succeeds',finish(f,p),0)
    completed(C,f,path)


def between_roles(C,base):
    f=setup(base,'between_roles');p=start(f);path=run_path(f);launch=launch_record(path)
    C.eq('remote exit between roles stops controller',finish(f,p),1)
    C.true('dead incomplete run writes local stop report',(f['local']/'truth_run_01/CONTROLLER_STOP_REPORT.md').is_file())
    C.eq('next role was not opened',(path/'A2.opened.json').exists(),False)
    before={name:TR.digest(path/name) for name in ('A1.actual.json','A1.result.json','journal/001_A1.receipt.json','journal/001_A1.ack.json')}
    p=start(f,['--attach','truth_run_01']);C.eq('attach to dead incomplete process reports stop',finish(f,p),1)
    C.eq('attach to dead process never starts one',TR.load(path/'launch.json')['generation'],1)
    until(lambda:not TR.same_process(launch) and not TR.group_present(launch),30,'prior process/group gone')
    p=start(f,['--continue','truth_run_01']);C.eq('reviewed synthetic continuation succeeds',finish(f,p),0)
    C.eq('continue starts exactly one new generation',TR.load(path/'launch.json')['generation'],2)
    C.eq('completed role payload/receipt/ack bytes preserved',{n:TR.digest(path/n) for n in before},before)
    completed(C,f,path)


def interrupted_open(C,base):
    f=setup(base,'mid_open');p=start(f);path=run_path(f);launch_record(path)
    C.eq('interrupted open stops first run',finish(f,p),1)
    C.true('opened marker retained',(path/'A1.opened.json').exists())
    C.eq('interrupted role has no actual receipt',(path/'A1.actual.json').exists(),False)
    before=(f['remote']/'events.txt').read_bytes()
    p=start(f,['--continue','truth_run_01']);C.eq('continue refuses interrupted open',finish(f,p),1)
    C.eq('refusal does not touch counted accesses',(f['remote']/'events.txt').read_bytes(),before)
    C.eq('refusal does not create a new launch generation',TR.load(path/'launch.json')['generation'],1)
    C.eq('interrupted role has opened exactly once',before.decode().splitlines().count('open'),1)


def preflight_continue(C,base):
    f=setup(base,'before_h',True);p=start(f);path=run_path(f);launch=launch_record(path)
    C.eq('preflight interruption before h stops controller',finish(f,p),1)
    before={k:TR.digest(path/(k+'.json')) for k in 'abcdefg'}
    C.eq('h has no completion record',(path/'h.json').exists(),False)
    until(lambda:not TR.same_process(launch) and not TR.group_present(launch),30,'preflight process/group gone')
    p=start(f,['--continue',path.name]);C.eq('preflight continues from h',finish(f,p),0)
    C.eq('a-g are skipped byte-for-byte',{k:TR.digest(path/(k+'.json')) for k in 'abcdefg'},before)
    C.eq('preflight continuation uses same run ID',TR.load(path/'launch.json')['run_id'],path.name)
    completed(C,f,path)


def paused_training(C,base):
    f=setup(base,'paused_training',True);p=start(f);path=run_path(f);launch=launch_record(path)
    C.eq('active-training pause exits 75',finish(f,p),75)
    C.eq('training pause retained distinctly',TR.load(path/'terminal.json')['status'],'paused_training')
    before={k:TR.digest(path/(k+'.json')) for k in 'abcdefg'}
    until(lambda:not TR.same_process(launch) and not TR.group_present(launch),30,'paused process/group gone')
    (f['control']/'training_ended').write_text('synthetic finish\n')
    p=start(f,['--continue',path.name]);C.eq('continued generation ignores old paused terminal',finish(f,p),0)
    C.eq('paused continuation preserves a-g',{k:TR.digest(path/(k+'.json')) for k in 'abcdefg'},before)
    C.eq('paused terminal evidence retained',TR.load(path/'terminals/0001.json')['status'],'paused_training')
    C.eq('continued terminal generation is two',TR.load(path/'terminal.json')['generation'],2)
    completed(C,f,path)


def ack_timeout(C,base):
    f=setup(base,'ack_timeout');f['env']['CL286_TEST_SCENARIO']='long_step'
    p=start(f);path=run_path(f);launch_record(path)
    until(lambda:(f['control']/'long_step_started').exists(),120,'timeout setup')
    kill_controller(f,p,'local synthetic timeout test leaves acknowledgement deliberately absent')
    (f['control']/'release').write_text('release first role\n')
    terminal=until(lambda:TR.optional_record(path/'terminal.json'),120,'acknowledgement deadline')
    C.eq('actual role deadline exits failed',terminal['status'],'ack_timeout')
    C.true('actual deadline stop report retained','acknowledgement deadline expired' in (path/'STOP_REPORT_CL286.md').read_text())
    C.eq('actual timeout never opens next role',(path/'A2.opened.json').exists(),False)
    C.eq('actual timeout has one counted open',(f['remote']/'events.txt').read_text().splitlines().count('open'),1)


def conflicting_entry(C,base):
    from new_acceptance import linux_exclusive
    from unittest.mock import patch
    f=setup(base,'conflicting_entry');f['env']['CL286_TEST_SCENARIO']='long_step'
    p=start(f);path=run_path(f);launch_record(path)
    until(lambda:(f['control']/'long_step_started').exists(),120,'conflict setup')
    kill_controller(f,p,'synthetic journal conflict setup')
    (f['control']/'release').write_text('release first role\n')
    envelope=until(lambda:TR.optional_record(path/'journal/001_A1.receipt.json'),120,'first receipt')
    bad=dict(envelope['payload'],gets=5)
    with patch.object(CT,'exclusive_writer',linux_exclusive):CT.append_receipt(f['log'],bad,idempotent=True)
    before=CT.digest(f['log'])
    p=start(f,['--attach','truth_run_01']);C.eq('conflicting authoritative entry stops controller',finish(f,p),1)
    C.eq('conflict does not append a second entry',CT.digest(f['log']),before)
    reports=list((f['local']/'truth_run_01/controller_sessions').glob('*/CONTROLLER_STOP_REPORT.md'))
    C.true('conflict stop report states differing content',any('different authoritative content' in r.read_text() for r in reports))
    C.eq('conflict never acknowledges wrong content',(path/'journal/001_A1.ack.json').exists(),False)
    terminal=until(lambda:TR.optional_record(path/'terminal.json'),120,'deliberate conflict deadline')
    C.eq('conflicted remote retains timeout stop',terminal['status'],'ack_timeout')
    C.eq('conflict never opens next role',(path/'A2.opened.json').exists(),False)


def fullscale_disconnect(C,base):
    f=setup(base,'fullscale_disconnect',True,True);p=start(f);path=run_path(f);launch=launch_record(path)
    until(lambda:(f['control']/'h_started').exists(),7200,'full-scale rehearsal start')
    C.eq('full-scale registered windows',TR.load(f['remote']/'amendment04/config.json')['windows'],2915)
    C.eq('full-scale replaceable windows',TR.load(f['remote']/'amendment04/config.json')['replaceable'],2455)
    kill_controller(f,p,'one deliberate disconnect during full-scale synthetic rehearsal')
    C.true('full-scale rehearsal survives controller loss',TR.same_process(launch))
    p=start(f,['--attach',path.name]);C.eq('full-scale attach completes',finish(f,p,7200),0)
    C.eq('full-scale attach retains original PID',TR.load(path/'launch.json')['pid'],launch['pid'])
    C.eq('full-scale run launched only once',len(list((path/'launch_requests').iterdir())),1)
    report=completed(C,f,path);roles=report['checks']['h']['evidence']['roles']
    C.eq('full-scale A reads 2455 windows',roles['A1']['receipt']['gets'],2455)
    C.eq('full-scale B reads 2915 windows',roles['B1']['receipt']['gets'],2915)
    C.eq('full-scale C plans 2915 windows',roles['C1']['receipt']['planned_windows'],2915)
    if roles['C1']['status']=='completed':C.eq('full-scale C counts all windows',roles['C1']['receipt']['gets'],2915)
    else:
        C.eq('full-scale C retains permitted synthetic prewrite stop',roles['C1']['allowed_synthetic_prewrite_stop'],True)
        C.eq('full-scale C prewrite stop opens nothing',roles['C1']['receipt']['opens'],0)
    C.true('full-scale CL168 completion or permitted synthetic stop',roles['CL168']['status']=='completed' or roles['CL168'].get('allowed_synthetic_prewrite_stop') is True)


def main():
    root=Path(sys.argv[1]).resolve();reuse=os.environ.get('CL286_TEST_REUSE_SETUP')=='1'
    root.mkdir(parents=True,exist_ok=reuse)
    if reuse and (root/'results.json').exists():
        shutil.copyfile(root/'results.json',root/('results.before-reuse.'+str(time.time_ns())+'.json'))
    if os.getpriority(os.PRIO_PROCESS,0)<19:os.nice(19-os.getpriority(os.PRIO_PROCESS,0))
    C=Checks();errors=[]
    cases=sys.argv[2:] or ['kill_attach','network_wait','proof_crash','between_roles','interrupted_open','preflight_continue']
    for name in cases:
        first=len(C.items);os.environ['CL286_CASE']='lifecycle04 '+name
        try:
            globals()[name](C,root/name)
        except BaseException:
            errors.append(dict(case=name,error=traceback.format_exc()));print(errors[-1]['error'],flush=True)
        for row in C.items[first:]:row.setdefault('case','lifecycle04 '+name)
        result=dict(passed=not errors and all(x['ok'] for x in C.items),checks=C.items,exceptions=errors)
        (root/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(name,len(C.items),'assertions',result['passed'],flush=True)
        if errors:break
    return int(not result['passed'])


if __name__=='__main__':raise SystemExit(main())
