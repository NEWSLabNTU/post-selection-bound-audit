"""29N C1/C2/C5 strict administrative intake and byte checks."""
from pathlib import Path
from hashlib import sha256
import sys
here=Path(__file__).resolve().parent
root=here.parents[4]
pins={
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
49: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\PLAN_08_29N.md","557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234"],
50: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_PLAN_08_29N.txt","7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
55: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\records\\check_n.txt","4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md","42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_HANDOFF_DEV08_PC_29N.txt","d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"],
64: ["cl_mainline_coord_resume_20261226\\takeover\\records\\accept_admin_primary_29n.txt","373401a74183e4aa856948ab359db56715228c16a7f4b7a6cad961730144b2a2"],
}
def eq(k,a,w):
    print(k,'observed=',a,'expected=',w,flush=True)
    if a!=w: raise SystemExit(1)
def verified(p,h):
    eq(p.name+' present',p.is_file(),True)
    b=p.read_bytes()
    eq(p.name,sha256(b).hexdigest(),h)
    return b
def read(i):
    p,h=pins[i]
    return verified(root/p,h)
def receipt(b,h):
    lines=b.decode('utf-8-sig').splitlines()
    eq('receipt last',lines[-1],'RESULT: PASS')
    eq('receipt filled SHA',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    me=Path(__file__)
    verified(me,sys.argv[1])
    for doc,ticket in [(62,63),(1,2),(49,50),(60,61),(7,26),(8,27)]:
        receipt(read(ticket),pins[doc][1])
        read(doc)
    d=read(62).decode('utf-8-sig').replace('/','\\')
    for i in (1,3,4,6,7,8,15,49,50,54,55,64):
        p,h=pins[i]
        eq('C'+str(i)+' pinned by supplemental order',('T5\\'+p+' | '+h) in d,True)
        read(i)
    read(5)
    skills=[]
    for s in read(4).decode('utf-8-sig').splitlines():
        k,h=s.split()
        if k in ('research-core','research-analysis'):
            skills.append(k)
            verified(Path.home()/'.codex'/'skills'/k/'SKILL.md',h)
    eq('07 skills',sorted(skills),['research-analysis','research-core'])
    verified(me,sys.argv[1])
    print('JOINT INTAKE PASS')
