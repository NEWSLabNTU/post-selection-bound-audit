"""PC-only 28K admission, no follow-through to material referenced in the prior report."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import sys
here=Path(__file__).resolve().parent
t5=here.parents[3]
paths={
104: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt","ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"],
103: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_TO_EXECUTION_28K.md","68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"],
102: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\CLAIMS_HANDOFF_MTR_WOMD_28J.txt","c5df0f1484b50d2a0e99bf7896eb390a15a13d66c1576284a142c452fd2898ca"],
101: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\HANDOFF_MTR_WOMD_28J.md","5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46"],
3: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
4: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
14: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
}
def eq(name,seen,want):
    print(name,'observed=',seen,'expected=',want,flush=True)
    if seen!=want: raise SystemExit(1)
def checked(p,h):
    eq(p.name+' present',p.is_file(),True)
    b=p.read_bytes()
    eq(p.name,sha256(b).hexdigest(),h)
    return b
def receipt(b,h):
    lines=b.decode('utf-8-sig').splitlines()
    eq('last',lines[-1] if lines else None,'RESULT: PASS')
    eq('issued',[x for x in lines if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
def bound(i):
    p,h=paths[i]
    return checked(t5/p,h)
if __name__=='__main__':
    print(datetime.now().astimezone().isoformat())
    checked(Path(__file__),sys.argv[1])
    for i in (104,102):
        receipt(bound(i),paths[i-1][1])
        bound(i-1)
    names=[]
    for r in bound(3).decode('utf-8-sig').splitlines():
        name,h=r.split()
        if name in ('research-core','research-analysis'):
            checked(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
            names.append(name)
    eq('release',sorted(names),['research-analysis','research-core'])
    for k in (4,14):bound(k)
    checked(Path(__file__),sys.argv[1])
    print('INTAKE K PASS')
