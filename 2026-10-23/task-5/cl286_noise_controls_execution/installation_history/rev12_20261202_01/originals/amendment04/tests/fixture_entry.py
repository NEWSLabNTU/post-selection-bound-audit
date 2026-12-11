"""Actual CLI route, with only the fixture Roles and Linux test bootstrap substituted."""
import test_support
import os
import time
from pathlib import Path
import sys

freeze=Path(sys.argv[sys.argv.index('--freeze')+1])
sys.path.insert(0,str(freeze.parent/'amendment04'))
import cl286_truth as T
import cl286_preflight as P
from fixture import MemoryRoles

scenario=os.environ.get('CL286_TEST_SCENARIO','')
control=Path(os.environ['CL286_TEST_CONTROL_DIR']) if os.environ.get('CL286_TEST_CONTROL_DIR') else None
if control is not None:
    assert any(control.resolve().is_relative_to(root) for root in
               ((test_support.TASK/'amendment04_work').resolve(),Path('/tmp/cl286_amendment04_tests')))
    control.mkdir(parents=True,exist_ok=True)

class InterruptedOpenRoles(MemoryRoles):
    def search(self,seed,access,windows):
        access.acquire(*self.open_args(seed))
        os._exit(17)

class ConstructorExitRoles(MemoryRoles):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        original = self.factory
        class Die(original):
            def __init__(inner, *a, **k):
                super().__init__(*a, **k)
                os._exit(17)  # constructor opened synthetic truth, but has not returned to Access
        self.factory = Die

class ParentOpenExitRoles(MemoryRoles):
    def search(self, seed, access, windows):
        access.acquire(*self.open_args(seed))
        (control/'opened_child').write_text(str(os.getpid()))
        time.sleep(.7)
        os._exit(17)

def fixture_worker(auth,create_roles,role,seed,epsilon,directory):
    if scenario == 'parent_after_marker' and role == 'A1':
        import multiprocessing
        ctx = multiprocessing.get_context('spawn')
        receive, send = ctx.Pipe(duplex=False)
        child = ctx.Process(target=T.run_role,args=(send,auth,ParentOpenExitRoles,role,seed,epsilon,directory))
        child.start()
        while not (control/'opened_child').exists():time.sleep(.01)
        os._exit(78)
    if scenario=='between_roles' and role=='A2' and not (control/'crashed').exists():
        (control/'crashed').write_text('parent exits between completed A1 and unopened A2\n')
        os._exit(78)
    if scenario=='long_step' and role=='A1':
        (control/'long_step_started').write_text('synthetic long step\n')
        deadline=time.monotonic()+60
        while not (control/'release').exists():
            if time.monotonic()>deadline:raise RuntimeError('fixture release timed out')
            time.sleep(.01)
    result = T.child_role(auth,create_roles,role,seed,epsilon,directory)
    if scenario in ('parent_after_actual','parent_before_journal') and role == 'A1' and not (control/'crashed').exists():
        (control/'crashed').write_text(scenario)
        os._exit(78)
    return result

truth=T.run_truth_stage
preflight=P.run_preflight
def fixture_truth(auth,run,journal,**kwargs):
    return truth(auth,run,journal,create_roles=InterruptedOpenRoles if scenario=='mid_open' else ConstructorExitRoles if scenario=='constructor_exit' else MemoryRoles,
                 worker=fixture_worker,**kwargs)
def fixture_preflight(auth,run_id,**kwargs):
    kwargs.setdefault('destination',freeze.parent/'preflight_runs'/run_id)
    return preflight(auth,run_id,create_roles=MemoryRoles,**kwargs)
T.run_truth_stage=fixture_truth
P.run_preflight=fixture_preflight
P.training_process_present=lambda cfg:False  # the fixture's bound training-end record is synthetic
original_rehearsal=P.rehearsal
def fixture_rehearsal(*args,**kwargs):
    if scenario=='paused_training' and not (control/'training_ended').exists():
        raise P.TrainingEpochPause('synthetic active training epoch exceeds 30 minutes')
    if scenario=='before_h' and not (control/'crashed').exists():
        (control/'crashed').write_text('parent exits after durable a-g, before h\n')
        os._exit(77)
    if scenario=='fullscale_disconnect':
        (control/'h_started').write_text('full-scale synthetic rehearsal started\n')
    return original_rehearsal(*args,**kwargs)
P.rehearsal=fixture_rehearsal

# Faults are installed only in the synthetic CLI entry, never in production files.
original_atomic = T.atomic_record
def fault_atomic(path, value, *args, **kwargs):
    result = original_atomic(path, value, *args, **kwargs)
    path = Path(path)
    fault = os.environ.get('CL286_TEST_CRASH_AFTER','')
    hit = (fault == 'intent' and path.name == 'identity.json' or
           fault == 'request_intent' and path.name.endswith('.request.json') or
           fault == 'request' and path.parent.name == 'launch_requests' or
           fault == 'history' and path.parent.name == 'launches' or
           fault == 'current' and path.name == 'launch.json' or
           fault == 'heartbeat' and path.name == 'heartbeat.json' or
           fault == 'prepared' and path.name == 'prepared.json' or
           fault == 'preflight_identity' and path.name == 'preflight.identity.json' or
           fault == 'cross_checkpoint' and path.name == 'cross_1.completed.json' or
           scenario == 'worker_after_actual' and path.name == 'A1.actual.json')
    if hit and not (control/'crashed').exists():
        (control/'crashed').write_text(str(path))
        os._exit(78)
    return result
T.atomic_record = fault_atomic
original_mkdir = Path.mkdir
def fault_mkdir(path, *args, **kwargs):
    result = original_mkdir(path, *args, **kwargs)
    if os.environ.get('CL286_TEST_CRASH_AFTER') == 'directory' and path == freeze.parent/'truth_run_01' and not (control/'crashed').exists():
        (control/'crashed').write_text(str(path))
        os._exit(78)
    return result
Path.mkdir = fault_mkdir
original_late = MemoryRoles.late_checks
def before_prepared(self):
    result = original_late(self)
    if os.environ.get('CL286_TEST_CRASH_AFTER') == 'before_prepared' and not (control/'crashed').exists():
        (control/'crashed').write_text('before prepared')
        os._exit(78)
    return result
MemoryRoles.late_checks = before_prepared
original_probe = P.hdf5_probe
def probe_exit(directory):
    result = original_probe(directory)
    if scenario == 'probe_exit' and not (control/'crashed').exists():
        (control/'crashed').write_text(str(directory))
        os._exit(78)
    return result
P.hdf5_probe = probe_exit
original_cross = MemoryRoles.cross
def cross_exit(self, seed, epsilon):
    with (control/'cross_calls').open('a') as stream:stream.write(str((seed,epsilon))+'\n')
    if scenario == 'cross_staging' and not (control/'crashed').exists():
        target = self.share(seed,epsilon)/'staging'
        target.mkdir();(target/'partial').write_text('unofficial synthetic partial write')
        (control/'crashed').write_text(str(target))
        os._exit(78)
    result = original_cross(self,seed,epsilon)
    if scenario in ('cross_authorized','cross_promoted') and not (control/'crashed').exists():
        if scenario == 'cross_authorized':
            (self.share(seed,epsilon)/'out').rename(self.share(seed,epsilon)/'authorized-out')
        (control/'crashed').write_text(scenario)
        os._exit(78)
    return result
if scenario.startswith('cross_'):MemoryRoles.cross = cross_exit
if scenario=='before_h' and '--continue' in sys.argv:
    def forbid_repeated_step(*args,**kwargs):
        raise AssertionError('a-g repeated during preflight continuation')
    MemoryRoles.prepare=forbid_repeated_step
    MemoryRoles.late_checks=forbid_repeated_step
    for name in ('decode_all','scoring_parity','hdf5_probe','module_identity','remote_capacity'):
        setattr(P,name,forbid_repeated_step)
original_argv=T.detached_argv
def fixture_argv(*args):
    words=original_argv(*args)
    words[2]=str(Path(__file__).resolve())
    words.insert(1,'-S')
    return words
T.detached_argv=fixture_argv
from fault_io_revision02 import install as install_revision02_io
install_revision02_io(scenario, control)
if __name__=='__main__':
    if scenario=='r02_first_launch' and '--transport-op' in sys.argv and sys.argv[sys.argv.index('--transport-op')+1]=='launch':
        from fault_io_revision02 import ProcReads
        from unittest.mock import patch
        import json
        with ProcReads({910002:dict(uid=os.getuid()+1,cmdline='denied',environ='denied')}) as reads,patch.object(os,'kill') as signals,patch.object(os,'killpg') as groups:
            rc=T.main()
            (control/'first_launch_proc.json').write_text(json.dumps(dict(reads=reads.reads,signals=signals.call_count+groups.call_count)))
        raise SystemExit(rc)
    if scenario=='paused_training' and '--continue' in sys.argv:
        time.sleep(1)  # expose the previous paused terminal before the new launch record
    raise SystemExit(T.main())
