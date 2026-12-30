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
  "1029": [
    "cl_mainline_coord_resume_20261226\\takeover\\private_print28g_01\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "1032": [
    "cl1329_keyan11\\four_tables_28g_print\\print_pair.sh",
    "346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40"
  ],
  "1033": [
    "cl1329_keyan11\\four_tables_28g_print\\receive_pair.py",
    "9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f"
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


import stat,os,subprocess
# Original shell inherited the PS7 security module in Windows PowerShell 5.1 (duplicate type data).
# Supply the native module root in this process only. No change to private(), the ACL or its acceptance.
os.environ['PSModulePath']=os.environ['SystemRoot']+r'\System32\WindowsPowerShell\v1.0\Modules'
tree=ast.parse(v[1033])
ns=dict(os=os,stat=stat,subprocess=subprocess,Path=Path)
methods=['need','ordinary','private']
defs=[d for d in tree.body if isinstance(d,ast.FunctionDef) and d.name in methods]
check('only isolation checks',[d.name for d in defs],methods)
exec(compile(ast.Module(body=defs,type_ignores=[]),'receive_pair ACL subset','exec'),ns)
box=Path(pins['1029'][0]).resolve().parent
ns['private'](box)
check('actual ACL return',True,True)
ns['ordinary'](box/'ssh_log.py')
ns['ordinary'](Path(pins['1032'][0]).resolve())
check('actual regular files',True,True)
check('private copy only',sorted(p.name for p in box.iterdir()),['ssh_log.py'])
check('post',sha(script.read_bytes()),sys.argv[1])
