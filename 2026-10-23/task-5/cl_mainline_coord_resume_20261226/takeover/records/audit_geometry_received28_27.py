# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2048":["cl776_server118_survey\\exec\\records\\known_hosts_118_ed25519","af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2463":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\ledger_4090_s08_pc.py","468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262"],"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3251":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01.txt","7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b"],"3257":["cl_mainline_coord_resume_20261226\\takeover\\PREP_RECONCILE_G01_PARENTS_20261228.md","b75366c5aa94849769066e36c69032beada3164dee74f2afd23c40c5d8ff3c1d"],"3258":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_RECONCILE_G01_PARENTS_20261228.txt","dcffd052f43423ba9c8954e1420be5d6fc7c519000ff4cfbb11d7efb63ba7ae3"],"3278":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_starts28_27.txt","c0e99481b92225578ee298585722e005b15dbb7495f69fd002225cf2705ea186"],"3293":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\READ_EXISTING_G01.sh","8de91573c1876499781ea63c1f9aa7e47b2117eea28cec68968a7c452f63992d"],"3294":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PLAN_EXISTING_G01.txt","8f9212114a4b7fa57799363397c1cd3659f04e34e7f5493c6b39463e449e2157"],"3295":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\test_existing.txt","3b7a293b6e5cf5613f21bdcb64f7f1487fab2c76a451c84eb742bef58a222aa5"],"3297":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\build_existing.py","4b90546d493582672805137635d99328fcab04266f7b85334867f9db12310f35"],"3298":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\existing_g01.py","93969403e9e976b1279306e8600330b012b82610ee28194272fc845cfbcbc221"],"3299":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\test_existing.py","4473997b436636622745bd1ac7739166679294e05f7736a63844c48dff897996"],"3300":["cl_mainline_coord_resume_20261226\\takeover\\READ_118_G01_EXISTING_ONLY_20261228.md","e827c80d8b88e1183b8e58ea132db3442e3a95ae0f35dbaaa732c01f787d9e67"],"3301":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_READ_118_G01_EXISTING_ONLY_20261228.txt","0ab236c2f26ad108a1c70614d0e75249332e4312c794fa95c835ab4efcacc752"],"3308":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01_reconcile01.txt","e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2"],"3309":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\step0_existing_order.txt","04a7c140df581e403d3479b7b77043e5e593b302e939c9c0c07bb28d6e994845"]}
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

import ast,re
rc(3257);rc(3300)
m=ast.literal_eval(next(x for x in lines(3293) if x.startswith('BOUND='))[6:])
check('R2 and first failure',[m['request'],m['record']],[pins['3222'][1],pins['3251'][1]])
check('sources',[m['source']['case'][x] for x in ['model_program','gate','group','stamped_by']],[pins['2463'][1],pins['2457'][1],'DEV08_CAUSE28_R2','G01'])
check('paths',len(set(m['paths'].values())),14)
for key,v in m['source']['sources'].items():
    check(key,ast.literal_eval(lines(3222)[281].split('=',1)[1])[key][1],v)
check('orders',m['source']['case']['orders'], m['source']['cmd'][m['source']['cmd'].index('--orders-sha')+1])
check('time bounds',[m['begin'],m['child_end']],[json.loads(lines(3251)[i].split(' ',1)[1])['when'] for i in (8,9)])
check('old return',lines(3251)[14],'SSH_EXIT 1')
check('new request',lines(3308)[2],'SCRIPT_SHA256 '+pins['3293'][1])
r=lines(3308);check('new return',[len(r),r[4],r[5].split(' ')[0],r[8]],[10,'1','G01_RECONCILE','SSH_EXIT 0'])
f=json.loads(r[5].split(' ',1)[1]);check('exact fields',sorted(f),['link','outer_rc','parts_pin','process_rc','stage','status'])
check('content',[f[x] for x in ['stage','status','process_rc','outer_rc']],['G01','existing_verified',0,1])
for x in ['link','parts_pin']:check('binding '+x,bool(re.fullmatch('[a-f0-9]{64}',f[x])),True)
print(r[0],r[9],r[5])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
