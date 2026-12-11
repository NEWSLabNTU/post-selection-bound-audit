"""Record this one local assembly/check run; never invokes SSH or a server entry."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
out=ROOT/'local_run_03'
if out.exists():raise FileExistsError('preserve previous local run')
out.mkdir()
commands=[
    ('syntax',[sys.executable,'-B','-S','-c',
      "from pathlib import Path; p=Path('.'); n=[x for x in p.rglob('*.py') if 'fixtures' not in x.parts]; [compile(x.read_bytes(),str(x),'exec') for x in n]; print('compiled',len(n))"]),
    ('assemble',[sys.executable,'-B','-S','finalize_v07.py','--final-freeze']),
    ('reports',[sys.executable,'-B','-S','-c',
      r"import sys,runpy; sys.path.insert(0,r'C:\Users\12254\AppData\Local\Programs\Python\Python39\Lib\site-packages'); runpy.run_path('report_checks_v07.py',run_name='__main__')"])]
records=[]
for name,argv in commands:
    started=time.time_ns()
    child=subprocess.run(argv,cwd=str(ROOT),stdin=subprocess.DEVNULL,capture_output=True)
    (out/(name+'.stdout')).write_bytes(child.stdout)
    (out/(name+'.stderr')).write_bytes(child.stderr)
    row={'step':name,'argv':argv,'started_ns':started,'finished_ns':time.time_ns(),
         'exit_code':child.returncode,'stdout_bytes':len(child.stdout),'stderr_bytes':len(child.stderr),
         'stdout_sha256':hashlib.sha256(child.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(child.stderr).hexdigest()}
    records.append(row)
    (out/'EXIT.json').write_text(json.dumps(records,ensure_ascii=True,indent=2),encoding='ascii')
    print(json.dumps(row),flush=True)
    if child.returncode:raise SystemExit(child.returncode)
