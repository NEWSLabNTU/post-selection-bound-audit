# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2461":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_B10_CAUSE.md","8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693"],"2462":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_NEIGHBOURS.md","9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5"],"3076":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\REPORT_B01_SCOPE_02.md","936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e"],"3077":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\CLAIMS_REPORT_B01_SCOPE_02.txt","c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3"],"3083":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_08_B01_P01_28.json","50b8d2bf94bd5314688fbff9758a6117454bb7475ee8b726add5dd2504846412"],"3166":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\PLAN_CHECK28.txt","40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3229":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_CAUSE28_NEW_ROOT_20261228.md","12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed"],"3230":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_CAUSE28_NEW_ROOT_20261228.txt","7b060f0ba44ac8d299b9ace5b8826db83f2007758066611003b50e6729aaa34d"],"3321":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh","0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1"],"3336":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_FORWARD08_20261228_r3.md","5d01105a1c3594e575859edea6e6667c61b2e490f25d95e8378b125d7f1eedcc"],"3337":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_FORWARD08_20261228_r3.txt","ce8d54973581f617302cc97842ef7448c2ee6a51c65b414f6d51502a09991cbf"],"3351":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_f_begin28_27.txt","d720aeec23a958c38e4edd6102d2b493beae73de4ed582155817ac134f187c2c"],"3356":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"3357":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\records\\receive_D01_r2.txt","beb632a459b02205fd5a0ad799806011916a3f0f8ca64e3d47b340d62aa813e8"],"3358":["cl_mainline_coord_resume_20261226\\takeover\\PREP_D01_VERDICT_ONLY_PC_20261228.md","aa3e2abb9d4b8ffb3230e074634e6d8c61819ffdb84a5b152fe74e31cb0668f7"],"3359":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_D01_VERDICT_ONLY_PC_20261228.txt","1c742da906dcf164ebb5bba0d503102d025da1d1b8ee300051ea24ae6d4f3f46"]}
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

import ast
for i in [3076,3229,3336,3358]:rc(i)
t=lines(3356)
check("identity", t[2],"SCRIPT_SHA256 "+pins["3221"][1])
check("wrapper",t[14],"SSH_EXIT 3")
check("closure", t[-1].startswith("PC_END "),True)
data=[json.loads(t[i].split(" ",1)[1]) for i in [6,8,9,10,11]]
check("reports",[t[i].split(" ",1)[0] for i in [6,8,9,10,11]],['PLAN','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
check("stage",[r["stage"] for r in data],["D01"]*5)
check("status",[r['rc'] for r in data[2:]]+[data[3]['state'],data[3]['workers']],[3,3,3,'criteria_stop',3])
check("proof bytes",len(bytes.fromhex(data[3]['proof'])),32)
check("receipt on same request",all(pins[str(k)][1] in buf[3357].decode() for k in [3221,3229,3356]),True)
f=json.loads(next(s.split(' ',2)[2] for s in lines(3351) if s.startswith('9 BEGIN ')))
check("F began before D exit",data[1]['when']<f['when']<data[2]['when'], True)
print('overlap_seconds',data[2]['when']-f['when'])
mark(3221,72,"summary.get('worker_rc')==[0]*n")
mark(3221,79,"('fail',3)")
mark(3221,80,"criteria_stop")
mark(3321,85,"(stage,'checked',0)")
check('bound clause',any('criteria_stop 须拒' in l for l in lines(3166)),True)
check('further judgement requires new decision',any('请本人分别裁定' in l for l in lines(3076)),True)
body=ast.literal_eval(next(l for l in lines(3221) if l.startswith('BUNDLE='))[7:])['precision28.py']
check("embedded science",sha(body[0].encode()),body[1])
for p in ['d1 =','d2 =','d3 =','d4 =','rules = dict(D1=']:
    print(next(s for s in body[0].splitlines() if s.strip().startswith(p)))
print("Administrative evidence only, no inference of failed rule number from code 3.")
check('after',own(),sys.argv[1])
print('RESULT: PASS')
