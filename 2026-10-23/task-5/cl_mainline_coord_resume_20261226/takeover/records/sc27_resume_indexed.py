"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1686":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1703":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\replay_resume_frames.py","298e6b3c79b9df918e878a17dd8baf0316c812e771813fae8b1888004f8bab33"],"1704":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resume_leaf.py","8f4c3bc32992380d1e49fe23872015c5ead7b2fabc690a6e5384ced9a8be20cf"],"1705":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_RESUME_LEAF_27.md","95745a4775a66852d22b7c26801800c493c0059b62cab3f39138a3be1d529169"],"1706":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_RESUME_LEAF_27.txt","eb21696008720e4fa85ad84bac76b23febec4f23575c0c5a90054b121bff23d9"],"1707":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resume_leaf.txt","573d7ad2ef722eed2c099a98b7cd56499e35172dc46d4f40032fa1111a0a9190"],"1708":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_capture_index.tsv","72ce1f50376b39ce30cb66fd3e047b2a303f1ca348d43f8a5412631e4f281105"]}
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

chk_claims(1705,18)
for i in (1686,1703,1704):
    check('linked '+str(i),pins[str(i)][1] in src[1705],True)
for line in ('reject altered leaf observed False expected False','reject altered self-pin observed pin expected pin','before real target occupied observed False expected False','after real target occupied observed False expected False','complete receipt observed (1, 0, 0, 0) expected (1, 0, 0, 0)',"sequence observed ['first', 'complete'] expected ['first', 'complete']",'no second process, ticket or changed byte observed (1, 2, True) expected (1, 2, True)','archive index '+pins['1708'][1]):
    check('outcome '+line,line in src[1707].splitlines(),True)
check('status',src[1707].strip().splitlines()[-1],'RESULT: PASS')
paths=src[1708].strip().splitlines()
# Unrun draft counted the six local and two ticket records only.
# Route also maintains its separate public/index.jsonl. Preserve the original eight and check the index separately.
index=[row for row in paths if row.split('\t')[2]==r'records\resume_capture_01\public\index.jsonl']
check('fixture files excluding shared index',len(paths)-len(index),8)
check('wrapper index',len(index),1)
base=Path(pins['1686'][0]).parent
for line in paths:
    tag,no,rel,pin=line.split('\t')
    if Path(rel).parts[:2]!=('records','resume_capture_01') or '..' in Path(rel).parts:raise ValueError('scope')
    check(str(rel),sha((base/rel).read_bytes()),pin)
check("after",own(),sys.argv[1])
print("RESULT: PASS")
