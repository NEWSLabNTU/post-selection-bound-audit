# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3321":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh","0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1"],"3326":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\access_note_28_01\\records\\attest.post","100300c7eaa6167fad7af02e15a66c65f893569e2e1c9e7da33a2b7a8cf54c8c"],"3336":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_FORWARD08_20261228_r3.md","5d01105a1c3594e575859edea6e6667c61b2e490f25d95e8378b125d7f1eedcc"],"3337":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_FORWARD08_20261228_r3.txt","ce8d54973581f617302cc97842ef7448c2ee6a51c65b414f6d51502a09991cbf"],"3341":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\custody38\\HANDOFF_WF241_CUSTODY_PC_1228.md","2be3c68f45f27860752fb762da1396b565729a047d6879f2502cc630b39d4b7d"],"3342":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\custody38\\CLAIMS_HANDOFF_WF241_CUSTODY_PC_1228.txt","3ae35dd82a77db94bdd1b410373204a42088e51d1962f7f8b0ac8146f3f60da5"],"3343":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\custody38\\WRAPPER38.diff.txt","40cc8391f32efde3e31f2b7b125576ec664bb56d1c2e1118f431d463713665b1"],"3344":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\custody38\\flow38.py","26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607"],"3345":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\custody38\\records\\boundary.txt","fcda9fcf47ec641a870ffc48b383aea2c5f22ccdbd3385f1881a94251cdea040"],"3346":["cl_mainline_coord_resume_20261226\\takeover\\WF241_LOCAL_CUSTODY_TEST_20261228.md","d1374d3f0dff7b40e3a4bc658c5a25ad834a502c6ef1c46de09eb97c119fe655"],"3347":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF241_LOCAL_CUSTODY_TEST_20261228.txt","ec465fcf11bc5be2ebb6e693cc314d7430a0521e55830f874c44110272caac03"],"3348":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\records\\step0_m.txt","9242c3e9939375292ef2f47ce98b877557955b3969512296cb7c906b3277a576"],"3349":["cl_mainline_coord_resume_20261226\\takeover\\records\\f_after28.json","033f7cb2389591bb94b6fef367c7618cd57beb23baaf975a5542ecd9bfc75e4f"]}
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

for i in (3336,3341,3346):rc(i)
for s in ['gate SUMMARY entries=82 refusals=0','gate SUMMARY bound=20 refusals=0','gate RESULT: PASS','station write count observed= 0 expected= 0','HOLD for independent release']:
    check(s,s in buf[3326].decode('utf8'),True)
z=json.loads(buf[3349])
for a,b in [('nu','releaseF'),('wf','wfrelease')]:
    check(a+' sender',[z[a]['thread'],z[a]['turn']],[z[b]['threadId'],z[b]['turnId']])
check('WF limitations','trusted_original_context_38' in buf[3343].decode() and b'def trusted_original_context_38' not in buf[3344],True)
p=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt')
with p.open(encoding='utf8') as f:t=[f.readline().strip() for _ in range(9)]
check('F01 request',t[2],'SCRIPT_SHA256 '+pins['3321'][1])
check('request in order',pins['3321'][1] in buf[3336].decode('utf8'),True)
check('original log',p.name in buf[3336].decode('utf8'),True)
plan=json.loads(t[6].split(' ',1)[1])
check('schedule',[plan['stage'],plan['workers'],plan['required']],['F01',3,[10752,21474836480,40000000000,500000000000]])
check('begin',t[8].split()[0],'BEGIN')
check('stage',json.loads(t[8].split(' ',1)[1])['stage'],'F01')
for i in [0,5,7,8]:print(i+1,t[i])
print('First 9 lines only. Not a final receipt.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
