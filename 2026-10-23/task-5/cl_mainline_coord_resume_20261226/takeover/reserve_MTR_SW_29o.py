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
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "6427": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/HANDOFF_ASSEMBLE_O.md",
  "dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154"
 ],
 "6428": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/CLAIMS_HANDOFF_ASSEMBLE_O.txt",
  "b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097"
 ],
 "6433": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/SOFTWARE_08.json",
  "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
 ],
 "6434": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/records/prove_o.txt",
  "e47cc33631c9c8dd41482cedae0fb014a555fe9f8651a1dda374bc6100134793"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226\\takeover\\PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6447": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_stage_o_next.txt",
  "4e0ef368655657a9ff16b9e5129464042d6b679589ae70b55f593817f2bcb6b2"
 ],
 "6500": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12844_10.4.42.241/meta.json",
  "016a28ee3f0d5bf9782796f51239e7b6dcc4a47776da7d8f19c494d683070c47"
 ],
 "6504": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12845_10.4.42.241/meta.json",
  "4fb9f590f74dae129c8ad2145777a58acdc86a4ce3179fc3dc4d362dfa734e03"
 ],
 "6509": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_20.txt",
  "67cf3bf739246da72a00f05eaa1b325a6ec3cc41588ffe5012908177f7dca01a"
 ],
 "6517": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "6518": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "6520": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/software_241.py",
  "e216f6a2bc6a0bb8f1f8c0b3df062ba4f2e593fea5ab753fbfc10a54169f14f5"
 ],
 "6521": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/records/check_contact.txt",
  "8d665a777ce08f852db2aead6b734a76a8de7dc4e823be42bdc5a1a2cedc3136"
 ],
 "6522": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/PLAN_CONTACT_08.md",
  "f611f38ac9859d809c73e92f3d114f92999ecc561835f77778018b0550f52d0a"
 ],
 "6523": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_PLAN_CONTACT_08.txt",
  "fe4e05bfe1e00c083e0eab09212f8cbb624533a3250545b6edf2fed344ea6f60"
 ],
 "6524": [
  "cl_mainline_coord_resume_20261226\\takeover\\accept_mtr_install_pc29o.py",
  "03f3311ea49177e11c170accdb18e77ced3eee2d1b2bccad72052ab4d979cc48"
 ],
 "6525": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_mtr_install_pc29o.txt",
  "4a655d6f8ceb861a6efffec4d7a22e0bdf78bbd7bdc582fc16430bc3b3358e95"
 ],
 "6530": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_mtr_install_pc29o_reason.txt",
  "8c1559f7796af2f5728c57098302d26a219e8c16b57fcbe433b6f26d1646565b"
 ],
 "6531": [
  "cl_mainline_coord_resume_20261226\\takeover\\accept_mtr_install_pc29o_r2.py",
  "ef75f6cfab3b3d4722b15404f398541e05f4e404ef1bdf6b8a5979ff99aaeb43"
 ],
 "6532": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_mtr_install_pc29o_r2.txt",
  "b7389d8b930ad0d4c2ae5d23d26b1e46a36009bb8b2fcecfa4c319b650b803d2"
 ],
 "6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "6534": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "6535": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/pack_contact.py",
  "eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034"
 ],
 "6537": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_08_SW_INSTALL_29O.txt",
  "cfe13704e362eaba5bdb9d1f7e945f1ec4d71d1d91b4c82f0c54b529f6c7ba73"
 ],
 "6538": [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_08_SW_INSTALL_29O_r2.md",
  "6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd"
 ],
 "6539": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt",
  "c3440c55e472c2abc7fb9414f4f3183bf76276ebf983583ec5bc5d703d7a543e"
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

for j in [6538,6533,6522,6427]:pair(j)
import datetime
now=datetime.datetime.now().astimezone()
check('issued',now.isoformat()[:16]>='2026-12-29T14:32' and now.isoformat()[:16]<'2026-12-29T15:15' and now.isoformat()[-6:]=='+08:00',True)
check('only code',sorted(map(int,re.findall('^C([0-9]+) [|] exec [|]',v[6538],re.M))),[3895,6517])
log=Path(pins['3895'][0]).parent/'ssh_log'
names=[q.name for q in log.iterdir() if q.is_dir()]
n=len(names)+1
check('no collision',any(x.startswith('%04d_'%n) for x in names),False)
s=json.loads(v[6518])
check('approved source',s['wire_sha256'],pins['6517'][1])
check('no business ticket',s['authorization'] is None and s['active_binding'] is None,True)
check('ready',v[6532].strip().endswith('ACCEPTED_CHECK 27'),True)
mark=Path(pins['6538'][0]).parent/'records'/'MT08SW29O01.reserved'
check('PC current',mark.exists(),False)
with mark.open('xb') as m:m.write(json.dumps(dict(key='MT08SW29O01',at=now.isoformat(),n=n,request=s['wire_sha256'],order=pins['6538'][1]),sort_keys=True).encode())
print(mark.read_text())
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
