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
 "C6148": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "C6149": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "C5807": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5927": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C5934": [
  "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "C5978": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "C6019": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "C6206": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/PLAN_ISSUER_N.md",
  "9c3983e0ac149398cd44275401019c34ad1fd5d4e905e7360d30144262bfe0dc"
 ],
 "C6207": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/CLAIMS_PLAN_ISSUER_N.txt",
  "6b59a03642e05917258f00d5579e6d48289084ab1eb6cc5585d973b1e493799c"
 ],
 "C6208": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/basis_joint.py",
  "07b6af1cd12b5243e49f31e6a90ec57b472a20e46680648c40add5c04a28fa3d"
 ],
 "C6209": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/step0_issuer.py",
  "d631e688223333827b73419cb60c69cb2f3cf1263e199aa3068e0122a275c900"
 ],
 "C8057": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/first_issuer_plan_n.txt",
  "f721ad8acbc5d9696e02a4fed458e001bc019d43dd59f48973e238415c0eefef"
 ],
 "C8054": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/test_issuer_n.py",
  "1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349"
 ],
 "C8053": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/review_issuer_n.py",
  "a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a"
 ],
 "C8052": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/issuer_fragment.diff",
  "427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77"
 ],
 "C8051": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/source_issuer_n.txt",
  "b5bc237daf71bd0aafa050ea5d9ec0e0b9afedf2ef02eb35735c2c39c67e5c38"
 ],
 "C7804": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/basis_joint.py",
  "07b6af1cd12b5243e49f31e6a90ec57b472a20e46680648c40add5c04a28fa3d"
 ],
 "C7856": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/step0_issuer.py",
  "d631e688223333827b73419cb60c69cb2f3cf1263e199aa3068e0122a275c900"
 ],
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7854": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "C7855": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "C7800": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C7801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "C7870": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"
 ],
 "C8055": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/PLAN_ISSUER_N.md",
  "9c3983e0ac149398cd44275401019c34ad1fd5d4e905e7360d30144262bfe0dc"
 ],
 "C8056": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/CLAIMS_PLAN_ISSUER_N.txt",
  "6b59a03642e05917258f00d5579e6d48289084ab1eb6cc5585d973b1e493799c"
 ],
 "C8190": [
  "cl_mainline_coord_resume_20261226/takeover/P06_08_P09_NEXT_29N.md",
  "e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6"
 ],
 "C8191": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_08_P09_NEXT_29N.txt",
  "b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821"
 ],
 "C8192": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/p06_next_zero_29n.py",
  "ba38d9302cc434030afa6f76dfbb34b36b98e6054650641eb2f08d4075e6dbde"
 ],
 "C8193": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/p06_next_zero_29n.txt",
  "0252bf81f81cc1443c4f614e9cf93af1877677a08b34abbe62416ded2a46cbd7"
 ],
 "C8194": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/REASON_ISSUER_N.txt",
  "44c99acf0daf137d54d74d8a25196c677b8516af1ed12cec0018e731a7e4d207"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/repair_issuer_n.txt').open('x',encoding='utf-8') as out:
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
    import ast,difflib
    me()
    order=pair('C8190','C8191')
    for k in pins:raw(k)
    eq('authority for citation and original acceptance',all(s in order[4] for s in ['第 20 至 25 行共六项','原依据、预期、程序及判据不改','立即办原尚未运行的本机出证差异合成验收']),True)
    eq('local only',order[2],'Action: none')
    eq('zero receipt',lines('C8193')[-1],'RESULT: PASS')
    for k,v in [('C5806','C7600'),('C5807','C7601'),('C5927','C7800'),('C5978','C7854'),('C6206','C8055'),('C6207','C8056'),('C6208','C7804'),('C6209','C7856')]:eq(k+' and '+v,pins[k],pins[v])
    for k,v in [('C7600','C7601'),('C6148','C6149'),('C7800','C7801'),('C7854','C7855'),('C6019','C7870')]:pair(k,v)
    for k in ('C13','C27','C1800','C4038','C5525','C5800','C5806','C6148','C6149','C5520','C5597','C5807','C5878','C5927','C5934','C5978','C6019','C6206','C6207','C6208','C6209'):
        eq(k+' in order',[x for x in order if x.startswith(k+' | ')],[k+' | sha | T5\\'+pins[k][0].replace('/','\\')+' | '+pins[k][1]])
    original,= [ast.literal_eval(n.value) for n in ast.parse(raw('C6208')).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='pins']
    eq('actual prior binding',original['C7600'],pins['C7600'])
    refused=lines('C6207')
    eq('original refusal',refused[-1],'RESULT: REFUSE')
    eq('all prior flags',[s for s in refused if s.startswith('line ')],['line '+str(i)+': tag [C7600] has no claim' for i in range(20,26)])
    old=lines('C6206')
    eq('six original references',[i for i,s in enumerate(old,1) if '[C7600]' in s],list(range(20,26)))
    eq('prior binding absent',[s for s in old if s.startswith('C7600 |')],[])
    eq('intact draft',old[-1],'```')
    new=old.copy()
    new[3],n=re.subn(r'台北 \d{4}-\d\d-\d\d \d\d:\d\d','台北 {{NOW}}',new[3])
    eq('one gate clock',n,1)
    new[-1:-1]=['C7600 | sha | T5\\'+original['C7600'][0].replace('/','\\')+' | '+original['C7600'][1]]
    eq('only one claim appended',len(new)-len(old),1)
    eq('unchanged tests, conditions and references',old[:3]+old[4:]==new[:3]+new[4:-2]+new[-1:],True)
    eq('prior static and no test output', (lines('C8051')[-1],(T/pins['C8054'][0]).with_name('records').joinpath('test_issuer_n.txt').exists(),(W/'records/test_issuer_n.txt').exists()),('RESULT: PASS',False,False))
    body=raw('C8054')
    with (W/'test_issuer_n.py').open('xb') as f:f.write(body)
    eq('test exact bytes',sha((W/'test_issuer_n.py').read_bytes()),pins['C8054'][1])
    with (W/'records/issuer_binding.diff').open('x',encoding='utf8',newline='\n') as f:
        f.writelines(difflib.unified_diff([t+'\n' for t in old],[t+'\n' for t in new],'joint_n/PLAN_ISSUER_N.md','next_n/PLAN_ISSUER_N.md',n=0))
    with (W/'PLAN_ISSUER_N.md').open('x',encoding='utf8',newline='\n') as f:f.write('\n'.join(new)+'\n')
    log('prefill',sha((W/'PLAN_ISSUER_N.md').read_bytes()))
    me()
    log('RESULT: PASS')
