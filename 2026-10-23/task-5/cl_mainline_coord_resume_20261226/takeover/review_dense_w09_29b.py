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
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3830": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "3831": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 "3922": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/records/scan.post",
  "238bd37c85610fba812603aa91acf8e2ef9b3cdfc7061043cce16c50160ac454"
 ],
 "3923": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/records/diagnose.post",
  "ddb5b9f0df4221d87d53d9995fbfd222d255f8c89b8177e5609c7ba0dea5a123"
 ],
 "3924": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/REQUEST_118_29B_01.sh",
  "874ae0802bbaf9bf883917dab6ec66f95fae21a5eb71fd3d839582b1c0a2039c"
 ],
 "3925": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/scan29b.py",
  "1090d18a6379a6a86e5801a2462e0d4cab26a774675fc80764546d2898346156"
 ],
 "3959": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/HANDOFF_DENSE_29B.md",
  "52333f65153b45998e8512df91963e8ffb96a54ea77b55a047ac3f807f2a9971"
 ],
 "3960": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/CLAIMS_HANDOFF_DENSE_29B.txt",
  "acbcb8e486018b53654bba3b3814bf52f5c451420fe4d33a5ab5e29f28f71597"
 ],
 "3961": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\tools\\n0_118.py",
  "f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58"
 ],
 "3962": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\admin_29b\\records\\fixture.post",
  "03a0c68eda31f85bc004d0d24db89d953ac1b19befc3298a6cba8bdcf5fb1c28"
 ],
 "3963": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\admin_29b\\records\\scan_r2.post",
  "414722c20fbe0360fe45a5ab531f3a63a64296955a83adaffb005eb399048d9a"
 ],
 "3964": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\admin_29b\\fixture29b.plan",
  "06249a7210f4a619eed55af82d4cb1ed02e9aa48535f42da0a8c077adedf3767"
 ],
 "3965": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_DENSE118_CUSTODY_20261227.md",
  "29993e0cd5fabcf4f11d48423f6f16b58e5082018602c9873256bf18dbd21c2a"
 ],
 "3966": [
  "cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_DENSE118_PLAN_20261227.md",
  "42b150c481667060862c9956b718b36b6f50795383d1af8455239a88f32fad19"
 ],
 "3967": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\scripts\\baseline_main118_118_subset_02.sh",
  "0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf"
 ],
 "3968": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\scripts\\baseline_reader133_118_subset_02.sh",
  "b012c1e641f274b6d0a54cf725ec6e13c0a70117bf21fa31a7fff32a39ba6f19"
 ],
 "3969": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n2zero118\\code\\n2zero_job.sh",
  "55b8152904dd68109d14a469046af5e422a5a5f59d33f2bb7119d94daf9d4f86"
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

for j in [3830,3959]:pair(j)
check("source binds",all(pins[str(k)][1] in v[3959] for k in [3922,3923,3924,3925,3961,3962,3963,3964,3965,3966,3967,3968,3969]),True)
lines=v[3924].splitlines()
check("shell",lines[:3],["nvidia-smi --help >/dev/null 2>&1 || exit 71","set -eu","exec /usr/bin/python3 -IBS - 2>/dev/null <<'DENSE29B'"])
check("end",lines[-1],"DENSE29B")
node=ast.parse('\n'.join(lines[3:-1]))
calls=[n for n in ast.walk(node) if isinstance(n,ast.Call)]
check('attrs',sorted(set(n.attr for n in ast.walk(node) if isinstance(n,ast.Attribute) and ast.unparse(n.value)=='fs' and not n.attr.startswith('O_'))),['close','fstat','geteuid','getuid','open','read','stat'])
check('reads',[ast.unparse(n) for n in calls if ast.unparse(n.func)=='fs.read'],['fs.read(fd, 11)'])
check('calls',[n.lineno for n in calls if ast.unparse(n.func)=='run'],[97])
check('function',[n.lineno for n in node.body if isinstance(n,ast.FunctionDef) and n.name=='run'],[28])
for i,name in [(3967,"main118"),(3968,"reader133")]:
    check('baseline '+name,'echo '+name+' > "$J/BASELINE"' in v[i],True)
check('finish','[ "$rt" = 0 ] && date -Is > "$J/FINISHED_36"' in v[3969],True)
check('wrapper',[s in v[3961] for s in [".open('xb')","ssh('118'","stderr=subprocess.STDOUT","timeout=900","SystemExit(0 if code == 0 else 1)"]],[True]*5)
check('first refused','AssertionError: REQUEST_118_29B_01.sh unusual calls' in v[3922],True)
check('binding',"local binding observed=[(97, 'run')] expected=[(97, 'run')]" in v[3963],True)
samples=v[3962].splitlines()[8:27]
check('cases',[s.split()[0] for s in samples],'ok alt no-choice no-mark no-root word oversize parent-link link hard user fifo mark-link empty replaced fd short changed moved'.split())
for s in samples:
    o,w=s.split(' expected=');check(o.split()[0],o.split(' observed=')[1],w)
for i in (3962,3963):check('exit '+str(i),'exit observed=0 expected=0' in v[i],True)
print("Static administrative review only. No connection.")
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
