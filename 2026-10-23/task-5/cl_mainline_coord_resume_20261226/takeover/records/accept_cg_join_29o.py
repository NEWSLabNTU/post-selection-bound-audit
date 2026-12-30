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
 "6343": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/cg_single.py",
  "7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
 ],
 "6389": [
  "cl_mainline_coord_resume_20261226\\takeover\\ASK_P09_CG_DEV_ONLY_29O_r3.md",
  "b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"
 ],
 "6390": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt",
  "ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"
 ],
 "6391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_CG_real_29o.json",
  "39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
 ],
 "6392": [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_PREP_AFTER_DECISION_29O.md",
  "bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833"
 ],
 "6393": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt",
  "9302fef8310a4ae587d66333a23638deec789142af3bd631c32f3b169b64171e"
 ],
 "6470": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py",
  "dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d"
 ],
 "6472": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/PORT_READY.md",
  "7d25bad04fd1e2730c98405872277ebcfeea556f13f7f95938ec6a832d90a1d5"
 ],
 "6473": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/launch_ready.py",
  "391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e"
 ],
 "6474": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/inspect_241.sh",
  "8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b"
 ],
 "6475": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/reader_ready.py",
  "504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"
 ],
 "6476": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/projection_ready.py",
  "fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"
 ],
 "6550": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/HANDOFF_CG_READY_O.md",
  "607be209c5925f008a3129c68496cd4aa1fc8b9349858e09751e9aae0f07cef2"
 ],
 "6551": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/CLAIMS_HANDOFF_CG_READY_O.txt",
  "36cfd2c0cd6596d6dd05f5303572ea6354fae7999e3e40560a0ca656dc8db7d4"
 ],
 "6552": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/HANDOFF_CG_JOINT_29O.md",
  "045352bb7cff2fcbd2b7068070868c2ca0ffd9a526bfd2aadccc83d99e6e68a8"
 ],
 "6553": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/CLAIMS_HANDOFF_CG_JOINT_29O.txt",
  "f1babb50f2c5a451d188c02194f7ea125d00a7910e8877f2b0a096405496a8f1"
 ],
 "6554": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py",
  "05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5"
 ],
 "6555": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/records/first.txt",
  "5a3774996d7e13efde85644dca0612bc476bb059446e9973c9d1ccc2e32930c3"
 ],
 "6556": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/records/exercise.txt",
  "7b75c2554a0fc85c86c625ecf97def7cc2c893eebe48c4b3b5d83ea9fe91eb14"
 ],
 "6557": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/records/exercise_rc.txt",
  "34287242b329b5e7e458c96011339d36a009155f0159d7a1b683ca8937314b51"
 ],
 "6573": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/records/basis_pc.txt",
  "ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21"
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

for j in [6389,6392,6550,6552]:pair(j)
check('fit version',pins['6343'][1] in v[6389],True)
check('approved','同意按此范围，核齐后逐颗执行' in v[6391],True)
check('bind inspection',pins['6474'][1] in v[6556],True)
check('new join',v[6556].strip().splitlines()[-1],'PASS NEW JOINS ONLY, 3 invented systems, 20 single-fault joins plus 2 ordinary identity refusals.')
check('one call',v[6554].count('launch.run_one('),1)
check('joint observations',v[6555].count(' observed '),87)
check('calls',v[6555].count('one source observed [True, 1, 1, 6, 6, True, True, 1, [[True, True, 6]]]'),3)
for fault in ['get','get_no_proof']:
    for fact in ['attempts observed (3, 2, True)','closed observed ([[True, False, 3]], True)','no acceptance observed False','no next slot observed False']:
        check(fault+' '+fact,(fault+' '+fact) in v[6555],True)
check('joint pass',v[6555].strip().splitlines()[-1],'RESULT: PASS')
check('station script length',len(v[6474].encode()),1829)
check('count baseline','insist(len(packages)==166)' in v[6474],True)
for target in ['181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8','e99446330f47c535aa8ac0d53f272c37d117d9d5e8b10150bac6cb1b343732f5','f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab']:
    check('reference only',target in v[6573],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
