# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2403":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],"2408":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2429":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_SCORE_GATES.md","060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a"],"2430":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_T124.md","b8d20cb6b9fe0e7a8ad3b8723737bcd7a8cf6f666809d8945e8ded458ccf11de"],"2431":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_T3.md","903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1"],"2432":["cl1332_mtr_nuplan_118\\exec\\score_gates\\chain_gates.sh","ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657"],"2433":["cl1332_mtr_nuplan_118\\exec\\score_gates\\t124_mtr.py","b83c2d868c120d01a6235f6e386c22cdadacfb860b56e2a5f033804a8fbd81c3"],"2439":["cl1332_mtr_nuplan_118\\exec\\report_s08\\DIGESTS_S08.txt","b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca"],"2447":["cl1332_mtr_nuplan_118\\exec\\kit08\\full_compare_r2.py","0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b"],"2448":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\packing.py","6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457"],"2449":["cl1332_mtr_nuplan_118\\exec\\score_gates\\packing_parallel.py","88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86"],"2450":["cl1332_mtr_nuplan_118\\exec\\score_gates\\compare_packing.py","cf449708b7431159d355513524fef12ba30075a7eddb9743f547579db527bf30"],"2455":["cl1332_mtr_nuplan_118\\exec\\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md","66124535465b07008b756a505c72d20472b79a1ad79f4db2cc7c42ee20f64771"],"2456":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.txt","55ff1634b7efdedd59bdebe32c79f49719bd9c1b2b9aa26969071f464e00003b"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2458":["cl1332_mtr_nuplan_118\\exec\\score_gates\\make_receipts_mtr.py","b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"],"2459":["cl1332_mtr_nuplan_118\\exec\\score_gates\\t3_mtr.py","bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f"],"2460":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ties_mtr.py","9ff73d4160801a5e3efdbc9d1a221e383f973020ed6df8937f28cc8abd7d39d9"],"2461":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_B10_CAUSE.md","8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693"],"2462":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_NEIGHBOURS.md","9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5"],"2463":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\ledger_4090_s08_pc.py","468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262"],"2464":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\prod_certificate_s08.json","511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c"],"2465":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\prod_formal_s08.json","2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f"],"2466":["cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"2467":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_01.txt","87512c7f592e60de35866f674874ac42904860529abff0d39a1f2847c6717420"],"2468":["cl1332_mtr_nuplan_118\\exec\\score_gates\\remote\\START_T124_r1.sh","be140fabb904236cbbc08e84d1902338bceb4500a1f23b7aa05cdd1ab9e58dff"]}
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

rc(2420);rc(2455)
d=lines(2439)
raw=json.loads(lines(2467)[9].removeprefix('T124 '))
check('historical program',raw['program_sha256'],pins['2433'][1])
check('historical input-only T124',[raw[k] for k in ['status','labels_read','windows','actions','T1_windows_equal','T2_not_restored','T4_actions_wrong','T4_windows_ids_ok']],['pass',False,100,146358,100,0,0,100])
for i,k,off in [(2465,'formal',1),(2464,'certificate',5)]:
    a=json.loads(buf[i])
    check(k+' job digest',d[off+2].split()[0],pins[str(i)][1])
    check(k+' program',d[off+3].split()[0],pins['2463'][1])
    check(k+' scope',[a['seed'],a['checkpoint_sha256'],a['windows_jsonl_sha256'],a['packing'],a['windows_total'],a['selection']],[20261008,d[9].split()[0],raw['windows_sha256'],k,2915,'all'])
    print(k,'ledger/header references',d[off],d[off+1])
check('separate ledgers',d[1].split()[0]!=d[5].split()[0],True)
mark(2466,369,'每个种子的最终 checkpoint')
mark(2466,373,'每个种子的最终 checkpoint')
mark(2466,383,'T3 的差异不阻塞打分')
mark(2459,124,'R0prime');mark(2459,125,'959');mark(2459,125,'3100')
mark(2457,269,'top1_same');mark(2457,277,'base_differs_from_certificate');mark(2457,278,'over_line')
mark(2458,39,"b10['status'] == 'pass'");mark(2458,39,'3200')
mark(2447,95,'windows_above=above');mark(2448,66,'DIFFERENCES.jsonl');mark(2448,75,'input_sha256=input_hash');mark(2448,80,'differences_sha256')
print('scope: administrative and local inputs only. No live check of the code, editor, list or data and no assessment of actual seed-08 checks.')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
