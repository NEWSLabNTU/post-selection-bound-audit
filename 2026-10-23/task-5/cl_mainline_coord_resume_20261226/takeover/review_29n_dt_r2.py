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
 "5803": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/HANDOFF_DENSE_P12_29M_INIT.md",
  "12e82dcce581ed1dabc4575c3a107718de4c62292fbf3e32867c6249cec97403"
 ],
 "5804": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/CLAIMS_HANDOFF_DENSE_P12_29M_INIT.txt",
  "d46b08c9f35c096aa37089ff33f307c8a6eedd4936ec3b1046a82071a33aae2f"
 ],
 "5806": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5807": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "5842": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/REQUEST_DENSE_29N_01.sh",
  "20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6"
 ],
 "5843": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/REQUEST_NDP_29N.md",
  "6aaabafe52c0c3c500f69e47526b3ce4431ef083335a1eb8656ec433d6a71bc8"
 ],
 "5844": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/HANDOFF_P09_RELAY_29N.md",
  "bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2"
 ],
 "5845": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/CLAIMS_HANDOFF_P09_RELAY_29N.txt",
  "4af8d349c05fd763540b49e155a65d3503c08d8843e91ee5cf39657ac8ee2cd8"
 ],
 "5846": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/first.txt",
  "2d5b316c0ba17e4d1a2b0b88bf76298433227a4e276265251321ed0390cbb481"
 ],
 "5847": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/render29n.py",
  "4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e"
 ],
 "5848": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/probe29n.py",
  "3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c"
 ],
 "5849": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/check_request.py",
  "828615b56d94504939c3c4138f4896eed473903eb1b007214dd4e58d8b67dac7"
 ],
 "5850": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/request.plan",
  "d40125abff963d9020669efcb7540a1e518ade3fbe2e8c1c8fedabbcba807dec"
 ],
 "5851": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/records/request.post",
  "9695e7f113d3ff597bd490a27b8a7c7d28330edc063857052ddb36929dea6017"
 ],
 "5852": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/records/step_zero.post",
  "f42ea55b41aadd8fa4d45b2fab8f34cd65a0c7e955b3b586ec0f5ef65c67aa9f"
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

for j in [5844,5806,5803]:pair(j)
request=v[5842]
check("orig DT",pins["5842"][1] in v[5850] and pins["5842"][1] in v[5851],True)
check("pre pin",pins["5849"][1] in v[5850],True)
check("line1",request.splitlines()[0],"nvidia-smi --help >/dev/null || exit 71")
check("tail",request.splitlines()[-1],"DENSE_29N_ADMIN_ONLY")
src=ast.parse('\n'.join(request.splitlines()[4:-1]))
pins_dt=next(ast.literal_eval(n.value) for n in src.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="T1_SOFTWARE")
check("code count",len(pins_dt),10)
check("relative files",all('..' not in p and not p.startswith('/') and p.endswith(".py") and re.fullmatch('[a-f0-9]{64}',z) for p,z in pins_dt.items()),True)
def ops(tree):
    return sorted(ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func) in ('admin_bytes','os.open','open','os.listdir','os.scandir','os.system','os.write','exec','subprocess.run'))
check('readset',ops(src),sorted(["admin_bytes('close')","admin_bytes('code.' + key)",'os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)']))
check('reject member read',ops(ast.parse("open('member')"))==[],False)
check('roles isolated','p=ADMIN[role]' in request and 'for role in FIXED:' in request,True)
check('guard',all(p in v[5851] for p in ['tree observed= True expected= True','code pins observed= 10 expected= 10','DENY rule clear observed= True expected= True']),True)
check('P09 first record',v[5846].strip().splitlines()[-1],"RESULT: PASS")
check('P09 probe',pins["5848"][1] in v[5847],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
