"""Local 29L administrative bindings. Never dereference paths in old reports."""
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
root=here.parents[3]
refs={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md","4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt","e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_aux_29l.json","6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"],
7: ["cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md","5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"],
8: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],
9: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md","bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"],
10: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],
11: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md","3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"],
12: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md","b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"],
13: ["cl1329_keyan11\\range_a04_28h\\HANDOFF_ROUTE_H.md","d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"],
14: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md","debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"],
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
    for i in [3,4,6,7,8,9,10,11,12,13,14]:
        p,h=refs[i]
        eq('ordered '+str(i),('T5\\'+p+' | '+h) in order,True)
        bound(i)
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
    print('INTAKE 29L PASS')
