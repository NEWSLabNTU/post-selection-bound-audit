"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1671":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\meta.json","010935b9161c6c5324293017218b2324996a354426d9b95de620ad7c09dd07a1"],"1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\audit_12747.txt","8c6050726001e99dcf3cd3e2a8b56730b84de9c50baa5aeaf311bf8bca6c092d"],"1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\STOP_VISIT_12747.md","fa4e11c61c6d4f7c91c79910e4e4950fc5f71fd1619ec941dea86e437065f62d"],"1678":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\CLAIMS_STOP_VISIT_12747.txt","5cbfd3c4180da2efd6790c93a9fc60ad3b4f4df6d8d3eea622a11e566ab6943c"],"1680":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_AFTER_TIMEOUT_20261227.json","8b5d18f38942cb53dae2b7aad53e5327a91b6c4adea2451754179aef2fc0eda9"]}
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

chk_claims(1677,49)
for i in (1584,1585,1586,1671,1674):
    check('linked '+str(i),pins[str(i)][1] in src[1677],True)
answer=json.loads(json.loads(src[1680])['message']['content'][0]['text'].splitlines()[1])
check('answer',answer[0]['answer'],'SSH 已恢复，同意原岗另单接续一次')
check("after",own(),sys.argv[1])
print("RESULT: PASS")
