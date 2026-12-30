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
 "3852": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prestart_admin_1228\\PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "3991": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "3992": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "3993": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "4035": [
  "cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py",
  "48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4052": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "4055": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "4056": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 "4060": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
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

for j in [4055]:pair(j)
r=json.loads(v[4063])
s=json.loads(v[4060])['spec_template']
a=json.loads(v[3991])
p=json.loads(v[3852])
w=ast.parse(v[3993])
m=next(n for n in w.body if isinstance(n,ast.FunctionDef) and n.name=='measure')
groups=[ast.literal_eval(n.iter) for n in m.body if isinstance(n,ast.For)]
c={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(v[4052]).body if isinstance(n,ast.Assign) and n.targets[0].id in ('INNER','OUTER','FIRST_SHA','WITNESS_SHA','BUNDLE','PYTHON')}
check('role and limit',r['state'],'PC_REFERENCE_ONLY_NOT_ISSUED')
check('no issuance',[r[x] for x in ('authority','dispatch','send')],[None]*3)
check('custody',r['custody_basis'],dict(recipient=a['recipient'],custodian='主线统筹',pc_log_id='T5/cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md',evidence=pins['4038'][1],origin=None,group=None))
check('log id recorded',r['custody_basis']['pc_log_id'] in v[4035],True)
check('holder shape',"fields(authority,'recipient custodian pc_log_id origin evidence group'" in v[3992],True)
check('template',[r['source_template'],a['bindings']['01_s06_f3.in'],c['FIRST_SHA']],[pins['4060'][1]]*3)
check('measure binding',[c['WITNESS_SHA'],p['bindings']['witness_sha256']],[pins['3993'][1]]*2)
check('首笔',[r['step'],s['step'],s['split'],s['seed'],s['mode'],s['expected_runtime']],['01_s06_f3','01_s06_f3','dev',20261006,'f3','@REVIEWED_RUNTIME@'])
check('interpreter',[r['python_path'],c['PYTHON']],[p['scope_only']['interpreter']]*2)
check('bundle',[r['bundle'],c['BUNDLE']],[s['bundle']]*2)
check('inner count',len(r['inner']),15)
check('inner',tuple(r['inner']),c['INNER'])
check('outer plus packages',tuple(r['unresolved_external']),c['OUTER']+('numpy','h5py'))
check('all measured modules',sorted(sum(groups,())),sorted(list(r['inner'])+r['unresolved_external']))
for nm,key in r['inner'].items():
    leaf=nm.replace('.','/')
    relative=leaf+'.py' if leaf+'.py' in s['members'] else leaf+'/__init__.py'
    expected=s['bundle']+'/'+relative
    check(nm,key,dict(sha256=s['members'][relative],path=expected,real=expected))
print('STATIC ONLY: 15 bundle expectations. Six external modules and actual environment unverified. No authority or log content.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
