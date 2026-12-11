"""Record local regression and one actual-entry outer-boundary observation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).parent
OUT=ROOT/'local_evidence'

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def frozen():
    listing=json.loads((ROOT/'FILES.json').read_bytes())['files']
    actual={n:sha(ROOT/n) for n in listing}
    if actual!=listing:raise ValueError('frozen file mismatch before local work')
    return actual
def put(name,value):
    raw=value if isinstance(value,bytes) else (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('ascii')
    with (OUT/name).open('xb') as stream:stream.write(raw)

def main():
    if OUT.exists():raise FileExistsError('preserve one local test run')
    before=frozen();OUT.mkdir();start=time.time_ns()
    argv=[sys.executable,'-B','-S','-m','unittest','-v','tests_local','tests_revision','tests_launch']
    run=subprocess.run(argv,cwd=ROOT,capture_output=True)
    put('regression.stdout',run.stdout);put('regression.stderr',run.stderr)
    record={'started_ns':start,'regression_argv':argv,'regression_exit':run.returncode,
        'boundary_exit':None,'boundary_argv':None,'same_frozen_code':before==frozen()}
    if run.returncode==0:
        argv2=[sys.executable,'-B','-S',str(ROOT/'local_boundary_once.py')]
        boundary=subprocess.run(argv2,cwd=ROOT,capture_output=True)
        put('boundary.stdout',boundary.stdout);put('boundary.stderr',boundary.stderr)
        record.update(boundary_argv=argv2,boundary_exit=boundary.returncode)
    record.update(finished_ns=time.time_ns(),same_frozen_code=before==frozen(),
        implementation_before=before,implementation_after=frozen(),server_execution=False)
    put('REGRESSION.json',record)
    print(json.dumps({k:v for k,v in record.items() if not k.startswith('implementation_')},ensure_ascii=True))
    return run.returncode or (record['boundary_exit'] if record['boundary_exit'] is not None else 1)

if __name__=='__main__':raise SystemExit(main())
