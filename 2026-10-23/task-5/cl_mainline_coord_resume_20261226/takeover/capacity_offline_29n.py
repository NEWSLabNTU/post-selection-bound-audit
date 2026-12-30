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
 "4622": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "4623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5806": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5807": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "5834": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "5835": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/basis29n.py",
  "c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36"
 ],
 "5836": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/basis29n.txt",
  "e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f"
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

for j in [5806,4622]:pair(j)
s=v[5834]
lines=s.splitlines()
check('first',lines[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
check('environment',lines[1],"export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1")
check('interpreter',lines[2],"exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'CAPACITY_29N'")
check('last',lines[-1],'CAPACITY_29N')
check('only here',lines.count(lines[-1]),1)
for node in ast.parse(v[3895]).body:
    if isinstance(node,ast.Assign) and node.targets[0].id in ('DENY','RM'):
        rx=re.compile(ast.literal_eval(node.value.args[0]))
        check('original wrapper '+node.targets[0].id,rx.findall(s),[])
        check('detect '+node.targets[0].id,bool(rx.search('sudo' if node.targets[0].id=='DENY' else 'rm x')),True)
src=ast.parse('\n'.join(lines[3:-1]))
calls=[ast.unparse(o.func) for o in ast.walk(src) if isinstance(o,ast.Call)]
def banned(calls):
    return sorted(set(calls).intersection({'os.mkdir','os.write','os.unlink','os.system','os.listdir','os.scandir','os.kill','eval','exec','__import__','os.walk','os.remove','os.rename','subprocess.run'}))
check('no mutators or list',banned(calls),[])
check('missing access boundary',banned(calls+['os.walk']),['os.walk'])
check('single quota uid',s.count("get(0x80000700,os.fsencode(source),os.geteuid(),ctypes.byref(q))"),1)
check('read only text',sorted(ast.literal_eval(o.args[1]) for o in ast.walk(src) if isinstance(o,ast.Call) and ast.unparse(o.func)=='open'),['r','r'])
check('no device rw',s.count('O_WRONLY')+s.count('O_RDWR'),0)
check('no grants',all(k+'=False' in s for k in ('commitment_clearance','quota_clearance','authorization')),True)
print("OFFLINE REQUEST STATIC REVIEW ONLY",len(lines))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
