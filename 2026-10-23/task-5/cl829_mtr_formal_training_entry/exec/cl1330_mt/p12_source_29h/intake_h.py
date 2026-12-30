"""Local administrative bindings. Do not resolve a link from a report."""
from pathlib import Path
import sys,hashlib,re

here=Path(__file__).resolve().parent
t5=here.parents[3]
bindings={
1: ["cl_mainline_coord_resume_20261226\\takeover\\P12_GENERATOR_SOURCE_29H.md","aa01db4d6d2b30ad134f7f5da09ed9e58d7aabbe4fbaa99990916d49015ae26a"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_GENERATOR_SOURCE_29H.txt","73664eaa86843ceee484141092519816e45d6eddad6900af499024b1c5108024"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],
5: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],
6: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt","ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8"],
7: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
8: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
}
def eq(title,seen,want):
    print(title,'observed=',seen,'expected=',want,flush=True)
    if seen!=want:raise SystemExit(1)
def checked(path,h):
    eq(path.name+' present',path.is_file(),True)
    b=path.read_bytes()
    eq(path.name,hashlib.sha256(b).hexdigest(),h)
    return b
def bound(i):
    p,h=bindings[i]
    return checked(t5/p,h)
def receipt(raw,h):
    a=raw.decode('utf-8-sig').splitlines()
    eq('last',a[-1],'RESULT: PASS')
    eq('draft',[s for s in a if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    checked(Path(__file__),sys.argv[1])
    receipt(bound(2),bindings[1][1])
    doc=bound(1)
    bound(3)
    bound(4)
    receipt(bound(6),bindings[5][1])
    former=bound(5)
    for i in (4,5,6):
        f,h=bindings[i]
        eq('dispatch names '+Path(f).name,('T5\\'+f+' | '+h) in doc.decode('utf-8-sig').replace('/','\\'),True)
    for row in bound(7).decode('utf-8-sig').splitlines():
        name,h=row.split()
        if name in ['research-core','research-analysis']:
            checked(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
    bound(8)
    print('Permitted source and paper references in former handoff, no files followed:')
    for i,row in enumerate(former.decode('utf-8-sig').splitlines(),1):
        if re.search(r'^C\d+ \| (?:sha|exec) \| .+\\first_read_pre06\\(?:[^|]*\.py|ACCEPTANCE_PLAN_[^|]*\.md) \| [a-f0-9]{64}$',row):
            print(i,row)
    checked(Path(__file__),sys.argv[1])
    print('INTAKE 29H PASS')
