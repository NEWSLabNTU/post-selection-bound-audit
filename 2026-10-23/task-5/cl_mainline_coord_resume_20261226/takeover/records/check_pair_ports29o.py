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
 "6554": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py",
  "05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5"
 ],
 "6573": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/records/basis_pc.txt",
  "ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21"
 ],
 "6634": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 "6654": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/holder_o.py",
  "a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"
 ],
 "6670": [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_SOURCE_ORDER_29O.md",
  "ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988"
 ],
 "6671": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt",
  "a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8"
 ],
 "6690": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/HANDOFF_PORT_ACCESS2.md",
  "59e90265967c9699161ea97a292ee322ba28261a0a6fb94d147892fc88c84356"
 ],
 "6691": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/CLAIMS_HANDOFF_PORT_ACCESS2.txt",
  "2b8eceb59702ebca536a5b5ac4a685b2ad60c71576417266131fea645423993e"
 ],
 "6694": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/env01/HANDOFF_CGDEV29O_ENV01.md",
  "a7bbd681fa8a236324807234677c809c546c7c519d26220274ad0866282c7d4e"
 ],
 "6695": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/env01/CLAIMS_HANDOFF_CGDEV29O_ENV01.txt",
  "4eeafe877d60b6dc38c723be35449c689415268e425300d559e82c882b41add7"
 ],
 "6696": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/HANDOFF_ND_READY2.md",
  "0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412"
 ],
 "6697": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/CLAIMS_HANDOFF_ND_READY2.txt",
  "18592c6b3415e7b903266a07f1e4f3a4fd10e47548f2b00b01c38c7b077b5f66"
 ],
 "6698": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/HANDOFF_CG_READY2.md",
  "face87e796ed81040e4309bd69d49c86c99a82cce8817371f15c82af5f7658b4"
 ],
 "6699": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/CLAIMS_HANDOFF_CG_READY2.txt",
  "4e52a7c9fa42ee9c0b7dce68ca0e13d6d7dd1c9fcecd45258d6efd1494c3aa15"
 ],
 "6710": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py",
  "48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93"
 ],
 "6711": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/records/result_ready2.txt",
  "e5ccd4d7ecc9baf5887bb26a365cf4b737d2c0d26aadf35a42c037664141f8ee"
 ],
 "6712": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/access2/records/result_access2.txt",
  "9d73f09d61ddf069485f86b29fa92e72dc066ae5d1d1894480af2c5070023211"
 ],
 "6713": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt",
  "cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "6715": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/records/check2.txt",
  "fa17f11e06037313c29e9fbf5e055753456fe0dbf4064cd52841749604b895d0"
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

for j in [6389,6670,6690,6696,6698]:pair(j)
for i in [6710,6711,6712,6713,6714,6715]:
    check("bound "+str(i),pins[str(i)][1] in v[6698 if i<6714 else 6696],True)
for i in (6554,6654,6710):
    check("runtime "+str(i),pins[str(i)][1] in v[6713],True)
for i in (6711,6712,6715):check("result "+str(i),v[i].strip().splitlines()[-1],'RESULT: PASS')
for i,n in [(6711,19),(6712,10)]:
    staged=[s for s in v[i].splitlines() if " stage observed " in s]
    check("cases",len(staged),n)
    check("expected stage",all(a.split(" stage observed ")[1]==b for (a,b) in [s.split(" expected ") for s in staged]),True)
for phrase in ["ok journal calls observed 1 expected 1","ok full eleven observed True expected True","ok durable eight observed True expected True","repeat no acceptance or next slot observed False expected False"]:
    check(phrase,phrase in v[6712],True)
check("identity convention","== 5" in v[6710] and "五种身份是本版实现选择" in v[6698],True)
check("NDP tests",len([s for s in v[6715].splitlines() if re.match('^P[1-4] ',s)]),4)
check("reason","flags: 1" in v[6695] and "line 16: digest" in v[6695] and v[6695].strip().endswith("RESULT: REFUSE"),True)
catalog=json.loads(v[6634].splitlines()[-1])['catalog_sha256']
check("held catalog field",catalog in v[6694].splitlines()[15] and catalog in v[6573],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
