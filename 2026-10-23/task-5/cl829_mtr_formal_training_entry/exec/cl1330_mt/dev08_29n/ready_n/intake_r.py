"""Local administrative evidence only, 29N ready_n."""
from pathlib import Path
from hashlib import sha256
import sys
here=Path(__file__).resolve().parent
root=here.parents[4]
pins={
90: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md","30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"],
91: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt","f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"],
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md","42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"],
61: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\CLAIMS_HANDOFF_DEV08_PC_29N.txt","d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"],
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
78: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\PLAN_C125.md","aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05"],
79: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_PLAN_C125.txt","b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
83: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\records\\accept_j.txt","9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc"],
88: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md","4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"],
89: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_HANDOFF_C125.txt","d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c"],
92: ["cl_mainline_coord_resume_20261226\\takeover\\P12_FIT_AND_DEV08_ISSUER_29N.md","2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"],
}
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b: raise SystemExit(1)
def verified(p,h):
    eq(p.name+' file',p.is_file(),True)
    b=p.read_bytes()
    eq(p.name,sha256(b).hexdigest(),h)
    return b
def read(i):
    name,h=pins[i]
    return verified(root/name,h)
def receipt(b,h):
    lines=b.decode('utf-8-sig').splitlines()
    eq('last',lines[-1],'RESULT: PASS')
    eq('after fill',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    verified(Path(__file__),sys.argv[1])
    for i,k in ((90,91),(62,63),(1,2),(60,61),(88,89),(78,79)):
        receipt(read(k),pins[i][1])
        read(i)
    for doc,targets in [(90,(1,3,4,6,15,54,60,61,62,82,92)),(88,(75,78,79,81,82,83))]:
        text=read(doc).decode('utf-8-sig').replace('/','\\')
        for i in targets:
            p,h=pins[i]
            eq('C%d defines %d'%(doc,i),('T5\\'+p+' | '+h) in text,True)
            read(i)
    read(5)
    skills=[]
    for row in read(4).decode('utf-8-sig').splitlines():
        k,h=row.split()
        if k in ('research-core','research-analysis'):
            skills.append(k)
            verified(Path.home()/'.codex'/'skills'/k/'SKILL.md',h)
    eq('07 skill set',sorted(skills),['research-analysis','research-core'])
    verified(Path(__file__),sys.argv[1])
    print('READY INTAKE PASS')
