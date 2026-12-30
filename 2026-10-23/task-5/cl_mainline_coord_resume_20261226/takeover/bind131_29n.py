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
 "5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "5211": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt",
  "2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374"
 ],
 "5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "5541": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12811_10.4.42.241/stdout.txt",
  "f10d291e60ce872bb518daba2f65eed192a65c0f62fc51a9896f870b53fd52bb"
 ],
 "5545": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_deployment_29m.txt",
  "55eee9b0a39c3c67e7824dd39a9a526640354af919464eda954a898c82499634"
 ],
 "5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "5598": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_DEPLOY_29L.txt",
  "eb2254ebfd7ff102ca6745bebff244cc5ed71f4eba3336fcd603c51bd7f8a105"
 ],
 "5820": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5821": [
  "cl131_post_seed2_tools/tools/cl131/__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools/tools/cl131/common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools/tools/cl131/scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "5827": [
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "5828": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.txt",
  "4404e05c3dae68dbc6cac8e3775e1bd0afb6eccb7e90776313027c29c4d287f7"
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

for j in [5597,5827]:pair(j)
a,b=json.loads(v[5211]),json.loads(v[5541])
for r in [a,b]: check("host",r['host'],"newslab-server-241")
check("step",b['step'],"01_s06_f3")
check("seed",b['seed'],20261006)
out={}
for k,name in [(5821,'cl131'),(5822,'cl131.common'),(5823,'cl131.scoring')]:
    rel='cl131/'+('__init__' if name=='cl131' else name.split('.')[1])+'.py'
    path='/home/thsxw/cl131/formal_s20261007/code/'+rel
    file,h=pins[str(k)]
    check('source',file,'cl131_post_seed2_tools/tools/'+rel)
    check('inventory',[s for s in v[5820].splitlines() if s.endswith('  ./tools/'+rel)],[h+'  ./tools/'+rel])
    expect=dict(path=path,real=path,sha256=h)
    check('base '+name,a["modules"][name],expect)
    check('deployment '+name,b['files'][name],dict(expect,size=Path(file).stat().st_size))
    out[name]=expect
    check('reject swap '+name,out[name]==a['modules']['cl149_gate'],False)
print("INDEPENDENT_LOCAL_3",json.dumps(out,sort_keys=True))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
