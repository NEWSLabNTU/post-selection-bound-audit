"""29B MTR WOMD. No links or sources named inside historical records are opened."""
from datetime import datetime
from pathlib import Path
from hashlib import sha256
import sys

here=Path(__file__).resolve().parent
t5=here.parents[3]
paths={
1: ["cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md","54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt","81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md","5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"],
5: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\HANDOFF_MTR_WOMD_28K.md","a4d061e777454972ae0fb9055aa647aad9419813b510dfb15dca77e046720299"],
6: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\CLAIMS_HANDOFF_MTR_WOMD_28K.txt","3a2f09d96da07a11a2181cf1fc801f4a97c1678499a5a514ffbc1b93c616360a"],
7: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
8: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
}

def eq(label, observed, expected):
    print(label, 'observed=',observed,'expected=',expected,flush=True)
    if observed != expected:
        raise SystemExit(1)

def checked(path,digest):
    eq(path.name+' present',path.is_file(),True)
    raw=path.read_bytes()
    eq(path.name,sha256(raw).hexdigest(),digest)
    return raw

def bound(n):
    p,h=paths[n]
    return checked(t5/p,h)

def receipt(raw,h):
    lines=raw.decode('utf-8-sig').splitlines()
    eq('last',lines[-1] if lines else None,'RESULT: PASS')
    eq('issue',[v for v in lines if v.startswith('draft sha256 after fill:')],
       ['draft sha256 after fill: '+h])

if __name__=='__main__':
    print(datetime.now().astimezone().isoformat())
    checked(Path(__file__),sys.argv[1])
    receipt(bound(2),paths[1][1])
    bound(1)
    bound(3)
    bound(4)
    receipt(bound(6),paths[5][1])
    bound(5)
    selected=[]
    for line in bound(7).decode('utf-8-sig').splitlines():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            checked(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
            selected.append(name)
    eq('release',sorted(selected),['research-analysis','research-core'])
    bound(8)
    checked(Path(__file__),sys.argv[1])
    print('INTAKE 29B PASS')
