# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3293":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\READ_EXISTING_G01.sh","8de91573c1876499781ea63c1f9aa7e47b2117eea28cec68968a7c452f63992d"],"3308":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01_reconcile01.txt","e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2"],"3314":["cl_mainline_coord_resume_20261226\\takeover\\ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.md","97e3b5403a34f580df2fd7c2a7991c0a86231b22a6c3acfd91c8037c2b9afcfb"],"3315":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.txt","367115ee44be1ac339819ef9053d01c92d45aee42b1ab5b69c19e752c8f14301"],"3321":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh","0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1"],"3322":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PLAN_PARENTS.txt","6026a42474581309eca95a0d96972b06bd388b237487ba69ac3d15f986b6b5bc"],"3323":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\test_parents.txt","3a70dd01e8816cf32c12914ef7029fdab522cb62c19dde0d6d439c5af4b104f7"],"3324":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\receipt_bind_F01.txt","cb7b51dcba2cc0b8003637d3b3526a0531b495b16ea2bc4887ca1a41c267075a"],"3325":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\outer_parents.diff","10f82095e33af9a71f1a95ce9f903e13d05f56a0d888fa178a7621c8b140a8ca"]}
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
rc(3314)
def assigned(i,n):
    return ast.literal_eval(next(s for s in lines(i) if s.startswith(n+'='))[len(n)+1:])
check('same full payload',assigned(3222,'BUNDLE')==assigned(3321,'BUNDLE'),True)
check('recomputed hashes',{k:sha(v[0].encode()) for k,v in assigned(3321,'BUNDLE').items()},assigned(3321,'F_BUNDLE'))
r=json.loads(lines(3308)[5].split(' ',1)[1])
check('G01 handoff', [r['stage'],r['outer_rc'],r['process_rc'],r['status']],['G01',1,0,'existing_verified'])
check('no new ancestor',assigned(3321,'BOUND')==assigned(3293,'BOUND'),True)
check('part identity',assigned(3321,'G_PARTS'),r['parts_pin'])
check('source request',assigned(3321,'BOUND')['request'],pins['3222'][1])
check('root',assigned(3321,'CASE'),'DEV08_CAUSE28_R2')
c=ast.parse(lines(3321)[-2]).body[0].value.args[0]
check('authority',[c.func.id,c.args[4].id,len(c.args),len(c.keywords)],['main28','BUNDLE',6,0])
check('stage',[ast.literal_eval(c.args[j]) for j in [0,1,2,3,5]],['F01',3,[10752,21474836480,40000000000,500000000000],[0,0,0,0],{'G01':r['link']}])
check('template restored',sha(buf[3321].replace(r['parts_pin'].encode(),b'@G01_PARTS@').replace(r['link'].encode(),b'@G01_PROOF@')),lines(3323)[0].split()[-1])
check('denials','9 expected denials' in lines(3323)[-1],True)
check('pending','ADMIN_BOUND_PENDING_ISSUE' in lines(3324)[-1],True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
