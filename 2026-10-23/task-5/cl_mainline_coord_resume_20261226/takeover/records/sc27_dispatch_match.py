"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1686":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1707":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resume_leaf.txt","573d7ad2ef722eed2c099a98b7cd56499e35172dc46d4f40032fa1111a0a9190"],"1713":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_RESUME_LEAF_27.md","0b44d6ccac6624e3c4b42d4805d0777a3d998aa285386a2b70d548630f3d683d"],"1714":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_RESUME_LEAF_27.txt","2978fc9ff4c628b23a9107f267ca9c761776bb3ae160eb4606ae3de7bc66a963"],"1715":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],"1716":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],"1717":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_resume_live.json","ed39e17caf5ce80a42dcdfec7b37b4d78c3664c43db2d7e834a8378f0e073be3"]}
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

chk_claims(1713,35)
for i in (1584,1585,1686,1707):
    check('linked '+str(i),pins[str(i)][1] in src[1713],True)
check('station command',src[1715].splitlines()[21].split('  #')[0],[r for r in src[1713].splitlines() if r.startswith('python -IB ')][0].split('  #')[0])
check('command number',len([r for r in src[1715].splitlines() if r.startswith('python -IB ')]),1)
check('receipt pin',src[1716].splitlines()[1].split()[-1],pins['1715'][1])
check('receipt status',src[1716].strip().splitlines()[-2:],['flags: 0','RESULT: PASS'])
handoff=json.loads(src[1717])
check('both credentials',all(pins[str(i)][1] in handoff['prompt'] for i in (1715,1716)),True)
check('custodian',json.loads(handoff['ack'][0]['text'])['threadId'],'01a2747b-2e5c-7e52-aacc-9b289c34a491')
check("after",own(),sys.argv[1])
print("RESULT: PASS")
