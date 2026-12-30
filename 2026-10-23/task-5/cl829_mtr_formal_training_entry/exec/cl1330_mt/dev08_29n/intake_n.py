"""29N item 2. Only order, specified administrative documents, pinned local tools."""
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
root=here.parents[3]
refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
9: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_SCORE_29M.md","75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"],
10: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\HANDOFF_ADAPTER_29M.md","18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"],
11: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\CLAIMS_HANDOFF_ADAPTER_29M.txt","066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"],
}
def eq(key,actual,want):
    print(key,'observed=',actual,'expected=',want,flush=True)
    if actual!=want:raise SystemExit(1)
def checked(p,h):
    eq(p.name+' present',p.is_file(),True)
    b=p.read_bytes()
    eq(p.name,hashlib.sha256(b).hexdigest(),h)
    return b
def bound(i):
    name,h=refs[i]
    return checked(root/name,h)
def receipt(data,h):
    lines=data.decode('utf-8-sig').splitlines()
    eq('last',lines[-1],'RESULT: PASS')
    eq('issued',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    checked(Path(__file__),sys.argv[1])
    receipt(bound(2),refs[1][1])
    order=bound(1).decode('utf-8-sig').replace('/','\\')
    for i in [3,4,6,7,8,9,10,11]:
        p,h=refs[i]
        eq('ordered '+str(i),('T5\\'+p+' | '+h) in order,True)
        bound(i)
    receipt(bound(11),refs[10][1])
    selected=[]
    for row in bound(4).decode('utf-8-sig').splitlines():
        name,h=row.split()
        if name in ('research-core','research-analysis'):
            print('07',name)
            checked(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
            selected.append(name)
    eq('required release',sorted(selected),['research-analysis','research-core'])
    bound(5)
    checked(Path(__file__),sys.argv[1])
    print('INTAKE 29N PASS')
