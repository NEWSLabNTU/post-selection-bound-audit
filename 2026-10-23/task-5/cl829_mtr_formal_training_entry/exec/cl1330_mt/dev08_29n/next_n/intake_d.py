"""Intake, 29N section 6 (PC software only)."""
from hashlib import sha256
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
root=here.parents[4]
pins={
109: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],
110: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt","84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"],
90: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md","30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"],
91: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt","f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"],
107: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\HANDOFF_READY_08.md","6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"],
108: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\CLAIMS_HANDOFF_READY_08.txt","c34f499ee152464c37889e8450898c445cbd79c767a6680fa90a75c7ed8060ee"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md","c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt","e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\GAPS_08.tsv","bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
88: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md","4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"],
89: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\CLAIMS_HANDOFF_C125.txt","d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
62: ["cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],
63: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"],
111: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],
112: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],
113: ["cl_mainline_coord_resume_20261226\\takeover\\records\\signed_heldout_29n.json","30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"],
}
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def verified(p,h):
    eq(p.name+' file',p.is_file(),True)
    data=p.read_bytes()
    eq(p.name,sha256(data).hexdigest(),h)
    return data
def read(i):
    p,h=pins[i]
    return verified(root/p,h)
def receipt(data,h):
    l=data.decode('utf-8-sig').splitlines()
    eq('last',l[-1],'RESULT: PASS')
    eq('filled',[s for s in l if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
if __name__=='__main__':
    verified(Path(__file__),sys.argv[1])
    for n,k in ((109,110),(90,91),(107,108),(88,89),(62,63),(1,2)):
        receipt(read(k),pins[n][1])
        read(n)
    for n,items in ((109,[1,3,4,15,54,82,90,107,108,111,112,113]),(88,[75,81,82])):
        doc=read(n).decode('utf-8-sig').replace('/','\\')
        for i in items:
            p,h=pins[i]
            eq('C%d -> C%d'%(n,i),'T5\\'+p+' | '+h in doc,True)
            read(i)
    read(5)
    names=[]
    for row in read(4).decode('utf-8-sig').splitlines():
        name,h=row.split()
        if name in ('research-core','research-analysis'):
            names.append(name)
            verified(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
    eq('07 skills',sorted(names),['research-analysis','research-core'])
    verified(Path(__file__),sys.argv[1])
    print('NEXT ADMIN INTAKE PASS')
