"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1686":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1715":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],"1726":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\relay_12749.json","03d4e916d8466a05e23e8afdbfea5a3f548a4b13c2cb50fe46c0112c5648c46d"],"1727":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12749_10.4.42.241\\meta.json","5bece28027992ed00432f2dc167b4b2b6a3942fa43d8745123801bfef1971bf1"],"1729":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_readback_12749.txt","333df52dfbef2c6c6147d2cdf7d840f19df44b4bfee780ad8174a2ade60a5433"],"1730":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\HANDOFF_241_RESUME_12749.md","88a6cb531c56c6ece325f79f8dacb21434d2da6a24777ae7a555a6447de7370d"],"1731":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\CLAIMS_HANDOFF_241_RESUME_12749.txt","18854ba1af9afdd9d571563bc674eb5b57cfde50b858351c3a3219a2d45f3c75"]}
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

chk_claims(1730,37)
for i in (1686,1715,1727,1729,1584,1726):
    check("linked "+str(i),pins[str(i)][1] in src[1730],True)
meta=json.loads(src[1727])
check('ticket',meta['n'],12749)
check('approved request',meta['request_sha256'],pins['1584'][1])
check('exit',meta['rc'],0)
check('stderr',meta['stderr_sha256'],sha(b''))
check('custodian',src[1729].strip().splitlines()[-1],'RESULT: PASS')
parts=json.loads(src[1726])
check('receiver',parts[-1]['exit_code'],0)
check('notifications',[r['output'].strip().split()[:2] for r in parts if r.get('output','').strip()],[['first','12749_10.4.42.241'],['complete','12749_10.4.42.241']])
check("after",own(),sys.argv[1])
print("RESULT: PASS")
