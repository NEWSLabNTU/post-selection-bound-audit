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
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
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
 "6394": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_cg_dev_29o.json",
  "78137003f9e7839fac9ec402107b015f784383c2104f0c2cb435365c4fecf0ba"
 ],
 "6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "6534": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "6627": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "6628": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "6670": [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_SOURCE_ORDER_29O.md",
  "ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988"
 ],
 "6671": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt",
  "a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8"
 ],
 "6684": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/meta.json",
  "a5361de0f9d7907692940802fdf5c654f53449ff160eb4de45c06bb154149fe3"
 ],
 "6685": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/stdout.txt",
  "cf16e57520ab99fb32857db55b2e9959331021c6540638e23b8ccb0dd2895f88"
 ],
 "6718": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "6719": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "6720": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/PLAN_LINKS.md",
  "082eb12dbba3d55c2126f163513dc8b727a6339002a3a4e61da760c9c64b41a3"
 ],
 "6721": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/CLAIMS_PLAN_LINKS.txt",
  "a6c5d7e6709f98a344a0fceefc84a5fcdc0432987a7bde7bcd42c4a193840cca"
 ],
 "6722": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/records/plan_ticket.txt",
  "9104e836c8773ebc5742fbed009750907f2b431982f3c00744a6afec097f2f8f"
 ],
 "6723": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_P12Q_29O01.md",
  "3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d"
 ],
 "6724": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_P12Q_29O01.txt",
  "64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2"
 ],
 "6725": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/late_orders29o.json",
  "ab507f9961e5961f6f7d9db706f4c1254de5202c228eb01cb2aeedf2097db443"
 ],
 "6726": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_CG_ORDER2.md",
  "f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6"
 ],
 "6727": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_CG_ORDER2.txt",
  "397fbc00ebcdf4bd73f2df23b01def639e1c15a1eee96d19794ace15f70f39e7"
 ],
 "6728": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/order2.py",
  "9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b"
 ],
 "6729": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/records/result_order.txt",
  "ac50000d4b71016bc60129c0051413444f33419fdd901a59168be287da8efc28"
 ],
 "6730": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/PORT_ORDER2.txt",
  "61cb3a52fb2c8c482d9e25db7eef3204ed8b1919466351f1048b45425d6cb77b"
 ],
 "6731": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/late_active29o.json",
  "aaa7d58db69e5d80707c3ee7de24bcf67db424854b38443b1433ca24ae7adb62"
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

for j in [6389,6392,6533,6627,6670,6718,6723,6726]:pair(j)
check('first rejection','flags: 1\nline 15: tag [C207] has no claim\nRESULT: REFUSE' in v[6721],True)
check('c207',"[C207]" in v[6720].splitlines()[14] and 'C207 | sha |' in v[6533],True)
check("original receipt",pins['6685'][1] in v[6723],True)
orders=json.loads(v[6725])
active=json.loads(v[6731])['roles']
check("actors",len(active),7)
check("orders",sum(pins['6718'][1] in e['prompt'] for e in orders.values()),4)
for k,t,status,_ in active:
    check(k,(json.loads(orders[k]['result'])['turnId'],status),(t,"inProgress"))
for j in (6728,6729,6730):check('supervisor package '+str(j),pins[str(j)][1] in v[6726],True)
check("ordered",pins['6728'][1] in v[6730],True)
check("receipt",v[6729].strip().splitlines()[-1],"RESULT: PASS")
checks=[s.split(' observed ',1)[1].split(' expected ',1) for s in v[6729].splitlines() if ' observed ' in s]
check("order conditions",(len(checks),all(x==y for x,y in checks)),(26,True))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
