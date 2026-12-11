"""CL578 foundation check before implementation; no SSH or formal data reads."""
from pathlib import Path
import hashlib,json,sys,traceback
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl568_n_r1';R=C/'records';R.mkdir()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before=sha(__file__);save(R/'foundation.before.json',dict(script_sha256=before));checks=[];rc=1
with (R/'foundation.stdout.txt').open('x',encoding='utf-8') as out,(R/'foundation.stderr.txt').open('x',encoding='utf-8') as err:
    def check(p,h):
        observed=sha(p);row=dict(path=str(p),expected=h,observed=observed);checks.append(row);print(json.dumps(row),file=out,flush=True);assert observed==h,str(p)
    try:
        check(B.parent/'cl578_cl286_n_r2_resume/PROMPT_CL286_N_R2_RESUME.md','e1185bafa6fadf8eae312455be15c49a9b80fdfa8bc04b7e97d212806500a98c')
        review=json.loads((O/'REVIEW_IDENTITIES.json').read_bytes());assert len(review)==37
        for name,h in review.items():check(O/name,h)
        check(O/'p14_native_driver.py','b985745dbe8e7160810580076482d128f1ff0b29dae902c6e13d721668a93323')
        check(O/'approve_n_r1.py','30fe981d4615de0cb6a1dafe1166d4aa33b7176606dceaccac19e28c01b34d76')
        candidate=[]
        for line in (B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt').read_text(encoding='utf-8').splitlines():
            h,n=line.split('  ',1);p=Path(n)
            if p.is_relative_to(B/'amendment04_revision09_candidate_r1'):check(p,h);candidate.append(str(p))
        assert len(candidate)==18
        baseline={str(p):sha(p) for p in O.rglob('*') if p.is_file()};save(R/'R1_BASELINE.json',baseline)
        save(R/'FOUNDATION.json',dict(passed=True,checks=checks,review_items=len(review),candidate_items=len(candidate)));rc=0
    except BaseException:traceback.print_exc(file=err);raise
    finally:save(R/'foundation.after.json',dict(rc=rc,script_sha256=sha(__file__),unchanged=sha(__file__)==before));assert sha(__file__)==before
print(json.dumps(dict(passed=True,checks=len(checks),records=str(R))))
