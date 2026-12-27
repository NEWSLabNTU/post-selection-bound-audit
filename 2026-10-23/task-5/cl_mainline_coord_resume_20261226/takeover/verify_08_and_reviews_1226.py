"""Check public program references and already received administrative data. No new observation."""
import hashlib,json
from pathlib import Path
t=Path(__file__).resolve().parents[2]
def ck(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if not (type(x) is type(y) and x==y):raise SystemExit(2)
src={"1":["cl_mainline_coord_resume_20261226\\takeover\\NOTE_NUPLAN_RETURN_TEST_20261226.md","579e04861116879bfa28db60f7eafb802d2dfc699d9495287a21f8a8b328a283"],"2":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NOTE_NUPLAN_RETURN_TEST_20261226.txt","d2e5c8b6c2536f3e7c51f4d966d62225ce0424679c5adad50eb2a0863381bb53"],"3":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26145203.txt","ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801"],"4":["cl1332_mtr_nuplan_118\\return26_codex02\\REPORT_NUPLAN_RETURN_20261226_r2.md","d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902"],"5":["cl1332_mtr_nuplan_118\\return26_codex02\\CLAIMS_REPORT_NUPLAN_RETURN_20261226_r2.txt","c9fed611a552e6ce11f1d11562b1181bc3330269eae3174d5f51eae2a523ee8b"],"6":["cl1330_keyan10\\wf\\approval22\\addenda\\after_host22.py","93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d"],"7":["cl1330_keyan10\\wf\\approval22\\addenda\\after_host22_test.py","949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0"],"12":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_cert08_after_26141049.txt","a95db40c64740ae6fae8b07d1f41547475a0fccecb2e949473742334062ba119"],"15":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26143149.txt","e2b13575680ea011f132bd9cc63dade8f15a9eadd1ea5b9fc8a4a824fb66a7dd"],"31":["cl_mainline_private_20261226\\review_supp02\\r2\\REVIEW_GATE_QMIN_20261226.md","0acae6a40b1c787f88588901364e2c6b18a14d7fb546277c16694c68c4bfd40f"],"32":["cl_mainline_private_20261226\\review_supp02\\r2\\CLAIMS_REVIEW_GATE_QMIN_20261226.txt","f616db23058f05b9fdd7bdd10e06525933e891ec91afa3d958638b673da9ef41"],"35":["cl1330_keyan10\\wf\\approval22\\calibration_pc01\\flow.py","d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee"],"36":["cl1328_wf_origin\\nuplan_donor_pc22\\calibration_v1\\three.py","5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2"],"37":["cl1332_mtr_nuplan_118\\return26_codex02\\records\\later.txt","55624b8144b279aabc9fc5755cb1f42e7996971a107b131cee39b031d8b9b2ab"]}
def read(i):
    name,digest=src[str(i)]
    b=(t/name).read_bytes()
    ck('source '+str(i),hashlib.sha256(b).hexdigest(),digest)
    return b.decode('utf-8-sig').splitlines()
for i in (1,4,31):
    read(i)
    cl=read(i+1)
    ck('draft hash',('draft sha256 after fill: '+src[str(i)][1]) in cl,True)
    ck('receipt',cl[-1],'RESULT: PASS')
    ck('flags','flags: 0' in cl,True)
p=read(12)
for k in ['2026-12-26T01:20:54+08:00 end prod_formal_s08 rc 0','2026-12-26T14:07:44+08:00 end prod_certificate_s08 rc 0']:
    ck(k,p.count(k),1)
u,v=read(15),read(3)
for lines in (u,v):
    for stamp in ['2026-12-26T01:36:43+08:00 prod_formal_s08 READBACK_EXIT 0','2026-12-26T14:19:18+08:00 prod_certificate_s08 READBACK_EXIT 0','2026-12-26T14:19:58+08:00 full start']:
        ck(stamp,lines.count(stamp),1)
for stamp in ['2026-12-26T14:38:26+08:00 FULL_EXIT 0','2026-12-26T14:51:57+08:00 PART_00 exit 0 waits 0 failures 0','2026-12-26T14:51:57+08:00 PART_01 try 0 listed 245 companions 490 estimate 1506 s']:
    ck(stamp,v.count(stamp),1)
ck('comparison count',sum(x.startswith('FULL {') for x in v),1)
row=json.loads(next(x[5:] for x in v if x.startswith('FULL {')))
for k,expected in dict(actions=2563170,windows=2915,all64_above_1mm=2238,kept_above_1mm=139,top1_above_1mm=36,top1_changes=6,top1_same_number_above_1mm=30,labels_read=False).items():ck(k,row[k],expected)
for k,prefix,pack,count in [('a','a477d4be81d4','formal',128),('b','f28e461a1691','certificate',1)]:
    ck('ledger and batch '+k,[row[k]['ledger'][:12],row[k]['packing'],row[k]['batch']],[prefix,pack,count])
read(6)
ck('pinned helper',src['6'][1] in read(7)[18],True)
ck('no forced replacement in old best','best=np.full(len(targets),jc)' in read(36)[201],True)
ck('cal4','cal4' in read(35)[121],True)
read(37)
print('Latest examined 14:52:13 +08, PART_01 launch only, no ruling inferred')
