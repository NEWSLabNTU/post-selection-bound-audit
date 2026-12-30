# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2461":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_B10_CAUSE.md","8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693"],"3354":["cl_mainline_coord_resume_20261226\\takeover\\ACTIVE_GAPS_HANDOVER_R2_20261228.md","4df92e7cf400804ed2c3fb2c9e020fbc3743dcc9bfdc1ae243805b945fb93dc3"],"3355":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ACTIVE_GAPS_HANDOVER_R2_20261228.txt","66437ed16b693765f694f0c59404e6cf9bdb28146c91393c0b57b49e99fbd622"],"3356":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"3365":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\READ_D01_FLAGS.sh","247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b"],"3377":["cl_mainline_coord_resume_20261226\\takeover\\READ_118_D01_RULES_20261228_r2.md","1cc46c2b9a61040173745190a86458767224a0b6c042c65a05dcc7cef15bca05"],"3378":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_READ_118_D01_RULES_20261228_r2.txt","4b321fd12d1e4f62363cbbd52cd9c37c97e06ef4dc8496a25c21aa7586be96e3"],"3379":["cl1328_wf_origin\\custody_probe39\\HANDOFF_WF241_LOCAL_CUSTODY_1228.md","661b4a74b9eded021b5f006cd2933b6564fbf9bd9b179f63d511b6dc14f0f06a"],"3380":["cl1328_wf_origin\\custody_probe39\\CLAIMS_HANDOFF_WF241_LOCAL_CUSTODY_1228.txt","fedac32288d67a2dde3a0b4f10e79b1dabc09348a62dd76216341047f435d699"],"3381":["cl1328_wf_origin\\custody_probe39\\records\\parent.txt","a38b861b5b2dc43a8d24f72d960015773bd15ab5a2de7ddb8a534e091eba5fe1"],"3382":["cl1328_wf_origin\\custody_probe39\\records\\handles.txt","c3e3e36fae993a13fe52047498eb80112f5f1375170ff449a7582982824b7e11"],"3383":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01_flags01.txt","707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea"],"3384":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\records\\receive_flags.txt","db0c4d9e1cc17877a70e1546e7462f0dad13ee3036b0b4a4f035308148152ddd"]}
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

rc(3354)
rc(3377)
rc(3379)
mark(3381,4,'"delete_self":true')
mark(3381,4,'"delete_child":false')
check("risk",lines(3381)[-1].startswith("HOLD depth=0"),True)
check("same six","all six identities pre/post expected True observed True" in lines(3382),True)
check("readback",sum(l.startswith('retained bytes ') for l in lines(3382)),5)
check("worker","worker raw exit 0 stdout bytes 0 stderr bytes 0" in lines(3382),True)
check("expected holds", [x in buf[3382].decode('utf8') for x in ['observed HOLD_OBJECT','observed HOLD_INNER','observed HOLD_PARENT']], [True]*3)
check("fixture only",lines(3382)[-1],"PASS local fixture only")

q=lines(3383)
check("stdout narrow",len(q),10)
check("D01 verdict call", q[2], "SCRIPT_SHA256 "+pins['3365'][1])
check("remote exit", q[8],"SSH_EXIT 0")
check("wrapper",lines(3384)[0],"wrapper observed 0 expected 0")
check("channel",q[5].split(' ',1)[0],"D01_FLAGS")
r=json.loads(q[5].split(' ',1)[1])
check("fields",sorted(r),['rules','stage','status'])
check("stage",[r['stage'],r['status']],['D01','verified_stop'])
check("names",list(r['rules']),['D1','D2','D3','D4'])
check("bool",all(type(x) is bool for x in r['rules'].values()),True)
check("overall",all(r['rules'].values()),False)
check("bound receipt",pins['3383'][1] in buf[3384].decode(),True)
check("stopped ancestor",json.loads(lines(3356)[10].split(' ',1)[1])['proof'] in buf[3365].decode(),True)
print('source',pins['3383'][0],q[0],q[-1])
for k,v in r["rules"].items():
    print(k, 'observed',v,'expected for pass',True,lines(2461)[7+int(k[1])])
print('Receipt only. No acceptance of D01, B01, P01 or N decisions.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
