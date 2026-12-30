# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2429":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_SCORE_GATES.md","060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a"],"2595":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_PARALLEL_20261228_r3.md","705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c"],"2597":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228.txt","f797f19bf3781ab9af868fdf7aea0ea82f674356fcea55aba76c72b2f9a795e3"],"2598":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r2.txt","843b12e54a8553edcdada3d159dfc5ee7647c1bd62c607bd983596695cfaa05d"],"2608":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_DEV08_EARLY_COMPUTE_20261228.md","2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3"],"2610":["cl_mainline_coord_resume_20261226\\takeover\\records\\parallel_aux_ack_28.json","e9aebe5ff05290e1bf370956e34d80d3ff4d4c92516bbec774bf7ae0a9aface7"],"2613":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel_start_27.txt","23bca677682cf1a3ef23dbc2ebc37a32882bf89f533f1b66bfbd9a473c90d785"],"2622":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\PLAN_B01_28.txt","f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a"],"2625":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228_r5.md","2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2"],"2626":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt","407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53"],"2627":["cl_mainline_coord_resume_20261226\\takeover\\records\\b01_schedule_gate_first_28.txt","f925c32023ad7628eb2296b3bd57f6778425101968a5ac0c83cb3b77d0b6afc4"],"2633":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r2.txt","48e86408135a54d937734aa8f0bc1cd80b59e910e2dde91e257eef03af0f2d18"],"2634":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r3.txt","c2a9b79fd8373d5817d94639273eab5474e9c8925c7997d2987be24ab06e7127"],"2635":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r4.txt","cd9562b00763cb702fc3a6a37439a6e926ff03966a880e8e244e4d68ca0963a9"],"2636":["cl958_reviewer_tools_v6\\r3\\review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"],"2637":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228.md","4005309f525003da4665596cb779ac0f1f1174e86ae34b24918e3bb1a7d636dc"],"2638":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228_r2.md","4fc13d604b6ac8a8bdf473d9088d5193398e697243990bc3f9f6a1dca6cdb5cf"],"2639":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228_r3.md","996c3373d78856bfbf3f1672a500067f568ae615828ca3fcc440cd86aaf66691"],"2640":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228_r4.md","6cf8eef42fb1b16876c2bd1afdb2c9286466ac975fc44444060040dabd187184"]}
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

import difflib
for i in [2597,2598,2633,2634,2635]:
    print('refusal retained',i,*lines(i)[-3:],sep='\n')
print('first access refusal and comparison',*lines(2627)[:16],sep='\n')
for j in [22,141,142,143,144]:print('review rule',j,lines(2636)[j-1])
print('actual plan text',lines(2622)[3],lines(2429)[11])
print('Earlier two text lines matched, yet they do not qualify alone for the plan requirement. r5 now names both real properties. No change to command, acceptance or review rules.')
for i,j in [(2637,2638),(2638,2639),(2639,2640),(2640,2625)]:
    print('\n'.join(difflib.unified_diff(lines(i),lines(j),str(i),str(j),n=0,lineterm='')))
    check('stored request '+str(i),[s for s in lines(i) if s.startswith('C2621 | exec')],[s for s in lines(j) if s.startswith('C2621 | exec')])
rc(2625)
check('plan tags',lines(2626)[3:5],['C2631 PLAN PLAN_B01_28.txt:4','C2632 PLAN ACCEPTANCE_PLAN_SCORE_GATES.md:12'])
print('earlier transcript tool read',json.loads(buf[2610])['read_note'])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
