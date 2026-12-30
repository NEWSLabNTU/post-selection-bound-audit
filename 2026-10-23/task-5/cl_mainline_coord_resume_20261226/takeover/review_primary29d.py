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
 "3805": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "3806": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "3830": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "3831": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 "3836": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "3837": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_SEPARATE_CELLS_29C.txt",
  "884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38"
 ],
 "3863": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_SHARED_TARGET_29A_ADD.md",
  "3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98"
 ],
 "3864": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_SHARED_TARGET_29A_ADD.txt",
  "6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db"
 ],
 "3869": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/admin_29b/HANDOFF_NDP_ADMIN_29B.md",
  "b3ca30e87dde49b9ca52516b6b0c5e53e3af52240f8e7fc0c6801c459e89bf59"
 ],
 "3870": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/admin_29b/CLAIMS_HANDOFF_NDP_ADMIN_29B.txt",
  "bee03b446ac887ee02a782b752a05c5f3b2122d57e942b84cd10100a6198cc34"
 ],
 "3875": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WOMD_29A_EVIDENCE.md",
  "7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
 ],
 "3876": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WOMD_29A_EVIDENCE.txt",
  "df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791"
 ],
 "3877": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "3878": [
  "cl1329_keyan11/primary_29a/shared/records/verify_shared.txt",
  "763541d8fef1f5a1627179cf468628a7122fd389b759a8a0ef14f1f77f0fc9f0"
 ],
 "3879": [
  "cl1329_keyan11/primary_29a/shared/verify_shared.py",
  "a5bb5bc1ca519beb45bfd36c2c4c00ed97add9508a07aa6785f623fbec9751f3"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3906": [
  "cl_mainline_coord_resume_20261226\\takeover\\A19_KEEPER_ONCE_29B_r2.md",
  "6d0fe4e66b04e7003717aabc85202f4c2d2c52a07ce1b264b21c196f46b1bb1c"
 ],
 "3907": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_A19_KEEPER_ONCE_29B_r2.txt",
  "0513b0ee460c87f4150c653a7b81f92211fa6b804a6c4b637b64a97656fd9d3a"
 ],
 "3912": [
  "cl1331_wf_nuplan_142/primary_29a/HANDOFF_P09_29A.md",
  "9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d"
 ],
 "3913": [
  "cl1331_wf_nuplan_142/primary_29a/CLAIMS_HANDOFF_P09_29A.txt",
  "84f52ecdb7efc51ea78e63100b828c0d605d3782ccb68f1540e1f8f369263445"
 ],
 "3914": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ],
 "3915": [
  "cl1329_keyan11/primary_29a/shared/CLAIMS_HANDOFF_SHARED_29A.txt",
  "b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4"
 ],
 "3920": [
  "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
  "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
 ],
 "3921": [
  "cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt",
  "4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d"
 ],
 "3926": [
  "cl1331_wf_nuplan_142\\primary_29a\\records\\exercise29.txt",
  "a6630f5b9b66fe361361c659be5ce6f29dfbdab5e4651877da532a905d2255df"
 ],
 "3927": [
  "cl1331_wf_nuplan_142\\primary_29a\\records\\scale29.txt",
  "7b36921058f94ce365801f0501a96500f7bf7503b1cd5e72b2eb59e967db4621"
 ],
 "3928": [
  "cl1332_mtr_nuplan_118\\primary_29a\\records\\accept29.txt",
  "619a73267cc2897cb373e5244813d783f8a49ed5ef40279e852eb3c0f31f4b46"
 ],
 "3929": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_FOLLOW_ON_29D.md",
  "cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8"
 ],
 "3930": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_FOLLOW_ON_29D.txt",
  "995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35"
 ],
 "3931": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/HANDOFF_29B.md",
  "6bd8547e7f7df0ad2916138d7aa23e8955895c2160f52b79ef0bf4492fe264af"
 ],
 "3932": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/CLAIMS_HANDOFF_29B.txt",
  "13c09b7a3b347ae0c1c85248d5ec26a5c1cef88787595af254575c9ad4e21d3c"
 ],
 "3933": [
  "cl1328_wf_origin/admin_29b/HANDOFF_WF_29B.md",
  "3f353562082932df26e4d97c30033b81d4f87eb659f3ba9c70d1831a83299c9d"
 ],
 "3934": [
  "cl1328_wf_origin/admin_29b/CLAIMS_HANDOFF_WF_29B.txt",
  "19f85662d3d49c17aeb27fcdaf683cefe6975cdcdb90150853525f77e05aea0c"
 ],
 "3935": [
  "cl1328_wf_origin/admin_29b/parent29c.sh",
  "7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96"
 ],
 "3936": [
  "cl1328_wf_origin/admin_29b/records/check.txt",
  "a026f6e6cd4a3541a87d3fc2d11db512e8df37bad7c2e466b745ffb445f10c53"
 ],
 "3937": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/PLAN.txt",
  "9a655d6445133ccc7168bd8c90f1009158b2d2d76712bc4b23df5790df887d76"
 ],
 "3938": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "3939": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/synthetic29.py",
  "f7bd44bf257a92a1d871953ce0dc2324dd0e19d10e9a38762bcb02b24997efee"
 ],
 "3940": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/records/synthetic29.txt",
  "3581e30f6f44fb8863fbddc95973194844fb4e06d9640c41221d9b4b1934f6ed"
 ],
 "3941": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/records/scan29.txt",
  "d551274d3176b468c7fd34a080495e8b707a2e180afd64581a00350f4600fac0"
 ],
 "3942": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/records/pins.txt",
  "34c01929b069c73b22fc94e91a95afea976651df864fad6cb7794ecbf2467ebe"
 ],
 "3943": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/REPORT_A19_29B_r2.md",
  "78456fdb3d750807fde5e460b3a40d82a28e5673fb081117157c219cadba550f"
 ],
 "3944": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/CLAIMS_REPORT_A19_29B_r2.txt",
  "95a547c175a52703a015fe149b68985796d684064ce6eda9f9ad2ea2d066e26e"
 ],
 "3945": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/A19_29B_TERMINAL_12763.json",
  "5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0"
 ],
 "3946": [
  "cl1328_wf_origin\\admin_29b\\review29c.py",
  "df0670e9a1d3f47cedfad9fc42e26f33fcfb4e6918c10eec5d856eab99927ec8"
 ],
 "3947": [
  "cl1328_wf_origin\\admin_29b\\PLAN_CHECK29.txt",
  "40a4e8b00792ef66c77d3db095e6c1521e0d7b9355fc9487d14a219745533c72"
 ],
 "3948": [
  "cl1328_wf_origin\\admin_29b\\records\\outer_check.txt",
  "7bc95337936205e8249382df9e1700954bc8fde3a4f3bd96aa728993a9e32e2c"
 ],
 "3949": [
  "cl1328_wf_origin\\evidence_link_pc_1228\\once28\\pc_receipt.py",
  "0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"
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

for j in [3805,3830,3836,3863,3869,3875,3906,3912,3914,3920,3929,3931,3933,3943]:pair(j)
check('rendered P12',sha((script.parent/'P12_WOMD_29A_APPROVAL.pdf').read_bytes()),'dd08256ee91550164b3c7654e46da6191974b91463112f6e9b1a4d49e0d8858f')
for i in [3877,3879]:check('P12 source/output '+str(i),pins[str(i)][1] in v[3878],True)
check('P12 common positives',len(re.findall('^PASS ',v[3878],re.M)),32)
check('P12 common rejects',len(re.findall('^REJECT ',v[3878],re.M)),6)
for s in ('joint groups observed 32 expected 32','during-call monitored attempts observed [] expected []','RESULT: PASS','exit observed 0 expected 0'):check(s,s in v[3878],True)
for i in [3926,3927,3936]:check('PASS '+str(i),v[i].strip().splitlines()[-1],'RESULT: PASS')
for key in ['primary','prior','forced','bilateral','restart']:check('P09 child '+key,"child exit ok/"+key+" observed (0, b'') expected (0, b'')" in v[3926],True)
check('P09 refused',v[3926].count("fresh writer refused observed ('occupied', b'') expected ('occupied', b'')"),2)
check('P09 fault','intended stop lost observed fixture dropped reply expected fixture dropped reply' in v[3926],True)
for s in ['(4817, 4817, 14451, 14)','per window per seed 1','39557899','post release rejection observed first expired expected first expired']:check('P09 '+s,s in v[3927],True)
u=v[3928].splitlines()[15:33]
check('P06 tests',[s.split()[0] for s in u],'A.preview A.home_evo A.counter A.floor A.physical B.C.D.complete B.cross B.holder B.receiver B.issuer C.independent C.spec C.script C.destination C.reselect D.no_stat D.seconds D.receipt'.split())
for s in u:
    a,b=s.split(' observed ');c,d=b.split(' expected ');check('P06 '+a,c,d)
check('P06 scope',v[3928].strip().splitlines()[-1],'PC only. No on-site query, approval, deployment or issuance.')
r=json.loads(v[3945])
check('A19',[r[s] for s in 'receipt request_matches streams_match ssh_exit stdout_empty detail administrative_result independent_handoff resend'.split()],[12763,True,True,255,True,'ssh_connect_timeout_before_session','unavailable','unverified','none'])
check('A21 custodian scripts',[pins[str(i)][1] in v[3933] for i in [3895,3935,3936,3946,3947,3948,3949]],[True]*7)
check('A21 request',pins['3935'][1] in v[3946],True)
check('A21 fixture count',sum(x.endswith(' MATCH') for x in v[3936].splitlines()),58)
s=v[3935].splitlines()
check('A21 shell lines',s[:6],['nvidia-smi --help >/dev/null || exit 71','set -eu','umask 077','ulimit -c 0',"export CUDA_VISIBLE_DEVICES=''", "exec /usr/bin/python3 -I -B -S - <<'PARENT29'"])
check('A21 tail',s[-1],'PARENT29')
tree=ast.parse('\n'.join(s[6:-1]))
calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call)]
check('A21 literal read',[ast.unparse(n) for n in calls if ast.unparse(n.func)=='os.read'],['os.read(fd, SIZE + 1)'])
check('A21 target',"NAME='CPU.parent27'" in v[3935] and 'SIZE=244' in v[3935],True)
check('A21 no write or list',[ast.unparse(n.func) for n in calls if ast.unparse(n.func) in ['open','os.listdir','os.scandir','os.write','os.remove','os.system','os.popen','socket.socket']],[])
for w in ['AutoBot','NDPNet','Wayformer']:
    check('synthetic '+w,w+'.draws_unchanged observed True expected True' in v[3940],True)
check('ratio unit tests',v[3940].strip().splitlines()[-1],'checks 25 pass')
print('Local evidence only. No data access, no live claim, no administrative request submitted here.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
