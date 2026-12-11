"""Retain CL540 P4 v2 first output and all script hashes, stop on any mismatch."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
ROOT=Path('/tmp/cl286_prelaunch_p4_v2_cl540_20261123_01');CASE=ROOT/'rev08_distinct'
TRACK=[Path(__file__),C/'prelaunch_p4_v2.py',C/'P4_V2_EXPECTATIONS.json',B/'amendment04_revision09_checks/local_matrix_case.py']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in TRACK};save('p4_v2.before.json',dict(at=time.time(),scripts=before))
ROOT.mkdir();CASE.mkdir();target=ROOT/'cross_scorer';target.mkdir()
for name in ('ego_scorer.py','reference_predictors.py'):
    with (target/name).open('xb') as f:f.write((B.parent/'cl100_f3_scorer'/name).read_bytes())
argv=[sys.executable,'-B',str(C/'prelaunch_p4_v2.py')];save('p4_v2.argv.json',argv)
env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
with (R/'p4_v2.stdout.txt').open('xb') as out,(R/'p4_v2.stderr.txt').open('xb') as err:proc=subprocess.run(argv,stdout=out,stderr=err,env=env)
for name in ('FIRST_RESULT.json','parent_states.jsonl','observations.jsonl'):
    p=CASE/name
    if p.exists():
        with (R/('p4_v2.'+name)).open('xb') as f:f.write(p.read_bytes())
after={str(p):sha(p) for p in TRACK};save('p4_v2.after.json',dict(at=time.time(),rc=proc.returncode,scripts=after,unchanged=before==after,path=str(CASE)))
print((R/'p4_v2.stdout.txt').read_text(errors='replace'),flush=True)
print((R/'p4_v2.stderr.txt').read_text(errors='replace'),flush=True)
assert before==after
raise SystemExit(proc.returncode)
