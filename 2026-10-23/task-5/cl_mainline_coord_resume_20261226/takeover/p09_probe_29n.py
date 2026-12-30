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
 "4426": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/DEPLOY29I.json",
  "34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7"
 ],
 "5844": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/HANDOFF_P09_RELAY_29N.md",
  "bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2"
 ],
 "5845": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/CLAIMS_HANDOFF_P09_RELAY_29N.txt",
  "4af8d349c05fd763540b49e155a65d3503c08d8843e91ee5cf39657ac8ee2cd8"
 ],
 "5847": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/render29n.py",
  "4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e"
 ],
 "5848": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/probe29n.py",
  "3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c"
 ],
 "5878": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "5879": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt",
  "d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb"
 ],
 "5904": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py",
  "8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81"
 ],
 "5926": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/envpath/records/inventory.txt",
  "d7124377f584ed5f5afe95de3944940f65f2f4e5ec252f25a4bca7aa64157286"
 ],
 "5929": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/check_mode_29n.py",
  "a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706"
 ],
 "5930": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt",
  "e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a"
 ],
 "5931": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/fixture_mode.diff",
  "c3a6576a1077e043396f000c0343deb9a6ad160484ffdea88d767433b61c9abd"
 ],
 "5933": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/parent29n2.sh",
  "788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75"
 ],
 "5934": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "5935": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/envpath/CLAIMS_HANDOFF_P06_ENVPATH_29N.txt",
  "aae61955ab70724d44d0d4e9a4ddd8c09d6f5d49bc54712bdc3b8655fca2e502"
 ],
 "5936": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/PLAN_LOCATIONS.tsv",
  "6a4fffc17f485c16073d6ca85e7a79967f95cbd92bcbbf78230dc41f466ed532"
 ],
 "5937": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2"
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

for j in [5844,5878,5934]:pair(j)
q=v[5933]
check("first",q.splitlines()[0],"nvidia-smi --help >/dev/null 2>&1 || exit 70")
check("executable",q.splitlines()[1],"exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'P09_PARENT_29N2'")
check('one body',q.splitlines().count('P09_PARENT_29N2'),1)
for n in ast.parse(v[3895]).body:
    if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM'):
        rx=re.compile(ast.literal_eval(n.value.args[0]))
        check(n.targets[0].id,rx.findall(q),[])
        check('reject dangerous command',bool(rx.search('sudo' if n.targets[0].id=='DENY' else 'rm x')),True)
tree=ast.parse('\n'.join(q.splitlines()[2:-1]))
calls=[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func) in ['open','os.open','os.lstat','os.listdir','os.scandir','os.system','os.write','os.stat','os.mkdir','exec','eval']]
check("paths",sorted(calls),sorted(['os.lstat(PARENT)','os.lstat(os.path.join(PARENT, NAME))',"open(PY, 'rb')",'os.stat(PY)','os.stat(PY)']))
base=json.loads(v[4426])
orig={r['member']:r['sha256'] for r in [base['versions']]+base['modules']}
extras=next(ast.literal_eval(n.value) for n in ast.parse(v[5847]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='EXTRA')
out=json.loads(v[5937])
check("size",[len(orig),len(extras),len(out['entries'])],[49,7,56])
check("site",out['host'],'10.4.42.241')
check("name",out['directory'],'p09_host_29n_a01')
check("only approved", {r['key']:r['sha256'] for r in out['entries']}=={**orig,**extras},True)
check("distinct",len(set(i['relative'] for i in out['entries'])),56)
check("quota artifact unchanged",v[5904].replace("records/judge_count_29n.txt","records/check_mode_29n.txt").replace("def access(name,dir_fd,**kw)","def access(name,mode,*,dir_fd,**kw)")==v[5929],True)
check("mode pass",v[5930].strip().splitlines()[-1],"RESULT: PASS")
check("mode cases",sum(l.startswith('entry reject ') for l in v[5930].splitlines()),7)
check('origin scope',v[5926].strip().splitlines()[-1],'INDEXED 30 NO_RELEASE_DECISION')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
