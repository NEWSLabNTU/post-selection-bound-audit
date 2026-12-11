"""Seven immutable fault cases; no live data; stop at the first unexpected outcome."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';ROOT=Path('/tmp/cl286_rev11_cl827_faults_s1_20261201_01')
TRACK=[Path(__file__),C/'local_fault_case.py',C/'TEST_PLAN.json']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in TRACK};save('faults.before.json',dict(at=time.time(),scripts=before));ROOT.mkdir()
cases=[];rc=0
for fault in ('disk_full','memory','rename','capacity','reduced_fail','hard_exit_raw','hard_exit_reduced'):
    (ROOT/fault).mkdir();argv=[sys.executable,'-B',str(C/'local_fault_case.py'),fault,str(ROOT)]
    save('fault_'+fault+'.argv.json',argv)
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
    with (R/('fault_'+fault+'.stdout.txt')).open('xb') as out,(R/('fault_'+fault+'.stderr.txt')).open('xb') as err:
        proc=subprocess.run(argv,stdout=out,stderr=err,env=env)
    rc=proc.returncode;cases.append(dict(fault=fault,rc=rc,path=str(ROOT/fault)))
    for name in ('FIRST_RESULT.json','PASSED.json','writer_calls.jsonl'):
        p=ROOT/fault/name
        if p.exists():
            with (R/('fault_'+fault+'.'+name)).open('xb') as f:f.write(p.read_bytes())
    print(json.dumps(cases[-1]),flush=True)
    if rc:
        print((R/('fault_'+fault+'.stderr.txt')).read_text(errors='replace'),flush=True);break
after={str(p):sha(p) for p in TRACK};save('faults.after.json',dict(at=time.time(),scripts=after,unchanged=before==after,cases=cases));assert before==after
raise SystemExit(rc)
