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

def fixture_worker(auth,create_roles,role,seed,epsilon,directory):
    if scenario=='between_roles' and role=='A2' and not (control/'crashed').exists():
        (control/'crashed').write_text('parent exits between completed A1 and unopened A2\n')
        os._exit(78)
    if scenario=='long_step' and role=='A1':
        (control/'long_step_started').write_text('synthetic long step\n')
        deadline=time.monotonic()+60
        while not (control/'release').exists():
            if time.monotonic()>deadline:raise RuntimeError('fixture release timed out')
            time.sleep(.01)
    return T.child_role(auth,create_roles,role,seed,epsilon,directory)

truth=T.run_truth_stage
preflight=P.run_preflight
def fixture_truth(auth,run,journal,**kwargs):
    return truth(auth,run,journal,create_roles=InterruptedOpenRoles if scenario=='mid_open' else MemoryRoles,
                 worker=fixture_worker,**kwargs)
def fixture_preflight(auth,run_id,**kwargs):
    kwargs.setdefault('destination',freeze.parent/'preflight_runs'/run_id)
    return preflight(auth,run_id,create_roles=MemoryRoles,**kwargs)
T.run_truth_stage=fixture_truth
P.run_preflight=fixture_preflight
P.training_process_present=lambda:False  # the fixture's bound training-end record is synthetic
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
if __name__=='__main__':
    if scenario=='paused_training' and '--continue' in sys.argv:
        time.sleep(1)  # expose the previous paused terminal before the new launch record
    raise SystemExit(T.main())
