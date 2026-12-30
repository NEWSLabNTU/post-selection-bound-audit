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
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "4496": [
  "cl_mainline_coord_resume_20261226\\takeover\\NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "4497": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "4501": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "4506": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md",
  "3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"
 ],
 "4507": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt",
  "8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"
 ],
 "4509": [
  "cl1328_wf_origin/admin_29b/29i/CLAIMS_RECEIPT_A21_SLOT_29I.txt",
  "d5d5c5e1983bf93b579fe39d82f0c415a628bb1d320754c1c3f0655de641228b"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4514": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PLAN_SUP_OPEN.md",
  "8d771baa170a1176795c8f022f0ac0ca0c8028fe796b2009dd77159265a59081"
 ],
 "4515": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PLAN_SUP_OPEN.txt",
  "2f99eea312ab5e21f791f2d3171dc5af0b3e2964b569a54914cbf4c55c3b5dcc"
 ],
 "4516": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "4517": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "4518": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/HANDOFF_P09_CRITICAL_29I.md",
  "dc5431f6f675fe77fb2e73165b0cbd467500178e6ff50d60a34a6c1696428b6a"
 ],
 "4519": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/CLAIMS_HANDOFF_P09_CRITICAL_29I.txt",
  "e3d15063af8203cc6c1876a6bcc31e475ee64409e192eaef41fe5fb3c303a36a"
 ],
 "4607": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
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

for j in [4506,4514,4518,4496]:pair(j)
def aa(i):
    return {q.targets[0].id:q.value for q in ast.parse(v[i]).body if isinstance(q,ast.Assign) and isinstance(q.targets[0],ast.Name)}
def sym(t):
    return {n.attr for n in ast.walk(t) if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=='os'}
a=v[4516].splitlines()
check('fixed header',a[:3],['nvidia-smi --help >/dev/null 2>&1 || exit $?','export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1','exec '+ast.literal_eval(aa(4607)['PYTHON'])+" -IBS -X utf8 -c '"])
check('end',a[-1],"'")
src='\n'.join(a[3:-1])
check('no inner shell delimiter',"'" in src,False)
t=ast.parse(src)
check('imports',sorted(k.name for e in ast.walk(t) if isinstance(e,ast.Import) for k in e.names),['hashlib','json','os','stat','sys'])
check('no extras',any(isinstance(x,ast.ImportFrom) or isinstance(x,ast.Name) and x.id in ['eval','compile','exec','__import__','getattr','open'] for x in ast.walk(t)),False)
check('os calls',sorted(x for x in sym(t) if not x.startswith('O_')),['close','fstat','open','read','stat'])
d={q.targets[0].id:ast.literal_eval(q.value) for q in t.body if isinstance(q,ast.Assign) and isinstance(q.targets[0],ast.Name) and q.targets[0].id in ('roots','names')}
for name in ['roots','names']:
    expected=ast.literal_eval(aa(4517)[name.upper()])
    k='OUTER' if name=='names' else 'ROOTS'
    anchor=aa(4607)[k]
    original=ast.literal_eval(anchor) if k=='OUTER' else tuple(ast.literal_eval(x) for x in anchor.elts[1:])
    check(name+' anchored',d[name]==expected==original,True)
check('original request',pins['4516'][1],ast.literal_eval(aa(4517)['REQUEST']))
check('first select then read',src.index('need(len(hits) == 1')<src.index('need(selected[1]')<src.index('os.read('),True)
check('roles',sum(1 for x in ast.walk(t) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute) and x.func.attr=='write'),1)
check('guards',all(s in src for s in ('os.O_NOFOLLOW','os.O_RDONLY','stat.S_ISREG','s.st_nlink == 1','os.fstat','check_paths()','SHORT','LONG')),True)
check('new stream only',v[4513].replace("    admin = os.fdopen(fd, 'wb')\n","").replace('    with admin as stream:',"    with os.fdopen(fd, 'wb') as stream:")==v[4501],True)
check('order of report',v[4513].index("    admin = os.fdopen")<v[4513].index("        owner(run)")<v[4513].index("    with admin as stream:"),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
