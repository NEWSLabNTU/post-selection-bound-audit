"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5911": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv",
  "bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"
 ],
 "C5927": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C5949": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/HANDOFF_DEV08_PC_29N.md",
  "42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"
 ],
 "C5950": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_HANDOFF_DEV08_PC_29N.txt",
  "d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"
 ],
 "C5978": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "C6011": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/joint_n/C125_REQUEST.tsv",
  "af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"
 ],
 "C7869": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "C7870": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"
 ],
 "C7871": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/origin_zero_n.py",
  "22815be83a976c860567233ed2d6137cd38af0031603126b29bbb80c903f680f"
 ],
 "C7872": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origin_zero_n.txt",
  "7457b2a32557867e9e886a5d80aad8cd4aa18673f8c2bf6954173a37aefe557f"
 ],
 "C7801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "C7855": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7808": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "C7810": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/HANDOFF_ADAPTER_29M.md",
  "18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"
 ],
 "C7811": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_HANDOFF_ADAPTER_29M.txt",
  "066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"
 ],
 "C7837": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "C7819": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7807": [
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md",
  "41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"
 ],
 "C7857": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/step0_issuer.txt",
  "7c5a19b30af0b7f2d93897bd35b3f6f2bca4e3651e1a1ab6a0acab601763a0a8"
 ],
 "C7805": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/basis_joint.txt",
  "c56ace74947bc7acf4e1a59276fe4a3d20b7a613aa4eb63b32e5be06f1f380c8"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/index_c125_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    q=pair('C7869','C7870')
    for k,c in [('C5806','C7601'),('C5927','C7801'),('C5978','C7855'),('C5949','C5950'),('C7810','C7811')]:pair(k,c)
    refs={l.split(' | ')[0]:l.split(' | ')[1:] for l in q if re.match(r'C\d+ \| sha \|',l)}
    for k in pins:
        raw(k)
        if k in refs:eq('direct appointment '+k,refs[k],['sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
    eq('limits',all(s in q[6] for s in ('118 原岗','C6011','只报是否已经有和依据','不去现场找')),True)
    req=lines('C6011')
    eq('three request keys',[l.split('\t')[0] for l in req[1:]],['C1','C2','C5'])
    gaps={l.split('\t')[0]:l for l in lines('C5911')[1:]}
    admin={'C1':[('C5949',21,'生产发布和检查点选择规则不证明评分入口已部署或登记版本已核定'),('C7807',18,'不能把 .in.json 当正式裁定'),('C7808',20,'需要核 08 专用的入口包、登记')],
           'C2':[('C7837',28,'两账清单、账头、缓存、两种索引、输入回执'),('C5949',22,'没有把原窗摘要指认为 CL807 规范窗序'),('C7819',26,'window_ordinals'),('C7819',40,'input_window_set_sha256=ws')],
           'C5':[('C7808',18,'须从 08 同颗登记和 A1 列表独立核实'),('C7810',17,'匹配名单与组映射'),('C5949',22,'没有把全账窗数填作匹配数'),('C5949',34,'五项输入版本')]}
    for l in req[1:]:
        k,holder,request=l.split('\t')
        eq(k+' stage',gaps[k].split('\t')[1],'both')
        log('Requested',k,holder,request)
        for code,n,s in admin[k]:
            v=(T/pins[code][0]).read_text(encoding='utf-8-sig').splitlines()[n-1]
            eq(k+' '+code+' L'+str(n)+' '+s,s in v,True)
        log(k,'no complete named affirmative receipt shown by the above administrative excerpts. Not a statement of absence on any filesystem.')
    me()
    log('RESULT: PASS')
