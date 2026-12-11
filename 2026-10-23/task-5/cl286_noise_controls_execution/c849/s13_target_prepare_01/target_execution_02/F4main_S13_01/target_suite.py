"""S11 acceptance driver: local subprocesses, fixed candidate bytes and original checker."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
from linux_lifetime import bind_process
from closeout_logic import require_outcome
HERE=Path(__file__).resolve().parent
MODES=('positive','named_import','forbidden_access','helper_failure','publication','stalled_child')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):
    with p.open('x',encoding='utf8') as f:json.dump(d,f,indent=2)
def eq(label,actual,expected,rows):
    row=dict(check=label,observed=actual,expected=expected,match=actual==expected)
    rows.append(row);print(json.dumps(row),flush=True)
    if not row['match']:raise ValueError(label)
def main(assert_window):
    result={};save(HERE/'records/ENVIRONMENT.json',dict(python=sys.executable,version=sys.version,platform=sys.platform))
    for mode in MODES:
        assert_window()
        root=HERE/'cases'/mode/'F4main'
        if (root/'main_witness').exists():raise ValueError('stale witness')
        (root/'scratch_data').mkdir(exist_ok=False)
        records=HERE/'records'/mode;records.mkdir()
        pins={str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}
        save(records/'BEFORE.json',pins)
        clean_env={k:v for k,v in os.environ.items() if not k.startswith('PYTHON')}
        env=dict(clean_env,CL286_S11_CASE=str(root),CL286_S11_MODE=mode,S13_EXPECT_PARENT=str(os.getpid()),PYTHONNOUSERSITE='1',
                 PYTHONPATH=os.pathsep.join((str(HERE),str(root))),PYTHONDONTWRITEBYTECODE='1',
                 OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
        argv=[sys.executable,'-B',str(root/'amendment04/cl286_truth.py'),'--help']
        save(records/'COMMAND.json',dict(argv=argv,case_root=str(root),mode=mode,harness_pins={n:sha(HERE/n) for n in ('sitecustomize.py','f4_main_auth.py','p14_common.py','target_suite.py','linux_lifetime.py','closeout_logic.py')}))
        assert_window()
        p=subprocess.Popen(argv,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        try:owner=bind_process(p,os.getpid())
        except BaseException as exc:
            state=dict(pid=p.pid,first_error=str(exc),disposition='UNKNOWN',signal_sent=False)
            try:
                out,err=p.communicate(timeout=5)
                state.update(direct_parent_rc=p.returncode,disposition='direct process exited')
                (records/'stdout.txt').write_bytes(out)
                (records/'stderr.txt').write_bytes(err)
            except BaseException as cleanup:
                state['secondary_error']=str(cleanup)
            try:save(records/'OWNER_BIND_ERROR.json',state)
            except BaseException as evidence:print('S13_BIND_ERROR',state,str(evidence),file=sys.stderr,flush=True)
            raise
        try:out,err=p.communicate(timeout=45)
        except subprocess.TimeoutExpired as first:
            # Unexpected timeout is a stop. The helper's owned-child cleanup precedes this bound.
            # Preserve first timeout before cleanup can itself fail.
            secondary_errors=[]
            def retain(action):
                try:action()
                except BaseException as exc:secondary_errors.append(dict(type=type(exc).__name__,error=str(exc)))
            try:
                retain(lambda:(records/'timeout_first.stdout.txt').write_bytes(first.output or b''))
                retain(lambda:(records/'timeout_first.stderr.txt').write_bytes(first.stderr or b''))
                retain(lambda:save(records/'UNEXPECTED_TIMEOUT.json',dict(pid=p.pid,first_error=str(first),child_disposition='UNKNOWN')))
            finally:
                try:
                    owner.kill();out,err=p.communicate(timeout=5)
                    retain(lambda:(records/'stdout.txt').write_bytes(out))
                    retain(lambda:(records/'stderr.txt').write_bytes(err))
                except BaseException as exc:secondary_errors.append(dict(type=type(exc).__name__,error=str(exc)))
                status=dict(first_error=str(first),secondary_errors=secondary_errors,parent_rc=p.poll(),child_disposition='UNKNOWN; parent death signals are containment, not terminal observation')
                retain(lambda:save(records/'TIMEOUT_CLEANUP.json',status))
                print('S12_OUTER_TIMEOUT '+json.dumps(status),file=sys.stderr,flush=True)
            raise
        finally:
            try:save(records/'OUTER_OWNER.json',owner.evidence())
            finally:owner.close()
        (records/'stdout.txt').write_bytes(out);(records/'stderr.txt').write_bytes(err)
        save(records/'EXIT.json',dict(pid=p.pid,rc=p.returncode))
        rows=[];witness=root/'main_witness'
        answers=[json.loads(s.split(' ',1)[1]) for s in out.decode('utf8').splitlines() if s.startswith('MAIN_MODULE_PASS ')]
        if mode=='named_import':
            eq('named import rejected',b'S11 named import rejected' in err,True,rows)
            eq('no positive witness',answers,[],rows)
            eq('no child-start witness directory',witness.exists(),False,rows)
            eq('parent nonzero',p.returncode!=0,True,rows)
        else:
            eq('parent rc',p.returncode,0,rows)
            owned=json.loads((witness/'ownership.json').read_bytes())
            eq('owned child exited',owned['child_alive'],False,rows)
            eq('parent hook once',owned['parent_hook_activations'],1,rows)
            eq('native parent death signal',owned['parent_death_bound'],True,rows)
            trace=json.loads((witness/'child_trace.json').read_bytes())
            eq('child hook inert',trace['hook_activations'],0,rows)
            eq('child hook not armed',trace['hook_armed'],False,rows)
            eq('actual authenticated return',trace['authenticated_returns'],1,rows)
            eq('no Access at factory',trace['access'],None,rows)
            eq('planned stage reached',trace['stage'],mode,rows)
            eq('trace pid binding',trace['pid'],owned['child_pid'],rows)
            eq('trace parent binding',trace['ppid'],owned['parent_pid'],rows)
            closed=json.loads((witness/'closeout.json').read_bytes())
            eq('closeout ownership binding',closed['ownership'],owned,rows)
            eq('transport saved binding',json.loads((witness/'transport.json').read_bytes()),closed['transport'],rows)
            eq('strict outcome',require_outcome(mode,closed,(witness/'child_auth.json').exists(),trace['stage']),True,rows)
            if closed['transport']['kind']=='receipt':
                eq('native receipt saved binding',json.loads((witness/'returned_receipt.json').read_bytes()),closed['transport']['payload'],rows)
            if mode=='positive':
                eq('one positive witness',len(answers),1,rows)
                eq('child exit',owned['child_exit'],0,rows)
                eq('no timeout',owned['timed_out'],False,rows)
                sys.path.insert(0,str(root))
                import check_main
                check_main.verify(root,answers[0]);check_main.negative(root,answers[0])
                sys.path.pop(0)
            else:
                eq('no positive witness',answers,[],rows)
                eq('no successful child evidence',(witness/'child_auth.json').exists(),False,rows)
                eq('planned timeout',owned['timed_out'],mode=='stalled_child',rows)
                eq('negative child exit',owned['child_exit']!=0,True,rows)
                guards=[json.loads(line) for f in witness.glob('GUARD_*.jsonl') for line in f.read_text().splitlines()]
                if mode=='forbidden_access':
                    eq('H5 tripwire',any(any(p.endswith('.h5') for p in g['paths']) for g in guards),True,rows)
                    receipt=json.loads((witness/'returned_receipt.json').read_bytes())
                    eq('access refusal reason',receipt['error'],'PermissionError: S11 forbidden filesystem operation: open',rows)
                if mode=='helper_failure':
                    eq('caught native persistence blocked',any('A1.actual.json' in p for g in guards for p in g['paths']),True,rows)
                    receipt=json.loads((witness/'returned_receipt.json').read_bytes())
                    eq('helper failure reason',receipt['error'],'RuntimeError: S11 planned helper failure after authentication',rows)
                if mode=='publication':
                    for event in ('os.link','os.rename','open'):eq('blocked '+event,any(g['event']==event for g in guards),True,rows)
        after={str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}
        eq('immutable fixture bytes',{k:after.get(k) for k in pins},pins,rows)
        added=[k for k in after if k not in pins]
        eq('new files within witness',all(k.startswith('main_witness'+os.sep) for k in added),True,rows)
        forbidden=[k for k in added if k.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json','.tmp'))]
        eq('no forbidden published or temporary artifact',forbidden,[],rows)
        save(records/'AFTER.json',after);save(records/'CHECKS.json',rows)
        result[mode]=dict(passed=True,checks=len(rows),returncode=p.returncode,added=added)
        save(records/'RESULT.json',result[mode])
    save(HERE/'records/RESULT.json',dict(passed=True,cases=result))
if __name__=='__main__':raise SystemExit('use the authority-bound target entry')
