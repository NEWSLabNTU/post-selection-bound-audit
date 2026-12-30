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
 "4102": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md",
  "8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e"
 ],
 "4103": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt",
  "b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d"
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
 "4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "4231": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "4606": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "4807": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "4810": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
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

for j in [4222,4102]:pair(j)
s=v[4230].splitlines()
check('shell',s[:3],['nvidia-smi --help >/dev/null 2>&1 || exit $?','export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1',"exec "+json.loads(v[4807])['branches']['runtime_observed']['interpreter']+" -IBS -X utf8 -c '"])
check('quoting',v[4230].count("'"),2)
check('end',s[-1],"'")
check('known request',sha(v[4230].encode()),'0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55')
a=ast.parse('\n'.join(s[3:-1]))
d=a.body[1].value
check('source keys',[x.value for x in d.keys],['P06_ENV_29H.in.json','request_h_r2.py','receive06.py','disks06.py'])
for j,x in zip([4807,4810,4231,4606],d.values):
    check(str(j)+' source',sha(x.func.value.value.encode()),pins[str(j)][1])
    check(str(j)+' reader',(x.func.attr,x.args[0].value),('encode','utf-8'))
check('sole frame',s[-4:-1],['exec(compile(source, "request_h_r2.py", "exec", dont_inherit=True), request.__dict__)','frame = request.collect_disks(files.pop("P06_ENV_29H.in.json"), files, "P06_29I_241_DISKS_118", interval_s=1, io=None)','sys.stdout.buffer.write(frame)'])
check('measurement',sum(isinstance(n,ast.Call) and getattr(n.func,'attr','')=='collect_disks' for n in ast.walk(a)),1)
check('software',sum(isinstance(n,ast.Call) and getattr(n.func,'attr','')=='collect_runtime' for n in ast.walk(a)),0)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
