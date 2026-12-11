"""Record one local basic check command; never invokes a server launcher."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
out=ROOT/'local_run'
if out.exists():raise FileExistsError('preserve local run')
out.mkdir()
argv=[sys.executable,'-B','-S','-c',
    r"import sys,runpy; sys.path.insert(0,r'C:\Users\12254\AppData\Local\Programs\Python\Python39\Lib\site-packages'); runpy.run_path('basic_checks.py',run_name='__main__')"]
started=time.time_ns()
child=subprocess.run(argv,cwd=str(ROOT),stdin=subprocess.DEVNULL,capture_output=True)
(out/'stdout.bin').write_bytes(child.stdout);(out/'stderr.bin').write_bytes(child.stderr)
record={'argv':argv,'started_ns':started,'finished_ns':time.time_ns(),'exit_code':child.returncode,
    'stdout_bytes':len(child.stdout),'stderr_bytes':len(child.stderr),
    'stdout_sha256':hashlib.sha256(child.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(child.stderr).hexdigest()}
(out/'EXIT.json').write_text(json.dumps(record,ensure_ascii=True,indent=2)+'\n',encoding='ascii')
print(json.dumps(record,ensure_ascii=True))
raise SystemExit(child.returncode)
