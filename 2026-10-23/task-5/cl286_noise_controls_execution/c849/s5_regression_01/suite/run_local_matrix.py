"""Local WSL orchestration; persistent fresh cases; stop at first unexpected return."""
from pathlib import Path
import hashlib,json,os,shutil,subprocess,sys,time
C=Path(__file__).resolve().parent; B=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution');R=C/'records'
ROOT=(C/'matrix_cases')
TRACK=[Path(__file__),C/'local_matrix_case.py',C/'TEST_PLAN.json']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in TRACK};save('matrix.before.json',dict(at=time.time(),scripts=before))
ROOT.mkdir()
# Explicit scorer source directory from the fixture binding. This is code only.
source=B.parent/'cl100_f3_scorer';target=ROOT/'cross_scorer';target.mkdir()
for name in ('ego_scorer.py','reference_predictors.py'):
    with (target/name).open('xb') as f:f.write((source/name).read_bytes())
cases=[];rc=0
for version,fixture in [('rev07','old'),('rev07','distinct'),('rev08','old'),('rev08','distinct'),('rev09','old'),('rev09','distinct'),('rev10','old'),('rev10','distinct'),('rev11','old'),('rev11','distinct'),('rev12','old'),('rev12','distinct')]:
    case=version+'_'+fixture;(ROOT/case).mkdir()
    argv=[sys.executable,'-B',str(C/'local_matrix_case.py'),version,fixture,str(ROOT)]
    save('matrix_'+case+'.argv.json',argv)
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
    with (R/('matrix_'+case+'.stdout.txt')).open('xb') as out,(R/('matrix_'+case+'.stderr.txt')).open('xb') as err:
        proc=subprocess.run(argv,stdout=out,stderr=err,env=env)
    rc=proc.returncode;cases.append(dict(case=case,rc=rc,path=str(ROOT/case)))
    for name in ('FIRST_RESULT.json','PASSED.json','observations.jsonl','report.json'):
        p=ROOT/case/name
        if p.exists():
            with (R/('matrix_'+case+'.'+name)).open('xb') as f:f.write(p.read_bytes())
    print(json.dumps(cases[-1]),flush=True)
    if rc:
        print((R/('matrix_'+case+'.stderr.txt')).read_text(errors='replace'),flush=True);break
after={str(p):sha(p) for p in TRACK};save('matrix.after.json',dict(at=time.time(),scripts=after,unchanged=before==after,cases=cases))
assert before==after
raise SystemExit(rc)
