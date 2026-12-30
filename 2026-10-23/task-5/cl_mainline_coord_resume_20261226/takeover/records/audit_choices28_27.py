# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2403":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],"2408":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],"2461":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_B10_CAUSE.md","8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693"],"2462":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_NEIGHBOURS.md","9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5"],"2717":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_B3_SPEED_SYNTH_20261226.md","38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d"],"2718":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_B3_SPEED_SYNTH_20261226.txt","15467cf0aad6e50bdfccd09b4ecfae4fdad7fe32fce0687e89d8c795016e2d9c"],"2836":["cl1328_wf_origin\\pc_receipt_trace_1228\\INDEX_WF_WOMD_PC_1228.md","bf8e21887d7b55b727b07e213dd127d13963af80899bfde457ab74f18a6dc76b"],"2837":["cl1328_wf_origin\\pc_receipt_trace_1228\\CLAIMS_INDEX_WF_WOMD_PC_1228.txt","a62a2eac4ea58a64a27174dbcda01d3c52639eac4df695469c74ea6ccd0efd3b"],"2905":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_T01_P01_B01.md","0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"],"2906":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_T01_P01_B01.txt","69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d"],"3027":["cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_HQ_EVIDENCE_R2_20261226.md","8906ea903a626debc289cd80dc3d9025830d007de9005e695d2d6bdfa37d3247"],"3036":["cl_mainline_coord_resume_20261226\\takeover\\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md","048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"],"3037":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt","3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"],"3050":["cl_mainline_mtr_nuplan_dev_20261226\\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md","c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"],"3051":["cl_mainline_mtr_nuplan_dev_20261226\\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt","5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"],"3066":["cl_mainline_coord_resume_20261226\\takeover\\PREP_DEV0607_LAST_MILE_PC_20261228.md","60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4"],"3067":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt","35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b"],"3068":["cl_mainline_mtr_nuplan_dev_20261225\\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md","a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d"],"3070":["cl_mainline_coord_resume_20261226\\takeover\\records\\placement28.json","4922e30d35226aa07fd04e4a33a2ed9109604deee92bebf3485c64d8fdbdda6d"],"3071":["cl_mainline_coord_resume_20261226\\takeover\\WF_WOMD_INDEPENDENT_PART_PC_20261228.md","f1d8125a1b5f67359e20bb43762bce9e37b7de3b4b0f0958c486292c2d48107b"],"3072":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF_WOMD_INDEPENDENT_PART_PC_20261228.txt","9226d9b84601e03a2d7b8ff3a66d90d3b6056f44d953fb71890e67615506fe10"],"3073":["cl_mainline_coord_resume_20261226\\takeover\\records\\followup28.json","852c347ad6d8238cb9519545424292db9b6d413c779e6d56a70d6ec36eecf3da"]}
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

for k in [2905,3066,3071,3050,3036,2717,2836]:rc(k)
s=lines(2408)
check('original 08 report',s[1].split()[-1],pins['2403'][1])
check('original 08 gate',s[-1],'RESULT: PASS')
x=json.loads(buf[3073])
for name,owner in [('wf241',x['order']),('nu118',json.loads(buf[3070])['nu118'])]:
    s=json.loads(owner['sent'][0]['text'])
    v=x['latest'][name]
    check(name,(s['threadId'],s['turnId']),(v['thread'],v['turn']))
for seed,project in enumerate(['cl182_seed1','cl152_seed2','cl167_seed3']):
    for col,table in enumerate(['T1_B1.csv','T3_B4.csv']):
        j=69+2*seed+col
        mark(3027,j,project)
        mark(3027,j,table)
mark(3027,39,'两条带不能相减')
for i in range(5):mark(2403,61+i,'|F'+str(i+1))
mark(2403,68,'2,238')
mark(2403,73,'6 个都满足')
mark(2403,98,'08 要另签')
mark(2905,42,'首选变化 6 个')
mark(2905,42,'hold')
mark(3050,25,'两种写回对照两遍相同')
mark(3068,40,'以正式账为准')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
