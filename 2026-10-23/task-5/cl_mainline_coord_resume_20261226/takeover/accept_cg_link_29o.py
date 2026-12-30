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
 "6344": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/INPUT_CONTRACT_O.json",
  "222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979"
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
 "6445": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/INTERFACE_O.txt",
  "129959834cd4c29c6d17cdf009cc378bca2e436752b466bef1963d4b8c6cb8ff"
 ],
 "6453": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "6454": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o/records/verify_conversion.txt",
  "8c8a4c8a0047b88876c8c758e50d40494f0a26d6503f7cd513fcd398fc583a9f"
 ],
 "6456": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o/USE_O.txt",
  "514da76d344f7c22f2d917e439a65ab21d1e8fdf638a099547aa51412398a3e5"
 ],
 "6468": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/HANDOFF_CG_DEV_SUPERVISOR_29O.md",
  "71ccf4850e733a8e5959dfd6339d5fb1ef4b762b0aaacfdafc5a4379731a52e9"
 ],
 "6469": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/CLAIMS_HANDOFF_CG_DEV_SUPERVISOR_29O.txt",
  "3507e5c0f9aa049397aadc36211e6be9c70ae5aac2ebd2b24be0b34e0681e2bc"
 ],
 "6470": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py",
  "dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d"
 ],
 "6471": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/first.txt",
  "682fb7ac669d068688bbaa3a56c1944e1b2b902e2cbad41d3e172bda97af7462"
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
 "6478": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o/HANDOFF_REPAIR_O.md",
  "4aab07d27a7a5af9f0dd838b059e2074310066d51de73b49f919953fd26d437c"
 ],
 "6479": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o/CLAIMS_HANDOFF_REPAIR_O.txt",
  "1587099e31b63243324314d94ca5a3d4c98efd84f60252acec463f6e3444b9b8"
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

for j in [6392,6468,6478]:pair(j)
check('receipt',v[6471].strip().splitlines()[-1],'RESULT: PASS')
check('obs',sum(' observed ' in x and ' expected ' in x for x in v[6471].splitlines()),56)
check('children',v[6471].count('true exit observed 0 expected 0'),3)
check('single call sites',tuple(v[i].count('cohort.fit_one(') for i in [6470,6473]),(1,1))
check('pinned engine',pins['6343'][1] in v[6470],True)
check('modes',all(x in v[6470] for x in ['_previous(plan,seed)','child.join()',"'exit',dict",'confirm_seal(json.', 'reconcile(json.',"'closed',r"]),True)
check('read close before finish',v[6475].index('self._close(True)')<v[6475].index('self.port.close_receipt(')<v[6475].index('self.finished=True'),True)
check('repair summary','一百零三对' in v[6478],True)
check('versions',[(i,pins[str(i)][1] in v[6478]) for i in [6453,6456]],[(6453,True),(6456,True)])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
