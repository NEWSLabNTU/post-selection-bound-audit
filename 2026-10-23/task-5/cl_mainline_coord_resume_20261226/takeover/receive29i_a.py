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
 "3935": [
  "cl1328_wf_origin\\admin_29b\\parent29c.sh",
  "7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96"
 ],
 "3945": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/A19_29B_TERMINAL_12763.json",
  "5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0"
 ],
 "3946": [
  "cl1328_wf_origin\\admin_29b\\review29c.py",
  "df0670e9a1d3f47cedfad9fc42e26f33fcfb4e6918c10eec5d856eab99927ec8"
 ],
 "3949": [
  "cl1328_wf_origin\\evidence_link_pc_1228\\once28\\pc_receipt.py",
  "0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"
 ],
 "3951": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\review_primary29d.txt",
  "3acad167805fe7cedfbabdac4c936b1f09e712b1a5a1ad8375f1d13660420de2"
 ],
 "4216": [
  "cl_mainline_coord_resume_20261226/takeover/A19_KEEPER_ONCE_29B_r2.md",
  "6d0fe4e66b04e7003717aabc85202f4c2d2c52a07ce1b264b21c196f46b1bb1c"
 ],
 "4217": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_A19_KEEPER_ONCE_29B_r2.txt",
  "0513b0ee460c87f4150c653a7b81f92211fa6b804a6c4b637b64a97656fd9d3a"
 ],
 "4224": [
  "cl_mainline_coord_resume_20261226/takeover/A21_KEEPER_SAME_29B.md",
  "e1293c7d57d655b171de9a622b2d99b3eb799e140b1bd232a960aef585963b8c"
 ],
 "4225": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_A21_KEEPER_SAME_29B.txt",
  "72f2f46b88d2d33fce4579b280d313161026d06adfc77d3812b23bbe5fab25ef"
 ],
 "4226": [
  "cl1328_wf_origin/admin_29b/STATUS_A21_SAME_29B.md",
  "6e0ed555e109829a07371332953581715bb5dc7c666d09c4850aa866b8804f3d"
 ],
 "4227": [
  "cl1328_wf_origin/admin_29b/CLAIMS_STATUS_A21_SAME_29B.txt",
  "0b5c93093854026f635d6d1b167dd1e234f4cff5f9e3bf2d1f57ae6864d6a518"
 ],
 "4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "4245": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "4246": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "4280": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/meta.json",
  "51fcc74dcf6ac1f21b33146c97f69ab297c0916080342a49fb32b71a5411ee45"
 ],
 "4281": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/request.txt",
  "9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441"
 ],
 "4282": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stdout.txt",
  "98bbc1478c522e03b91edd15e5e398ec42903303a87efe05f16bc9e260e9fdb8"
 ],
 "4283": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12766_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4284": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/HANDOFF_P09_READER_29I.md",
  "4d5cbf1ce605c585c2a16257f8cddb5959a05775a563f4a6cdbab42686aaeaab"
 ],
 "4285": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/CLAIMS_HANDOFF_P09_READER_29I.txt",
  "b0ac793bf0352f55afdc648fb48740a8bc54b0c6238102b6a2f7e9b6c6a708f2"
 ],
 "4286": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/HANDOFF_P09_29I.md",
  "c490a9d9c74a9d963a3a728c06f243b21a5a9dbdb94d76957e6f3f5c26e16268"
 ],
 "4287": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/CLAIMS_HANDOFF_P09_29I.txt",
  "a43940ea413327a7678becaa210038f87a2b7c4791daafaadf0757ccffbc71e3"
 ],
 "4288": [
  "cl_mainline_coord_resume_20261226\\takeover\\reg29i/registry29i.py",
  "6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722"
 ],
 "4289": [
  "cl_mainline_coord_resume_20261226\\takeover\\reg29i/PLAN.md",
  "be709b0e2a26ad2f9b4697312b3e27a145b4845473ed574f95ffe4349b6fa6a4"
 ],
 "4290": [
  "cl_mainline_coord_resume_20261226\\takeover\\reg29i/records/check.py",
  "eb7e7793d6cb8d324afbc432665208873b00c7ad06bfc315d0b843161d35541f"
 ],
 "4291": [
  "cl_mainline_coord_resume_20261226\\takeover\\reg29i/records/first.txt",
  "b8b48e9a0c205e9ea6a707900c06ee99ec0ec80c89bec1fb95c1d1d5b8961ecc"
 ],
 "4292": [
  "cl_mainline_coord_resume_20261226\\takeover\\reg29i/records/scan.txt",
  "66a32835339befa5c356970127d4561471c5c3bce779b6cda9aa1d4d483dd409"
 ],
 "4293": [
  "cl_mainline_coord_resume_20261226\\takeover\\dep29i/dep.py",
  "c42a3d7cf24db5ce412a0f36354fd1fedb05fc5740ebe28701a4182050528fe8"
 ],
 "4294": [
  "cl_mainline_coord_resume_20261226\\takeover\\dep29i/records/dep.txt",
  "4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7"
 ],
 "4295": [
  "cl_mainline_coord_resume_20261226\\takeover\\dep29i/records/scan.txt",
  "5683d78440de425b40eafe459c5ecef3a27608d926459b0276197fdfe6a01857"
 ],
 "4296": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/HANDOFF_A19_29I.md",
  "1e0d48ac511235c23646757c3152b7948e893a1955c65fdc6b20db2a8f4a7185"
 ],
 "4297": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/CLAIMS_HANDOFF_A19_29I.txt",
  "0c0c1d620987fd8b3be43cadd8263a81dbbda1463d369776a3f106cafcdc503a"
 ],
 "4298": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/send_a19_29i_once.ps1",
  "273895ec7c00035be4c23a40e2937eadde41c5322f84e856b54e2efb45704838"
 ],
 "4299": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/verify_a19_29i_local.ps1",
  "b5987dead5cf444db0ec9de6a45a22e384e84347f382e01d7f4299be3b7c6830"
 ],
 "4807": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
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

for j in [4245,4284,4286,4296,4216,4224,4226]:pair(j)
m=json.loads(v[4280])
check('n',m['n'],12766)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4230'][1])
check('logged request LF',sha(v[4281].encode()),pins['4230'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4282+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4283]),'expected 0 on success')
check('disk frame',json.loads(v[4282]),dict(code="home_parent_missing",kind="disks",origin="P06_29I_241_DISKS_118",packet=None,state="MISSING",synthetic=False,template=pins['4807'][1]))
check('code',m['rc'],0)
check('stderr',v[4283],'')
check('reader check',v[4291].strip().splitlines()[-1],'PASS positives=5 negatives=33 PC only')
check('P06 evidence limit',v[4294].strip().splitlines()[-1],'STATIC ONLY')
a=v[4298].replace('29I','29B').replace("'../a19_241_admin_read_once.sh'","'a19_241_admin_read_once.sh'").replace("'../../../../..'","'../../../..'")
check('A19 after four locations',sha(a.encode()),sha(v[3896].encode()))
for j in (3892,3895):check('pinned '+str(j),pins[str(j)][1] in a,True)
check('A21 not sent','未用' in v[4226] and '没有实发号' in v[4226],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
