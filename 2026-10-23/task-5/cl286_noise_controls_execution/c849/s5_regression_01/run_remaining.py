"""A single foreground execution, using the frozen S5 suite and fresh roots."""
from pathlib import Path
import datetime,hashlib,json,os,subprocess,sys,time
here=Path(__file__).resolve().parent
c=here/"suite"
base=Path("/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution")
if c!=base/"c849/s5_regression_01/suite" or sys.executable!="/usr/bin/python3":
    raise SystemExit("wrong task root or interpreter")
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
for f,h in load(c/"BEFORE.json")["files"].items():
    assert sha(here/f)==h,f
for f,h in load(c/"location_checks.json")["dependency_pins"].items():
    assert sha(base.parent/f)==h,f
for root in ("matrix_cases","fault_cases"):
    assert not (c/root).exists(),root
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1")
for name in load(c/"PLAN.json")["order"]:
    argv=[sys.executable,"-B",str(c/name)]
    stem=c/"records"/name
    with open(str(stem)+".out","xb") as out,open(str(stem)+".err","xb") as err:
        started=time.time()
        result=subprocess.run(argv,cwd=c,stdout=out,stderr=err)
    record=dict(argv=argv,started=started,ended=time.time(),observed=result.returncode,expected=0)
    with open(str(stem)+".result.json","x") as f:json.dump(record,f,indent=2)
    print(json.dumps(record),flush=True)
    if result.returncode:sys.exit(result.returncode)
