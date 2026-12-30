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
 "6634": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 "6643": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
  "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
 ],
 "6652": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_HOME_OBSERVE_29O_r2.md",
  "d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"
 ],
 "6653": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt",
  "fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"
 ],
 "6654": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/holder_o.py",
  "a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"
 ],
 "6674": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_HOME2.md",
  "793eb994e725ef71f93d1b65f57120d75aeb4ca1ebbf41d937a9e686cfdf03e0"
 ],
 "6675": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_HOME2.txt",
  "7de674d4740ba5f4b10a436411aa345428a44c61eafbcae5828736ec9944ba52"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6677": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/LOAD_AND_CHARGE.txt",
  "35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986"
 ],
 "6678": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "6679": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/check_ready.txt",
  "57d4e6c9ac3446b4639766823e8cd844e0605ca7570146ef3a4a0398066ea497"
 ],
 "6680": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/PLAN_READY2.md",
  "3a2519e482558c09883c7f88dc0301b979d4ee21c476d34cd78a7ad051c97cc3"
 ],
 "6681": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/CLAIMS_PLAN_READY2.txt",
  "f0aa8fe7889eb8c1ebb3905c761f4c61ed1fce1f1b4b89c9e084146bd1791e19"
 ],
 "6684": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/meta.json",
  "a5361de0f9d7907692940802fdf5c654f53449ff160eb4de45c06bb154149fe3"
 ],
 "6685": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/stdout.txt",
  "cf16e57520ab99fb32857db55b2e9959331021c6540638e23b8ccb0dd2895f88"
 ],
 "6686": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6687": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12852_10.4.42.241/request.txt",
  "d3faa88fb93b5b14af59660bf5779e83447acedd13e6d678434cdb99a7c56352"
 ],
 "6688": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/HANDOFF_READY2.md",
  "6043648ac2f9b28a8b279b97b836729cf8b12a2ed64fb9e3097c9b2963da69e1"
 ],
 "6689": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/CLAIMS_HANDOFF_READY2.txt",
  "645d4985ca44335db4fcb25643350e55db198e49d3b140bd60f0f2f8ec8f6626"
 ],
 "6690": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/HANDOFF_PORT_ACCESS2.md",
  "59e90265967c9699161ea97a292ee322ba28261a0a6fb94d147892fc88c84356"
 ],
 "6691": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/joint_o/access2/CLAIMS_HANDOFF_PORT_ACCESS2.txt",
  "2b8eceb59702ebca536a5b5ac4a685b2ad60c71576417266131fea645423993e"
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

for j in [6389,6652,6674,6680,6688,6690]:pair(j)
m=json.loads(v[6684])
q=json.loads(v[6685])
prev=json.loads(v[6634].splitlines()[-1])
check("receipt",(m['n'],m['host'],m['rc'],len(v[6686])),(12852,'10.4.42.241',0,0))
check("transport",(m['request_sha256'],m['stdout_sha256'],m['stderr_sha256']),(pins['6643'][1],pins['6685'][1],pins['6686'][1]))
check("request after LF",sha(v[6687].encode()),pins['6643'][1])
check("placement",(q['scope'],q['device'],q['inode'],q['fs']),('P12_HOME_29O',prev['home_dev'],prev['home_ino'],'ext-family'))
check("stamp",0<q['interval'][0]<=q['interval'][1],True)
check("status only",(q['status'],q['policy']),(['inactive_report']*3,None))
check("two controls",len(q['free'])==2 and all(type(i) is int and i>0 for i in q['free']),True)
check("reported candidate",q['account_candidate'],q['free'])
print("observed filesystem only",q['free'],m['start'],m['end'])
for k in [6676,6677,6678,6679,6680]:
    check("joint package "+str(k),pins[str(k)][1] in v[6688],True)
check('joint recorded exit',v[6679].strip().endswith("exit observed 0 expected 0"),True)
check('revised holder',pins['6654'][1] in v[6690],True)
check('held source','attempts=len(attempted),lookups=len(done),generation=tuple(observed)' in v[6654],True)
check('no read order', '同意按此范围，核齐后逐颗执行' in v[6391] and '06→07→08' in v[6391],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
