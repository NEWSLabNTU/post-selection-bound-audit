"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1628":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_cpu_entry.txt","977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9"],"1633":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_CPU_ENTRY_27.md","e8d3e8ac8bb8d4ba0c712e681d6d3f0f342fde4f254017bf4980cfbac68167f7"],"1634":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_CPU_ENTRY_27.txt","fb32bb03dec18fc2e9e939aadb4c50cf34d52c8d63b6dd518cf6eaea6dd6ae61"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')
def chk_claims(n,N):
    ls=src[n+1].strip().splitlines()
    check('receipt:'+str(n),ls[1].split()[-1],pins[str(n)][1])
    check('result:'+str(n),ls[-2:],['flags: 0','RESULT: PASS'])
    lines=[r.split(' | ') for r in src[n].splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r)]
    check('refs:'+str(n),len(lines),N)
    for k,kind,path,val in lines:
        if not(path.startswith('T5\\') and '..' not in Path(path[3:]).parts):raise ValueError(k)
        check(k,sha(Path(path[3:]).read_bytes()),val)

chk_claims(1633,69)
for i in (1584,1585,1586,1628):
    check('linked '+str(i),pins[str(i)][1] in src[1633],True)
check("after",own(),sys.argv[1])
print("RESULT: PASS")
