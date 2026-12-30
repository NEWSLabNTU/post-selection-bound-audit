# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2800":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_I01.txt","09a68b4b007037ffaf5fc6becbcac197e24e14913809d22ac677c799c46f16be"],"2815":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_T01.txt","97caae37a69025f58c4c3f2438944ea4f10b4a692abbe4ae2f0001431051a200"],"2816":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\records\\receive_early_T01.txt","b877d7d659aac9260c71e6edf78f064c120eda35871aad890e806761616d27d8"],"2817":["cl1329_keyan11\\REPORT_T1_START_20261224.md","0ee000518075ba4186baa5ff3424458a56fd3753eaee41fface6b5cfb3f0c5d9"],"2818":["cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md","07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"],"2819":["cl1329_keyan11\\ndp_t1_prelaunch\\RELEASE_NDP_T1_FINAL03_20261224.md","2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0"],"2820":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\pc_receipt_trace_1228\\STOP_NDP_ORIGIN_TRACE_1228.md","4fcd644d7f14ab6c7ab586b7a1343e10da4eb9ef343a95d18cec37180d3d791d"],"2821":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\pc_receipt_trace_1228\\records\\STOP_LOCAL_IO.txt","c8684b0299a3d6609673e3978c251a6449711df5b3656f3c1a1a81c39d6ab254"],"2822":["cl_mainline_coord_resume_20261226\\takeover\\CLOSE_NDP_ORIGIN_TRACE_PC_20261228.md","f942483fd79c162f9c821cf809b31781c61583a053e1a15b16c508dd00a5cd07"],"2823":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CLOSE_NDP_ORIGIN_TRACE_PC_20261228.txt","3aa9e9d15dc21ce30177ac58ddb4f2bbfba6e341dbe8e0d16be21df3d4ab3fcd"],"2824":["cl1329_keyan11\\b2_1226\\pc_receipt_trace_1228\\TRACE_AB_NDP_PC_20261228_r2.md","ec9e2fde07443b2be38908622d83e579b766c04a852ea18117ec399c92a00900"],"2825":["cl1329_keyan11\\b2_1226\\pc_receipt_trace_1228\\CLAIMS_TRACE_AB_NDP_PC_20261228_r2.txt","20cfa8e4ba6f45bfc2338a998d2ffdfbc84ca1900cac8cbef39bd55934daf2a8"],"2826":["cl1329_keyan11\\ndp_t1\\r5\\kit05\\t1\\entry37.py","280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1"],"2827":["cl1329_keyan11\\ndp_t1\\r5\\kit05\\t1\\t1_run.py","f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806"],"2828":["cl1329_keyan11\\ndp_t1\\r5\\kit05\\t1\\t1_site.py","5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b"],"2829":["cl1329_keyan11\\ndp_t1\\r5\\kit05\\t1\\accept30.py","dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d"],"2830":["cl1329_keyan11\\ndp_t1\\r5\\kit05\\t1\\t1_judge_r2.py","14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484"],"2831":["cl1329_keyan11\\ndp_t1\\r4\\export\\ndpx3.py","0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f"],"2832":["cl_mainline_coord_resume_20261226\\takeover\\records\\trace28_first_diag_diff.json","a846f858c76c254545d165200858bf36000daf6e69ca6c2bbe5f31774d00966c"],"2833":["cl_mainline_coord_resume_20261226\\takeover\\records\\trace28_second.txt","ddb3a519c2b1c918eb4af856f6e12d410e7c17f4b143bd831460819dbc626689"],"2834":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\pc_receipt_trace_1228\\DENSE_CUSTODY_INDEX_1228.md","0b3e02c6c8d98806a44ce0d42a341471a0bfb694ef86b22a41d2070a45d3581a"],"2835":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\pc_receipt_trace_1228\\CLAIMS_DENSE_CUSTODY_INDEX_1228.txt","299956f06a6256db0e74cadee01da9f8805b7d2a582816c647732c9d921d2550"],"2836":["cl1328_wf_origin\\pc_receipt_trace_1228\\INDEX_WF_WOMD_PC_1228.md","bf8e21887d7b55b727b07e213dd127d13963af80899bfde457ab74f18a6dc76b"],"2837":["cl1328_wf_origin\\pc_receipt_trace_1228\\CLAIMS_INDEX_WF_WOMD_PC_1228.txt","a62a2eac4ea58a64a27174dbcda01d3c52639eac4df695469c74ea6ccd0efd3b"],"2838":["cl1328_wf_origin\\pc_receipt_trace_1228\\records\\first_error.txt","deefda53e9aba990945beeb9be42b8be6d28b38e40707ec642c8e1c7f330921b"],"2839":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\pc_receipt_trace_1228\\close01\\records\\scan.txt","4c641d405c621a34ca5ebab666fed636dd910e2ec34d7b8cb0968f87bc0d876d"],"2840":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\pc_receipt_trace_1228\\close01\\records\\run.txt","7e05a3e2f52c8147763109a1e85c93ce3f7e1a8112a5127d1d89e24a5a008d11"]}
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

for n in (2822,2824,2834,2836):rc(n)
def get(k,what):
    x,=[json.loads(l.split(' ',1)[1]) for l in lines(k) if l.startswith(what+' ')]
    return x
i,t,row=get(2800,'COMPLETE'),get(2815,'COMPLETE'),get(2815,'T3')
check('exit', (get(2815,'END_08')['rc'],lines(2815)[-2]),(0,'SSH_EXIT 0'))
check('received',lines(2816)[-1],'RECEIVED T01 rc=0 log='+pins['2815'][1])
check('parent',t['parent'],i['sha'])
check('indices',get(2815,'I01')['indices'],i['indices'])
check('checkpoint',t['checkpoint_sha256'],i['checkpoint_sha256'])
check('T3',row['sha'],t['summary'])
check('status',(row['workers'],row['repeat'],row['control'],row['support'],row['status']),([0,0],True,True,True,'invariant'))
for k,r in row['table'].items():
    n={'A':959,'B':3100}[k[0]]
    skip=3 if k=='A P2' else 0
    check(k,[r[x] for x in ('inputs','compared','skipped','changed','nonfinite')],[n,n-skip,skip,0,0])
for n in [2826,2827,2828,2829,2830,2831]:
    check('release '+str(n),any(pins[str(n)][1] in s for s in lines(2819)),True)
check('launch',any('#11469' in s for s in lines(2817)),True)
mark(2826,120,'result=self.host.accept(seed,receipt)')
for n,q in [(77,'previous=self.chain'),(85,'journal readback'),(308,'accepted-'),(309,'closed-'),(318,'dict(seed=s, private=h)')]:mark(2828,n,q)
mark(2827,403,'list(journal.stages)')
check('origin hold',('exit=1' in lines(2840)[-1],sha(buf[2839]) in lines(2840)[-1]),(True,True))
print('Existing administrative proof and code only, not real seed or journal verification.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
