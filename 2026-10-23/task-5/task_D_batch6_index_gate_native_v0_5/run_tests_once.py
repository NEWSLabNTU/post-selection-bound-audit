import json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
if (H/'TEST_PROCESS.json').exists() or (H/'tests_run').exists():raise RuntimeError('test output already exists')
start=time.time_ns()
with (H/'test.stdout').open('xb') as out,(H/'test.stderr').open('xb') as err:
    p=subprocess.run([sys.executable,'-B',str(H/'test_local.py')],cwd=H,stdin=subprocess.DEVNULL,stdout=out,stderr=err)
record={'argv':[sys.executable,'-B',str(H/'test_local.py')],'exit_code':p.returncode,'start_ns':start,'finish_ns':time.time_ns()}
with (H/'TEST_PROCESS.json').open('x') as f:json.dump(record,f,indent=2)
print(json.dumps(record))
