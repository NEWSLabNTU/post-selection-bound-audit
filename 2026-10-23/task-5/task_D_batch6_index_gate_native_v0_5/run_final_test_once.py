import json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
if (H/'FINAL_TEST_PROCESS.json').exists() or (H/'tests_final').exists():raise RuntimeError('final test output already exists')
start=time.time_ns()
with (H/'final_test.stdout').open('xb') as out,(H/'final_test.stderr').open('xb') as err:
    p=subprocess.run([sys.executable,'-B',str(H/'test_final.py')],cwd=H,stdin=subprocess.DEVNULL,stdout=out,stderr=err)
r={'argv':[sys.executable,'-B',str(H/'test_final.py')],'exit_code':p.returncode,'start_ns':start,'finish_ns':time.time_ns()}
with (H/'FINAL_TEST_PROCESS.json').open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
