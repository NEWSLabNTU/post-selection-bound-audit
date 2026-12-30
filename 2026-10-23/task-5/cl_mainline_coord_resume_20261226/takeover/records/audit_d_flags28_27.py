# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3356":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"3357":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\records\\receive_D01_r2.txt","beb632a459b02205fd5a0ad799806011916a3f0f8ca64e3d47b340d62aa813e8"],"3358":["cl_mainline_coord_resume_20261226\\takeover\\PREP_D01_VERDICT_ONLY_PC_20261228.md","aa3e2abb9d4b8ffb3230e074634e6d8c61819ffdb84a5b152fe74e31cb0668f7"],"3359":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_D01_VERDICT_ONLY_PC_20261228.txt","1c742da906dcf164ebb5bba0d503102d025da1d1b8ee300051ea24ae6d4f3f46"],"3365":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\READ_D01_FLAGS.sh","247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b"],"3366":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\PLAN_FLAGS.txt","7fc050d66ea969547161f72150dbe87e83fec6c7ceb209ade1625822188973b3"],"3367":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\PLAN_FLAGS_PINS.txt","1cf101c071889b4a4761c66664642590911790a5f39fbdfa79915578e8a8a5c5"],"3368":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\records\\test_flags.txt","44c582896403b721ac6946221fbc112c60dca0a33ae1dc0c39a69bcb701f88fd"],"3369":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\records\\build_flags.txt","2dee2342426d0de187392076da631b5d7a8df5c4640be99c38642abe749669bf"],"3370":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\records\\step0_n.txt","6fe6efd3d2c6a8799a86b1b16255e019e992ae86d2b6cf0ac3ea7f0002d244ad"],"3371":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\build_flags.py","c7b695866acc1573e56d3b7a064f6b40f5e9210f1ccb8ac02da8d76c84a59422"],"3372":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\test_flags.py","af625b717d6e2462c974bc283dbc056c3c633eb483f4598e7bd9165fc4712c51"]}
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
rc(3358)
def val(i,n):
    return ast.literal_eval(next(s for s in lines(i) if s.startswith(n+'='))[len(n)+1:])
b=val(3365,'BOUND')
v=json.loads(lines(3356)[10].split(' ',1)[1])
check('pin',(b['proof'],b['rc']),(v['proof'],v['rc']))
check('case',b['case'],dict(group=val(3221,'CASE'),seed=val(3221,'SEED'),job=val(3221,'JOB_SHA'),inputs=val(3221,'WL'),orders=val(3221,'ORDERS'),gate=val(3221,'GATE'),model_program=val(3221,'CODE'),checkpoint=val(3221,'CK'),stamped_by='D01'))
check('details',[b['detail'],b['python']],[val(3221,'DETAIL'),val(3221,'PY')])
body,h=val(3221,'BUNDLE')['precision28.py']
check('real producer',[h,sha(body.encode())],[b['program']]*2)
check('real schema',all(s in body for s in ['workers=a.workers','parts=len(parts)','worker_rc=rc','rules=rules','labels_read=False','B10_CAUSE','orders_sha256=a.orders_sha','job_sha256=a.job_sha']),True)
check('read targets',[s.strip() for s in lines(3365) if '=get(' in s],["rv=get('review.json')","sm=get('result/SUMMARY.json')"])
check('read mode',sum('os.O_RDONLY|os.O_NOFOLLOW' in s for s in lines(3365)),1)
check('mocks','1 positive and 7 expected denials' in lines(3368)[-1], True)
check('pins',all(pins[str(i)][1] in buf[3367].decode() for i in [3366,3371,3372]),True)
check('G writer',pins['2457'][1],b['case']['gate'])
check('deploy before test',all(pins["3365"][1] in buf[k].decode() for k in [3368,3369]), True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
