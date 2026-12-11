"""Capture local syntax/assembly/contract check stdout, stderr and exit only."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
out=ROOT/'local_run_03'
if out.exists():raise FileExistsError('preserve evidence')
out.mkdir()
steps=[('syntax',[sys.executable,'-B','-S','-c',"from pathlib import Path; fs=list(Path('.').glob('*.py'))+list(Path('comparison').glob('*.py')); [compile(p.read_bytes(),str(p),'exec') for p in fs]; print('compiled',len(fs))"]),
       ('freeze',[sys.executable,'-B','-S','freeze_diagnostic.py','--final-freeze']),
       ('contracts',[sys.executable,'-B','-S','-c',r"import sys,runpy; sys.path.insert(0,r'C:\Users\12254\AppData\Local\Programs\Python\Python39\Lib\site-packages'); runpy.run_path('diagnostic_checks.py',run_name='__main__')"])]
records=[]
for name,argv in steps:
    t=time.time_ns();p=subprocess.run(argv,cwd=str(ROOT),stdin=subprocess.DEVNULL,capture_output=True)
    (out/(name+'.stdout')).write_bytes(p.stdout);(out/(name+'.stderr')).write_bytes(p.stderr)
    row={'step':name,'argv':argv,'started_ns':t,'finished_ns':time.time_ns(),'exit_code':p.returncode,
         'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr),
         'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest()}
    records.append(row);(out/'EXIT.json').write_text(json.dumps(records,ensure_ascii=True,indent=2),encoding='ascii')
    print(json.dumps(row),flush=True)
    if p.returncode:raise SystemExit(p.returncode)
