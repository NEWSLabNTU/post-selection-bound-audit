from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"652":["cl1329_keyan11\\range_a04_28d_distance\\cases_d1.py","c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16"],"653":["cl1329_keyan11\\range_a04_28d_distance\\verify_d1.py","1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971"],"661":["cl_mainline_coord_resume_20261226\\takeover\\review_distance_28d.py","ea65bfb86863fc2ec4c1253de82644c05060e1a60ec9c347c457bf739209d703"],"662":["cl_mainline_coord_resume_20261226\\takeover\\records\\review_distance_28d.txt","ed0a6f4463afa03ce32dfb80287fd72e8787c008b1c063d2b93f3ceb0fd84b04"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for k in [652,653]:
    for node in ast.parse(v[k]).body:
        if isinstance(node,ast.Assign):
            print(k, node.lineno, ast.dump(node.targets[0]),v[k].splitlines()[node.lineno-1])
print('old parser')
for line in v[661].splitlines():
    if 'targets[0]' in line:print(line)
print('first output',*v[662].splitlines()[-9:],sep='\n')
check('post',sha(script.read_bytes()),sys.argv[1])
