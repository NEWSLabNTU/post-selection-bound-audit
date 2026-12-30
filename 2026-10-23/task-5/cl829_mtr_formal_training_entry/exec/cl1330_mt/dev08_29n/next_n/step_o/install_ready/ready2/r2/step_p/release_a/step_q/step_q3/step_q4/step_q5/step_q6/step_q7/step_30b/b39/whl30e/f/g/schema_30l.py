"""30L / 1, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "6100": [
    "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
    "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6732": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py",
    "ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"
  ],
  "8912": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "9045": [
    "cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py",
    "afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a"
  ],
  "9148": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py",
    "66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)

import ast,json
ck('before',h(Path(__file__).read_bytes()),sys.argv[1])
def definition(i,name):
    src=ast.parse(read(i))
    return next(n for n in ast.walk(src) if isinstance(n,ast.FunctionDef) and n.name==name)
a=json.loads(read(1216))
print('HISTORICAL schema only',[(k,type(v).__name__) for k,v in a['fixed']['h5'].items()])
print('ROW origin only',json.loads(read(3322))['history'])
print('ADMIN origin only',json.loads(read(3323))['interface']['binding'])
for i,name in ((9045,'main'),(6732,'receive'),(6110,'budget'),(9148,'handoff')):
    n=definition(i,name)
    for z in ast.walk(n):
        if isinstance(z,ast.Call) and getattr(z.func,'id','')=='dict':
            print('KEYS',name,z.lineno,[k.arg for k in z.keywords])
source=read(9045)
ck('writer software in source',PINS['8912'][1].encode() in source,True)
numbers=read(6100).decode('utf-8-sig').splitlines()[6]
ck('f3 cost source',('判定每卷预计 268435456 字节' in numbers,'控制另 67108864 字节' in numbers,'6.6 小时' in numbers),(True,True,True))
ck('after',h(Path(__file__).read_bytes()),sys.argv[1])
