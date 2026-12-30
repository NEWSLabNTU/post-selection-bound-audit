"""P06 29J. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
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
 "C4400": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C4473": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt",
  "3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b"
 ],
 "C4477": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C4490": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md",
  "271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"
 ],
 "C4493": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C4494": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C4496": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "C4530": [
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md",
  "7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09"
 ],
 "C4550": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md",
  "3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d"
 ],
 "C4557": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_29j.json",
  "b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8"
 ],
 "C4567": [
  "cl_mainline_coord_resume_20261226/takeover/records/verify_primary29j.txt",
  "96bd876c4f08105a7604a42205d2cdbd1e2265966c2ec9e9a3fd15576e65fde2"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4610": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "C4611": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/check29j.py",
  "1301ad62dc1cd87c3f8fd40ff18254a975ac5d45eadffbd712672c969cf452f4"
 ],
 "C4612": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/PLAN.txt",
  "d8fa6ed1f868ce6a514dd4375e52ea4cc0824feb9d3bfde3ad18f46fbded8a76"
 ],
 "C4613": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/PRE.txt",
  "78307352747e32a37b5bbe9f949ec7e27d6750dc9888f755fc7f24bc5f19eb8f"
 ],
 "C4614": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/first.txt",
  "15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923"
 ],
 "C4615": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/step.txt",
  "9e1084563825998d3e392fc5673cab1b3d27da3170fdd3f2a8e8eb364a4cc0a1"
 ],
 "C4616": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/desk.diff",
  "406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9"
 ],
 "C4617": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
  "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
 ],
 "C4618": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt",
  "114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20"
 ],
 "C4619": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/audit.py",
  "7de0b30512c8a6e7dfd61e6e4a19b40fad648bb7e52e207006e628d8a129bbb1"
 ],
 "C4620": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/commands.jsonl",
  "04555b7e916de8ebb38b3a82055566b838a2665ef7561f7d7b6feb7db6bb9ab1"
 ],
 "C4621": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/records/audit.txt",
  "8bd011087c2e132fe46e1c2df22597529106bca8b7f15fa6b51e4fc8596a4d3f"
 ],
 "C6000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C6001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "C6008": [
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/step0_volume.py",
  "37bf52fa0edaa8437ae20c6fef17506d2a90bdfa9ff3817e6b260ae67b1126b8"
 ],
 "C6009": [
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/records/step0_volume.txt",
  "abad154d7fca711c6fe8e46372b59b661441738d71017dcedce3e3a9c236fba2"
 ],
 "C6010": [
  "cl1332_mtr_nuplan_118/primary_29a/volume_29j/records/BOUNDARY_29J.txt",
  "3002040440ae7732f16e24501464b5bcef919eab75b1da3f9f5028108427028d"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3207": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in",
  "3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3"
 ],
 "C3208": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
  "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
 ],
 "C3209": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in",
  "9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76"
 ],
 "C3322": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
  "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
 ],
 "C4120": [
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
  "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py",
  "a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343"
 ],
 "C4816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt",
  "0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9"
 ],
 "C6011": [
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
  "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
 ],
 "C6012": [
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt",
  "4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/source_29j.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C6000','C6001')
    me()
    rows=[l.split(' | ') for l in order if re.match('^C[0-9]+ [|] ',l)]
    eq('all cited paths and hashes',len(rows),28)
    for key,kind,path,h in rows:
        eq('binding '+key,[kind,path[3:].replace('\\','/'),h],['sha',*pins[key]])
    ids=set(re.findall(r'\[(C\d+)\]','\n'.join(order[i-1] for i in (1,2,4,8,9))))
    eq('step0 prep',lines('C6009')[-1],'RESULT: PASS')
    pair('C4617','C4618')
    pair('C6011','C6012')
    # No need to open any old SSH record. Only the designated program and admin documents.
    include=ids|set('C4400 C4611 C4612 C4614 C4616 C4477 C6008 C6010 C3201 C3206 C3207 C3208 C3209 C3322 C3323 C4120 C4231 C4406 C4607 C4807 C4810 C4811 C4816 C5046 C4416 C5809'.split())
    eq('old stream excluded','C4473' in include,False)
    log('file keys',len(include),sorted(include))
    for key in sorted(include):raw(key)
    eq('scope',all(v in order[7] for v in ('本机','首步的采集器不得当其他三步使用','不动实物','真实调用另令')),True)
    eq('budget approval','旧件留存' in order[3] and '新旧不可串用' in order[3],True)
    eq('six-hour estimate evidence',lines('C4614')[-1],'PASS PC ONLY. No current measurements, role approval or execution.')
    eq('owner limits','各自请批' in order[8],True)
    eq('previous channel verified',lines('C5809')[-1],'RESULT: PASS')
    me()
    log('RESULT: PASS')
print('29J references only. No operational call.')
