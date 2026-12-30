"""28J NM. Only listed PC inputs and the active skill files."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3300": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "C3301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3302": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 "C3303": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md",
  "b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"
 ],
 "C3304": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt",
  "dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"
 ],
 "C3305": [
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "C3306": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "C3307": [
  "cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md",
  "737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9"
 ],
 "C3308": [
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_HANDOFF_NM_28I.txt",
  "ff3f8be598529b3c78aca1df4f6e9ccd1f3efa13ed45cc29e2da9fd8afe1630e"
 ],
 "Core": [
  "C:/Users/12254/.codex/skills/research-core/SKILL.md",
  "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
 ],
 "Analysis": [
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md",
  "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=False)
with (W/'records/step0_j.txt').open('x',encoding='utf-8') as out:
    def eq(k,a,b):
        print(k,'observed',a,'expected',b,file=out,flush=True)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        read(d)
    pair('C3300','C3301')
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    for k in ('C27','C1800','C3302','Core','Analysis'):read(k)
    for k in (3303,3305,3307):pair('C'+str(k),'C'+str(k+1))
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('28J NM. Eleven listed files, including four pairs, plus two active skill files. No nested targets.',file=out)
print('28J NM step zero complete')
