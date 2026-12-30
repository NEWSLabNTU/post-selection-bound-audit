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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4055": [
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "4056": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "4222": [
  "cl_mainline_coord_resume_20261226\\takeover\\RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "4223": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "4262": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh",
  "752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb"
 ],
 "4263": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/accept_i.py",
  "dbc84934b2bad63b56417019f926da2fd54a587715875d2c38bac39b9de33cc8"
 ],
 "4265": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_P06_29I.md",
  "ad57ff3b03681b189d94a27c4f0796ed4f619141fe0e2eee025758f4ebc9dbbe"
 ],
 "4266": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_P06_29I.txt",
  "905a77033fa5b420cc3b0cd443da8d521ae1e46878de7bab7ba0db66861bd2c4"
 ],
 "4267": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_i.txt",
  "165f58d5053fe48b37e9d60503f8972953027eab068c561f505190c9c2305f1f"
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

for j in [4055,4222,4265]:pair(j)
s=v[4262].splitlines()
check('accepted',v[4267].strip().splitlines()[-1],'RESULT: PASS')
for j in [4262,4263]:check('bound'+str(j),pins[str(j)][1] in v[4267],True)
check('shell count',v[4262].count("'"),2)
a=ast.parse('\n'.join(s[4:-1]))
x={k.targets[0].id:ast.literal_eval(k.value) for k in a.body if isinstance(k,ast.Assign) and isinstance(k.value,(ast.Constant,ast.Tuple))}
reference=json.loads(v[4063])
check('interpreter',x['python'],reference['python_path'])
check('bundle',x['bundle'],reference['bundle'])
check('modules',sorted(x['bundle']+'/'+w for w in x['members']),sorted(p['path'] for p in reference['inner'].values()))
check('library_names',[ast.literal_eval(k.iter) for k in a.body if isinstance(k,ast.For)],[('numpy','h5py')])
check('file operations',sorted(set(ast.unparse(k.func) for k in ast.walk(a) if isinstance(k,ast.Call) and re.search(r'open|read|write',getattr(k.func,'attr',getattr(k.func,'id',''))))),['os.open','real.read_bytes','sys.stdout.buffer.write'])
check('digest and sole read', [ast.unparse(k) for k in ast.walk(a) if isinstance(k,ast.Call) and getattr(k.func,'attr','') in ('hexdigest','read_bytes')], ['hashlib.sha256(real.read_bytes()).hexdigest()', 'real.read_bytes()'])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
