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
 "6467": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/compose.txt",
  "65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7"
 ],
 "6474": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/inspect_241.sh",
  "8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b"
 ],
 "6513": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "6514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt",
  "75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3"
 ],
 "6573": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/records/basis_pc.txt",
  "ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21"
 ],
 "6576": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
  "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
 ],
 "6577": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt",
  "ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc"
 ],
 "6581": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/dispatch_r3.ps1",
  "88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8"
 ],
 "6582": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/issuer_r3.py",
  "05a23cbfed5dd16011c433c80cf12f1e4fc651351d58e31455aebb3e00ee2efd"
 ],
 "6583": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/annex_r3Gate.txt",
  "6e2fee21c0397de937202bfde6f409589f362de24c056a79fe385ff5c855691b"
 ],
 "6584": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/records/review_r3.txt",
  "842d26daaee6f773e90911cb361021ff088972faad0d26842d03814f7fc2b1de"
 ],
 "6585": [
  "cl_mainline_coord_resume_20261226\\takeover\\ND_SW_ONCE_29O_r2.md",
  "c063aa54e8c367821309e4097d33a471cb2ead1145799b8bd13d714f6c33476b"
 ],
 "6586": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ND_SW_ONCE_29O_r2.txt",
  "3979829913416e8fa3350ba1109d3040ecf047219ebdfc3229314a27576e8456"
 ],
 "6587": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/HANDOFF_ND_BIND_R3.md",
  "8b03962da5fe43c73681740ecb73054032cf61bf61e1bc4faef387d819996322"
 ],
 "6588": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/install_ready/CLAIMS_HANDOFF_ND_BIND_R3.txt",
  "898ac4d63b67436174326f5994bf2f4fcd70df455f7393a461e0e000366bd001"
 ],
 "6612": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/HANDOFF_JOINT_O.md",
  "9a0735ca5418f250c501c47f8fb8660a6cbe20101b14b1adf940aaddb56292e0"
 ],
 "6613": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/CLAIMS_HANDOFF_JOINT_O.txt",
  "bbe0f2f2a7e522bce361a5e16a8b5ac6d5091f4a4478a912b621286faa9bd641"
 ],
 "6614": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "6615": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
  "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
 ],
 "6618": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/records/basis_pc_rc.txt",
  "acd18c8720fd1d6b3f38c0d81c24f16def3bbe79fe5b1992677cf864972c6395"
 ],
 "6624": [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_ENV_ONCE_29O_r4.md",
  "b26f6ee319734dfcc19023b23a02346df6cd9422f547c8ebbc5e8f7ed46f9330"
 ],
 "6625": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_ENV_ONCE_29O_r4.txt",
  "2dcb5cfc4abc9abcac2c90d57aa796d7bab0470f76c0f533310b776502d6afea"
 ],
 "6626": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "6633": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/meta.json",
  "08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c"
 ],
 "6634": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 "6635": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6636": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/request.txt",
  "bed200877e5c0d3c95d3e3f631e51dae24dca477ebaae976e65605205be685ee"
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

for j in [6624,6612,6585,6587,6576,6513]:pair(j)
m=json.loads(v[6633])
z=json.loads(v[6634].splitlines()[-1])
check("order",(m['host'],m['n'],m['rc'],v[6635]),('10.4.42.241',12849,0,''))
check("times",'2026-12-29T14:41'<m['start']<=m['end']<'2026-12-29T15:41',True)
check("wire",m['request_sha256'],pins['6474'][1])
check("actual",v[6636],v[6474])
check("streams",(m['stdout_sha256'],m['stderr_sha256']),(pins['6634'][1],pins['6635'][1]))
check("identity",(z['status'],z['host'],z['absent'],z['packages']),('OBSERVE_ONLY','newslab-server-241',True,166))
check("basis",pins['6573'][1] in v[6618],True)
for s in ['python_sha256','version_sha256','catalog_sha256']:
    check(s,z[s] in v[6573],True)
check('LF',z['catalog_sha256'],'e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5')
check("three",[row.split('\t')[2] in v[6613] or len(row.split('\t')[2])==64 for row in v[6626].splitlines()[1:]],[True]*3)
for cid in (6581,6467):
    fn=lambda i:[x for x in v[i].splitlines() if x.startswith('C'+str(cid)+' | ')]
    check("same citation "+str(cid),fn(6585),fn(6587))
    check("unique "+str(cid),len(fn(6585)),1)
check("install software",pins['6582'][1] in v[6581],True)
check("original record",pins['6467'][1] in v[6582],True)
check("private status",[v[k].strip().endswith('RESULT: PASS') for k in (6583,6584)],[True,True])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
