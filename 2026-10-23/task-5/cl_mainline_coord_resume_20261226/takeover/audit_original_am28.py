from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"1":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\HANDOFF_CAUSE_118_28.md","5f69a75d746736a16e67793bd540cfb5e490d07c3551ae2f180b1736317bb152"],"2":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\CLAIMS_HANDOFF_CAUSE_118_28.txt","ef9162d461a8a5946b6f62e86fb0ff7beaf59a8e806b60bf4e54cca6fe9d2183"],"8":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"9":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"10":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_three_am28.json","47b0bc1f8eb7ba69886e1ce2ef466988956dfeb7457b3ab93c560feb65a24526"],"11":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28am_mtr.json","fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f"],"12":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28am_wf.json","9a91403f4eb2e29273e17b21f800f2e1b7eae632bdf272d47a2ea527ff77fcb1"],"24":["cl_mainline_coord_resume_20261226\\takeover\\records/NDP_T1_ADMIN_ANSWER_AM28.json","7e202c64615f4a178a6f321ee47ced27d173eb3edeb4cb4c118a1777e3aa6814"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2048":["cl776_server118_survey\\exec\\records\\known_hosts_118_ed25519","af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2462":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_NEIGHBOURS.md","9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5"],"3166":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\PLAN_CHECK28.txt","40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3308":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01_reconcile01.txt","e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2"],"3321":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh","0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1"],"3516":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\LINKED_J01.sh.in","f8b5169c72b477997d7d817cd37be7ebeb123b5a0e40d3554d9696f95a2d7a7e"],"3529":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"3580":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01_flags01.txt","707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea"],"3587":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_F01.txt","df7dd2a026721d9ac695ad6bf37e4f89dd8177a6c34d4c12d464b811ebaea021"],"3588":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\receive_F01.txt","76d5e68b8065532a90a75d91254fbe1d1f76096f41dd39394886730c96ef33a2"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}
receipt=v[2].splitlines()
check('report hash named in receipt',receipt[1],'draft sha256 after fill: '+pins['1'][1])
check('result',receipt[-1],'RESULT: PASS')
check('claims',receipt[2],"claims: 208 (deferred to executor: 0)")
check('matches',len([r for r in receipt if r.endswith('| MATCH')]),208)
a=json.loads(v[10])
check('direct authorization id',a['message'],'01a2ba5a-e388-7d91-9144-3c9f5d453bd7')
for i,f in enumerate([11,12]):
    x=json.loads(v[f])
    check('extract '+str(i),x==dict(a,answers=[a['answers'][i]]),True)
ndp=json.loads(v[24])
check('NDP response', [ndp['thread'],ndp['query'],ndp['authorization']],[a['thread'],a['turn'],a['message']])
check('NDP fields',[s in ndp['reply'] for s in ['原出具岗未证','实际保管岗未证','独立移交号未证']],[True]*3)
def record(k,name):
    x=[json.loads(line[len(name)+1:]) for line in v[k].splitlines() if line.startswith(name+' ')]
    check(str(k)+' '+name,len(x),1)
    return x[0]
for k,name,code,state,src in [(3529,'D01',3,'criteria_stop',3221),(3587,'F01',0,'checked',3321)]:
    check(name+' original',v[k].splitlines()[2],'SCRIPT_SHA256 '+pins[str(src)][1])
    for tag in ['PROCESS_EXIT','REVIEW','END_08_DIAG']:
        t=record(k,tag)
        check(name+' step',[t['stage'],t['rc']],[name,code])
        if tag=='REVIEW':
            check(name+' review',[t['state'],t['workers'],len(t['proof'])],[state,3,64])
    check(name+' ssh', v[k].splitlines()[-2],'SSH_EXIT '+str(code))
    print('PC',v[k].splitlines()[-1])
check('F01 verification',"S08.EXIT observed ['checked', 3, 0, 0, 'SSH_EXIT 0', 0]" in v[3588],True)
g=record(3308,'G01_RECONCILE')
check('geometry retention',[g['outer_rc'],g['process_rc'],g['stage'],g['status'],len(g['link']),len(g['parts_pin'])],[1,0,'G01','existing_verified',64,64])
check('D01 flags',record(3580,'D01_FLAGS'),dict(rules=dict(D1=True,D2=False,D3=False,D4=True),stage='D01',status='verified_stop'))
for k in [3308,3580]:check('administrative only '+str(k),v[k].splitlines()[-2],'SSH_EXIT 0')
def bundle(x):
    return ast.literal_eval(next(s for s in x.splitlines() if s.startswith('BUNDLE=')).split('=',1)[1])
b=bundle(v[3516])
for n,(s,h) in b.items(): check(n,sha(s.encode()),h)
for k in [3222,3321]:
    check('common judge in '+str(k),b['neighbours28.py']==bundle(v[k])['neighbours28.py'],True)
check("diagnostic parent condition",[s in v[3516] for s in ["(stage,'checked',0)","done['rc']==0","outcome('D01',0,m,3)=='checked'"]],[True]*3)
check('post',sha(script.read_bytes()),sys.argv[1])
