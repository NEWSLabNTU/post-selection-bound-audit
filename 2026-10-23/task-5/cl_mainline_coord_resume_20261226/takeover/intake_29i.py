from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3862": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "3892": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/a19_241_admin_read_once.sh",
  "26c8b7f397f2bef840173ef78400c6ff59045c3b7032eb759c7a43714305c775"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3896": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/send_a19_29b_once.ps1",
  "117ef1f9c125bd1c4e4b34b04fa9be47cd7a74d3527526d59fffc4175eaedbd6"
 ],
 "3945": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/A19_29B_TERMINAL_12763.json",
  "5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4047": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "4048": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "4055": [
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "4056": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4097": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29H_r2.md",
  "276aa5195df2b8f01cb6bf0f637d6532cf5af1d599e6455f7296d925d64b0b20"
 ],
 "4098": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29H_r2.txt",
  "38d696da2cc208854f9a7007d721a5a95fbaa132d54dc48090ec8d0a8c1a9be6"
 ],
 "4102": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md",
  "8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e"
 ],
 "4103": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt",
  "b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d"
 ],
 "4113": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/HANDOFF_P09_READER_EDGE_29H.md",
  "08054aaa82d4016ade347477f1b8b5372eee163c7a69a72f8c9fcad0dfa110e7"
 ],
 "4114": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/CLAIMS_HANDOFF_P09_READER_EDGE_29H.txt",
  "9d5526e874d615053775e16abbbdd789dac06598996f8a1f820b8522cd6a8d4f"
 ],
 "4146": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_LINK_29H.md",
  "31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849"
 ],
 "4147": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_LINK_29H.txt",
  "1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83"
 ],
 "4160": [
  "cl_mainline_coord_resume_20261226/takeover/P12_COMMON_LINK_29H.md",
  "cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f"
 ],
 "4161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_COMMON_LINK_29H.txt",
  "ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf"
 ],
 "4173": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/HANDOFF_P09_EDGE_29H_r2.md",
  "5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5"
 ],
 "4174": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/CLAIMS_HANDOFF_P09_EDGE_29H_r2.txt",
  "64a9c6536b89c644a918a3d71134afb6ef156f531b60c7196490ff21e05c072a"
 ],
 "4180": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/HANDOFF_LINK_29H.md",
  "ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33"
 ],
 "4181": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_HANDOFF_LINK_29H.txt",
  "cc19321f52422d26484dd4cd3fd705a3ca71901c51cfbb8320c423a44d87280f"
 ],
 "4182": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md",
  "104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"
 ],
 "4183": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt",
  "ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "4202": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/request.txt",
  "50c6dc104d474a14ab597bd3274c5e0ad127c456a20f84b10e898780fca5da57"
 ],
 "4203": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/stdout.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4204": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4205": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/jobs_primary_29h.json",
  "349a6db69532385a6f7f4e0895b19ecd3fd0a2bf05fbc2af739e394d91aba336"
 ],
 "4210": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/p12_source_29h/HANDOFF_P12_SOURCE_29H.md",
  "80f049233b3e3229879eac08142919a1f904cfa5a629d869165d923dbbb331aa"
 ],
 "4211": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/p12_source_29h/CLAIMS_HANDOFF_P12_SOURCE_29H.txt",
  "4c8e96ed4b159603281e829ecb68d9e4601f0cc94dd4bbc4fad11b2ecfbb20df"
 ],
 "4212": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/HANDOFF_AB_SIM_FIT_29H_r2.md",
  "98a8761d5b49ddfb0d8c9603d721263b35cb5803e15f917ba1d930a3dd883ce4"
 ],
 "4213": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/CLAIMS_HANDOFF_AB_SIM_FIT_29H_r2.txt",
  "9a455b5b7b5d13347009fb296bfb45363b7b9b1acf904ae5d0a23645832dc6dc"
 ],
 "4214": [
  "cl1328_wf_origin/p12_29h/fit_h/HANDOFF_WF_FIT_29H.md",
  "73d44a406f975319c387d584cd8da7c6a408b4ef7a4e960af524069e9c3ed872"
 ],
 "4215": [
  "cl1328_wf_origin/p12_29h/fit_h/CLAIMS_HANDOFF_WF_FIT_29H.txt",
  "d7302456da2939bc501d8f0eec1a9fe72bf685c3f24e38c6710b557ff8d09b81"
 ],
 "4216": [
  "cl_mainline_coord_resume_20261226/takeover/A19_KEEPER_ONCE_29B_r2.md",
  "6d0fe4e66b04e7003717aabc85202f4c2d2c52a07ce1b264b21c196f46b1bb1c"
 ],
 "4217": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_A19_KEEPER_ONCE_29B_r2.txt",
  "0513b0ee460c87f4150c653a7b81f92211fa6b804a6c4b637b64a97656fd9d3a"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4047,4055,4097,4102,4113,4146,4160,4173,4180,4182,4210,4212,4214,4216]:pair(j)
x=json.loads(v[4201])
check("session",(x["n"],x["host"],x["rc"]),(12765,"10.4.42.241",0))
for i,k in [(4202,"request"),(4203,"stdout"),(4204,"stderr")]:check(k,pins[str(i)][1],x[k+"_sha256"])
check("help only",v[4202],"nvidia-smi --help >/dev/null")
check("channels",(v[4203],v[4204]),("",""))
print("start end",x["start"],x["end"])
check("prior 241",json.loads(v[3945])["detail"],"ssh_connect_timeout_before_session")
for i in (3892,3895,3896):check("same A19 "+str(i),pins[str(i)][1] in v[4216],True)
for mode in ("A","B","AB","none"):check(mode,('before06,across,.45,30,.1,'+mode+'  "') in v[4182],True)
print("Historical call and code identification, no production authorization inferred.")
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
