"""Amendment-02 synthetic tests. No actual research truth or journal is available to these fixtures."""
import test_support as TS
import contextlib
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import traceback
from unittest.mock import patch

from fixture import A,T,MemoryRoles,make_inputs
import cl286_controller as CT
import cl286_preflight as PF
from cl286_runtime import Access,digest,load,write_json
from cl286_constructed import Checks


class KillRoles(MemoryRoles):
    def search(self,seed,access,windows):
        access.acquire(*self.open_args(seed))
        os._exit(17)


@contextlib.contextmanager
def linux_exclusive(path):
    import fcntl
    with Path(path).open('r+b') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX)
        yield stream


def bundle(base,fault=''):
    base.mkdir()
    return make_inputs(base,fault)


def expect_failure(call,fragment):
    try:
        call()
    except Exception as exc:
        assert fragment in str(exc), str(exc)
        return str(exc)
    raise AssertionError('expected failure: '+fragment)


def preflight_cases(C,root):
    for fail in [None]+list('abcdefg'):
        case='preflight '+(fail or 'complete')
        os.environ['CL286_CASE']=case
        base=root/('preflight_'+str(fail))
        auth,cfg,binding=bundle(base)
        before={str(p.relative_to(base/'data')):digest(p) for p in (base/'data').rglob('*') if p.is_file()}
        target=base/'preflight_runs'/'fixture'
        stage={'a':(MemoryRoles,'prepare'),'b':(MemoryRoles,'late_checks'),'c':(PF,'decode_all'),
               'd':(PF,'scoring_parity'),'e':(PF,'hdf5_probe'),'f':(PF,'module_identity'),'g':(PF,'remote_capacity')}
        with contextlib.ExitStack() as stack:
            if fail:
                owner,name=stage[fail]
                stack.enter_context(patch.object(owner,name,side_effect=ValueError('injected '+fail)))
            call=lambda:PF.run_preflight(auth,'fixture',create_roles=MemoryRoles,destination=target,
                                         journal=lambda rid:dict(id=rid,fixture_ack=True,desktop_checks_passed=True,desktop_sha256='f'*64))
            if fail:
                expect_failure(call,'injected '+fail)
            else:
                call()
        report=load(target/'PREFLIGHT.json')
        C.eq(case+' no development access',[report['development_h5_opens'],report['development_gets'],report['truth_sentinel_calls']],[0,0,0])
        C.eq(case+' report result',report['passed'],fail is None)
        C.eq(case+' no truth run', (base/'truth_run_01').exists() or (base/'run').exists(),False)
        C.eq(case+' production files unchanged',{str(p.relative_to(base/'data')):digest(p) for p in (base/'data').rglob('*') if p.is_file() and 'continuation' not in p.relative_to(base/'data').parts},before)
        C.eq(case+' all stages recorded', sorted(report['checks']),list('abcdefghij'))
        C.true(case+' report retained',(target/'PREFLIGHT_REPORT_CL286.md').is_file())
        if fail is None:
            C.eq('preflight a-j executed',[report['checks'][k]['status'] for k in 'abcdefghij'],['通过']*10)
            C.eq('real toy h5 identity',report['checks']['e']['evidence']['observed'],report['checks']['e']['evidence']['expected'])
            C.eq('all seed parity windows',[v['windows'] for v in report['checks']['d']['evidence'].values()],[6]*3)
            C.eq('synthetic rehearsal A/B counted',[report['checks']['h']['evidence']['roles'][k]['receipt']['gets'] for k in ('A1','B1')],[6,7])
        for row in C.items:
            row.setdefault('case',case)


def early_cases(C,root):
    mutations={
      'U32 mismatch':lambda c,b,p:(Path(b['seeds'][A.SEEDS[0]]['u32']).write_text('item,stratum,metric,stat,value,n_windows\ncommon support (L_w >= 32): H^(n),n=32,Top-1 ADE,day-equal mean,,1\n')),
      'T1 invalid':lambda c,b,p:Path(b['seeds'][A.SEEDS[0]]['t1']).write_text('item,metric,stratum,stat,value\n'),
      'pair missing column':lambda c,b,p:Path(b['p12']).write_text(Path(b['p12']).read_text().replace('a_s,','not_a_s,')),
      'permit missing':lambda c,b,p:b.pop('cross_permitted'),
      'authority absent':lambda c,b,p:b['cross_permitted'].update(authority='absent'),
      'range length':lambda c,b,p:b['cross_permitted'].update(st=[1]),
      'range type':lambda c,b,p:b['cross_permitted'].update(st=[True,6]),
      'range reverse':lambda c,b,p:b['cross_permitted'].update(st=[7,6])}
    for i,(name,mutation) in enumerate(mutations.items()):
        case='early '+name; os.environ['CL286_CASE']=case
        auth,cfg,binding=bundle(root/('early'+str(i)))
        mutation(cfg,binding,Path(auth[-1]))
        # Rebind intentionally malformed synthetic source bytes, so failure is structural, not a stale digest.
        for item in binding['files'].values():
            item['sha256']=digest(item['path'])
        for seed in A.SEEDS:
            for field in cfg['input_sha256'][seed]:
                cfg['input_sha256'][seed][field]=digest(binding['seeds'][seed][field])
        for key in ('p12','p13','p23'):
            cfg['input_sha256'][key]=digest(binding[key])
        auth=TS.resign(auth,cfg,binding)
        calls=[]
        try:
            T.run_truth_stage(auth,Path(auth[0]).parent/'run',lambda r:calls.append(r),create_roles=MemoryRoles,
                              worker=lambda *a:(_ for _ in ()).throw(AssertionError('worker reached')))
        except Exception as exc:
            fragments={'U32 mismatch':'U32','T1 invalid':'rows for','pair missing column':'column',
                       'permit missing':'permission unresolved','authority absent':'permission unresolved',
                       'range length':'integer bounds','range type':'integer bounds','range reverse':'lower bound'}
            C.true(case+' structural diagnostic',fragments[name] in str(exc),str(exc))
        else:
            raise AssertionError(case+' passed')
        C.eq(case+' zero journal/worker/opens',calls,[])
        C.eq(case+' zero factory calls',(Path(auth[0]).parent/'events.txt').exists(),False)
        C.true(case+' stop recorded',(Path(auth[0]).parent/'run/STOP_REPORT_CL286.md').exists())
        for row in C.items:row.setdefault('case',case)


def preflight_input_failures(C,root):
    """Faults at the actual validator inputs, in addition to stage-exception reporting tests."""
    import numpy as np
    for key in 'abcdefg':
        case='preflight input '+key;os.environ['CL286_CASE']=case
        base=root/('input_'+key);auth,cfg,binding=bundle(base)
        MemoryRoles(cfg,binding)
        from cl131 import ledger,scoring
        if key=='a':
            corrupt=next((base/'data').rglob('*.npz'))
            with corrupt.open('ab') as stream:stream.write(b'controlled fixture corruption')
        if key=='b':
            binding['cross_permitted']=None;auth=TS.resign(auth,cfg,binding)
        target=base/'preflight_runs'/'fixture'
        before={str(p.relative_to(base/'data')):digest(p) for p in (base/'data').rglob('*') if p.is_file()}
        original_load,original_score=ledger.load_shard,scoring.score_window
        def bad_dtype(*args):
            arrays,side=original_load(*args);arrays['traj']=arrays['traj'].astype(np.float64);return arrays,side
        def bad_score(*args):
            actions,window=original_score(*args);window=dict(window);window['J_S0_mm']+=1.;return actions,window
        actual_resolved=PF.resolved
        def wrong_module(module,path):return actual_resolved(module,str(path)+'.wrong')
        fragments=dict(a='identity mismatch',b='permission unresolved',c='prediction dtype',d='synthetic scorer J0 disagreement',
                       e='short read of first opened H5',f='resolved import differs',g='capacity/permission failed')
        with contextlib.ExitStack() as stack:
            if key=='c':stack.enter_context(patch.object(ledger,'load_shard',bad_dtype))
            if key=='d':stack.enter_context(patch.object(scoring,'score_window',bad_score))
            if key=='e':stack.enter_context(patch.object(PF.os,'pread',return_value=b''))
            if key=='f':stack.enter_context(patch.object(PF,'resolved',wrong_module))
            if key=='g':stack.enter_context(patch.object(PF.os,'access',return_value=False))
            expect_failure(lambda:PF.run_preflight(auth,'fixture',create_roles=MemoryRoles,destination=target,
                journal=lambda rid:dict(id=rid,desktop_checks_passed=True,desktop_sha256='f'*64)),fragments[key])
        record=load(target/'PREFLIGHT.json')
        C.eq(case+' exact failing stage',record['checks'][key]['status'],'失败')
        C.true(case+' validator diagnostic',fragments[key] in record['checks'][key]['error'])
        C.eq(case+' zero development accesses',[record['development_h5_opens'],record['development_gets'],record['truth_sentinel_calls']],[0,0,0])
        C.eq(case+' no production path writes',{str(p.relative_to(base/'data')):digest(p) for p in (base/'data').rglob('*') if p.is_file() and 'continuation' not in p.relative_to(base/'data').parts},before)
        C.eq(case+' no truth directory',(base/'run').exists() or (base/'truth_run_01').exists(),False)
        C.true(case+' durable failure report',(target/'PREFLIGHT_REPORT_CL286.md').is_file())
        for row in C.items:row.setdefault('case',case)


def marker_cases(C,root):
    os.environ['CL286_CASE']='hard kill marker'
    auth,cfg,binding=bundle(root/'kill')
    receipts=[]
    run=root/'kill/run'
    expect_failure(lambda:T.run_truth_stage(auth,run,lambda r:receipts.append(r) or {},create_roles=KillRoles),'读取数未知')
    C.true('hard kill durable opened marker',(run/'A1.opened.json').is_file())
    C.eq('hard kill no actual receipt',(run/'A1.actual.json').exists(),False)
    C.true('hard kill stop unknown','已打开，读取数未知' in (run/'STOP_REPORT_CL286.md').read_text())
    C.eq('hard kill counted once',[receipts[0]['opens'],receipts[0]['gets'],receipts[0]['closes']],[1,None,None])
    r=T.interrupted_receipt(run,'A2',A.SEEDS[1],None)
    C.eq('no marker means not opened',[r['opens'],r['read_state']],[0,'未打开'])
    class Partial:
        def __init__(self):
            self.f=type('Dummy',(),{'close':lambda self:None})()
            raise ValueError('partial constructor')
    r=dict(role='partial',seed='fixture',epsilon=None,planned_windows=0,opens=0,closes=0,gets=0)
    access=Access(Partial,r,[],opened_path=run/'partial.opened.json')
    expect_failure(access.acquire,'partial constructor'); access.close()
    C.eq('partial constructor marker fsynced',load(run/'partial.opened.json')['opens'],1)
    for row in C.items:row.setdefault('case','hard kill marker')


def permit_cases(C,root):
    os.environ['CL286_CASE']='permit boundaries'
    auth,cfg,binding=bundle(root/'bounds')
    roles=MemoryRoles(cfg,binding)
    src=roles.seed(A.SEEDS[0]); base=roles.share(A.SEEDS[0],A.EPS[0])
    (base/'scoring').mkdir()
    for key in ('actions','windows'):
        shutil.copyfile(src[key],base/'scoring'/(key+'.csv'))
    for label,bounds,passed in [('lower',[6,7],True),('upper',[5,6],True),('below',[7,8],False),('above',[4,5],False)]:
        binding['cross_permitted'].update({k:bounds for k in ('rho_D','st','ts')})
        if passed:
            C.eq(label+' inclusive',roles.cross_guard(src,base),dict(rho_D=6,st=6,ts=6))
        else:
            C.true(label+' rejected','pre-write stop' in expect_failure(lambda:roles.cross_guard(src,base),'pre-write stop'))
    for row in C.items:row.setdefault('case','permit boundaries')


def controller_case(C,root,name):
    os.environ['CL286_CASE']='controller '+name
    base=root/('controller_'+name); base.mkdir()
    remote=base/'remote'
    auth,cfg,binding=bundle(remote,'cross unknown' if name=='stop' else '')
    pkg=Path(auth[-1]); pkg.rename(remote/'amendment04'); pkg=remote/'amendment04'
    Path(auth[0]).rename(remote/'CODE_FREEZE_CL286_AMENDMENT_04.md')
    auth=(str(remote/'CODE_FREEZE_CL286_AMENDMENT_04.md'),auth[1],auth[2],auth[3],str(pkg))
    stub=TS.HERE/'tests/ssh_stub.py'; stub.chmod(0o755)
    cfg.update(desktop=dict(python=sys.executable,ssh=str(stub),target='fixture',free_bytes=0),launch=dict(work=str(remote),python=sys.executable))
    cfg['paths']['run']=str(remote/'truth_run_01')
    auth=TS.resign(auth,cfg,binding)
    local=base/'desktop/task'; local.mkdir(parents=True)
    shutil.copytree(pkg,local/'amendment04')
    shutil.copyfile(auth[0],local/Path(auth[0]).name)
    journal=local.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    journal.parent.mkdir(); journal.write_text('## 第 4 条（合成）\n',encoding='utf-8')
    before=digest(journal)
    (local/'REPORT_CL286.md').write_text('Synthetic report\n')
    argv=['--freeze-sha',auth[1],'--bindings-sha',auth[3],'--remote-bindings',auth[2]]
    if name=='preflight':argv.append('--preflight')
    with patch.object(CT,'__file__',str(local/'amendment04/cl286_controller.py')),patch.object(CT,'exclusive_writer',linux_exclusive):
        # Actual subprocess ssh stub + fixture CLI; no replacement of main, stream or fetch logic.
        with patch.dict(os.environ,{'CL286_TEST_SSH255':'1' if name=='success255' else '0'}):
            rc=CT.main(argv)
    evidence=next((local/'preflight_runs').iterdir()) if name=='preflight' else local/'truth_run_01'
    fetched=load(evidence/'fetched.json')['files']
    C.eq(name+' CLI exit',rc,1 if name=='stop' else 0)
    C.true(name+' stderr drained',sum(p.stat().st_size for p in (evidence/'connections').glob('*/*.stderr.txt'))>65536)
    C.eq(name+' fetched report name',list(fetched),['PREFLIGHT_REPORT_CL286.md' if name=='preflight' else 'STOP_REPORT_CL286.md' if name=='stop' else 'REPORT_CL286.md'])
    C.eq(name+' local/remote report hash',digest(evidence/next(iter(fetched))),next(iter(fetched.values())))
    if name=='preflight':
        C.eq('preflight journal unchanged',digest(journal),before)
        C.eq('preflight handshake same hash',load(evidence/'preflight_ack.json')['sha256'],before)
        C.eq('preflight no local/remote truth directory',[(p/'truth_run_01').exists() for p in (local,remote)],[False,False])
    if name=='success255':
        with patch.object(CT,'exclusive_writer',linux_exclusive):
            C.eq('repeat report append prevented',CT.append_success(local/'REPORT_CL286.md',(evidence/'REPORT_CL286.md').read_bytes()),False)
    for row in C.items:row.setdefault('case','controller '+name)


def transport_cases(C,root):
    case='transport and environment';os.environ['CL286_CASE']=case
    stub=TS.HERE/'tests/ssh_stub.py';stub.chmod(0o755)
    cfg=dict(desktop=dict(python=sys.executable,ssh=str(stub),target='fixture'))
    for field in ('python','ssh'):
        bad=copy.deepcopy(cfg);bad['desktop'][field]='/absent/'+field
        with patch.object(CT,'load',return_value=bad),patch.object(CT,'stream_command',side_effect=AssertionError('remote called')),patch.object(Path,'mkdir',side_effect=AssertionError('directory created')):
            C.true('wrong '+field+' fails before directory/remote',bool(expect_failure(lambda:CT.main(['--freeze-sha','a'*64,'--bindings-sha','b'*64,'--remote-bindings','/fixture']), 'configured')))
    evidence=root/'absent';evidence.mkdir()
    empty=root/'empty';empty.mkdir()
    C.eq('both reports missing',CT.fetch_reports(CT.desktop_environment(cfg),sys.executable,str(empty),evidence),{})
    C.eq('both missing recorded',load(evidence/'fetched.json')['absent'],['REPORT_CL286.md','STOP_REPORT_CL286.md'])
    for key in ('PYTHONPATH','CL286_TRACE'):
        with patch.dict(os.environ,{key:'fixture'}):
            C.true('test env rejected '+key, bool(expect_failure(PF.assert_clean_environment,'forbidden')))
    with patch.dict(sys.modules,{'sitecustomize':object()}):
        C.true('sitecustomize rejected',bool(expect_failure(PF.assert_clean_environment,'forbidden')))
    # A callback error still retains exit/stderr evidence and drains the stderr writer.
    err=root/'callback';err.mkdir()
    with contextlib.redirect_stderr(io.StringIO()):
        expect_failure(lambda:CT.stream_command([sys.executable,'-c',"import sys,time;sys.stderr.write('diagnostic\\n'*10000);sys.stderr.flush();print('BAD',flush=True);time.sleep(1)"],err,'run',lambda l:(_ for _ in ()).throw(ValueError('callback injected'))),'callback injected')
    C.true('callback failure retains stderr',(err/'run.stderr.txt').stat().st_size>65536)
    C.true('callback failure retains exit',bool(load(err/'run.exit.json')['callback_error']))
    import time
    watch=root/'training_timing.jsonl'
    watch.write_text(json.dumps(dict(epoch=9,batch_idx=0,end_s=time.monotonic()-1801,batch_s=1,before_batch_s=0))+'\n')
    monitor=dict(training_watch=dict(path=str(watch),end_record=str(root/'absent_end_record.json')))
    with patch.object(PF,'training_process_present',return_value=True):
        C.true('over-30-minute training epoch stops',bool(expect_failure(lambda:PF.training_epoch_check(monitor),'exceeds 30 minutes')))
        rehearsal=root/'training_guard';rehearsal.mkdir()
        C.true('training threshold stops before synthetic role',bool(expect_failure(lambda:PF.rehearsal(None,monitor,None,rehearsal,MemoryRoles),'exceeds 30 minutes')))
    for row in C.items:row.setdefault('case',case)


def main():
    root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=False)
    if os.getpriority(os.PRIO_PROCESS,0)<19:os.nice(19-os.getpriority(os.PRIO_PROCESS,0))
    for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
    C=Checks();errors=[]
    cases=sys.argv[2:] or ['preflight','early','marker','permits','transport','controller_success255','controller_preflight','controller_stop']
    for name in cases:
        try:
            if name.startswith('controller_'):
                controller_case(C,root,name.removeprefix('controller_'))
            else:
                {'preflight':preflight_cases,'preflight_inputs':preflight_input_failures,'early':early_cases,'marker':marker_cases,'permits':permit_cases,'transport':transport_cases}[name](C,root)
            print(name,len(C.items),'assertions',flush=True)
        except BaseException:
            errors.append(dict(case=name,error=traceback.format_exc()));print(errors[-1]['error'],flush=True);break
        finally:
            result=dict(passed=not errors and all(x['ok'] for x in C.items),checks=C.items,exceptions=errors)
            (root/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    return int(not result['passed'])

if __name__=='__main__':raise SystemExit(main())
