"""Finish an already-running local synthetic fixture via attach, without changing its package."""
import test_support as TS
from datetime import datetime
import json
import os
from pathlib import Path
import sys
import lifecycle04 as L
import cl286_truth as TR

base=Path(sys.argv[1]).resolve()
assert base.is_relative_to((TS.TASK/'amendment04_work').resolve()) or base.is_relative_to(Path('/tmp/cl286_amendment04_tests'))
remote=base/'remote';local=base/'desktop/task';control=base/'control'
paths=list(remote.glob('preflight_runs/*/launch.json'));assert len(paths)==1
launch=TR.load(paths[0]);assert launch['mode']=='preflight'
freeze=remote/'CODE_FREEZE_CL286_AMENDMENT_04.md';binding=remote/'bindings.json'
env=dict(os.environ,CL286_TEST_LOCAL_TASK=str(local),CL286_TEST_SCENARIO='paused_training',CL286_TEST_CONTROL_DIR=str(control),
         CL286_TEST_NETWORK_DOWN=str(control/'offline'),CL286_TEST_SSH_LOG=str(control/'ssh_calls.txt'))
f=dict(base=base,local=local,remote=remote,control=control,env=env,controllers=[],args=['--preflight','--freeze-sha',TR.digest(freeze),
       '--bindings-sha',TR.digest(binding),'--remote-bindings',str(binding)])
p=L.start(f,['--attach',launch['run_id']]);rc=L.finish(f,p)
TR.atomic_record(control/('recovery_attach_'+str(p.pid)+'.json'),dict(at=datetime.now().astimezone().isoformat(),rc=rc,original_pid=launch['pid'],current_launch=TR.load(paths[0])))
print('local fixture attach',rc,launch['run_id'])
raise SystemExit(rc)
