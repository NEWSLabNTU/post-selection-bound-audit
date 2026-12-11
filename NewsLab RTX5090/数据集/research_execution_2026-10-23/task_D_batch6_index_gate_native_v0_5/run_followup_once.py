import json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
if (H/'FOLLOWUP_PROCESS.json').exists() or (H/'tests_followup').exists():raise RuntimeError('follow-up already attempted')
start=time.time_ns()
with (H/'followup.stdout').open('xb') as out,(H/'followup.stderr').open('xb') as err:
    p=subprocess.run([sys.executable,'-B',str(H/'test_followup.py')],cwd=H,stdin=subprocess.DEVNULL,stdout=out,stderr=err)
r={'argv':[sys.executable,'-B',str(H/'test_followup.py')],'exit_code':p.returncode,'start_ns':start,'finish_ns':time.time_ns()}
with (H/'FOLLOWUP_PROCESS.json').open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
