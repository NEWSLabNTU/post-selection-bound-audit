# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3001":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_pc_1228\\STOP_FRONT_DOC_28.md","fcd8787b1f1adb171da56adaa930ba2db7f7142fad5382e833766a5dfb2c32ac"],"3002":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_pc_1228\\CLAIMS_STOP_FRONT_DOC_28.txt","195b26704cc4bf707cd2f67e7287daebc8cf7058cedc5ceb615131fd472df2f0"],"3004":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\REPORT_B01_PC_SCOPE_AND_STOP_01.md","1f06d21fda385ade07c97206c1ee5326e783cb17a568e70cd7e8a4b4eb197729"],"3005":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\CLAIMS_REPORT_B01_PC_SCOPE_AND_STOP_01.txt","e334b5c47a74fa710785f08dab5f30a1628f3c31ffa3f98997e7204c32781e12"],"3006":["cl1328_wf_origin\\pc_receipt_trace_1228\\close_cpu28\\DELIVERY_WF_CPU28_PC_1228.md","85b6ab80339425dbffa9e26e01ffe760325ed37f90f035eaaee936663b56eb9b"],"3007":["cl1328_wf_origin\\pc_receipt_trace_1228\\close_cpu28\\CLAIMS_DELIVERY_WF_CPU28_PC_1228.txt","256ac24465e4e29e37502f3786b0f3d12baa015174033df3f3e83e1f8bb6e716"],"3020":["cl_mainline_coord_resume_20261226\\takeover\\CONTINUE_MTR_BOTH_LOCAL_20261228.md","e6bc702e26c3f797d7ecff58916fed1ecba29810349162e263db6e22ab0a7b77"],"3021":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CONTINUE_MTR_BOTH_LOCAL_20261228.txt","bf28683da41876ac9f51f65236b66215156da1549892706774e6090ce8e2af07"],"3030":["cl_mainline_coord_resume_20261226\\takeover\\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md","71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4"],"3031":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.txt","786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032"],"3062":["cl_mainline_coord_resume_20261226\\takeover\\records\\workowners28.json","039bbf55409f9c680f4c96bb3f8727b40f39cc67edb2b24d0e75317ed8f57cbe"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

for i in [3001,3004,3006,3020,3030]:rc(i)
z=json.loads(buf[3062])
for role,entry in z.items():
    a=json.loads(entry['order']['sent'][0]['text'])
    for k in ['first','reply']:
        v=entry[k]
        check(role+':'+k,(a['threadId'],a['turnId']),(v['thread'],v['turn']))
check("distinct holders",len(set(e['reply']['thread'] for e in z.values())),6)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
