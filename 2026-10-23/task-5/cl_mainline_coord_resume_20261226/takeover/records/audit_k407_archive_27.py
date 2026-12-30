# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2426":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"2434":["cl829_mtr_formal_training_entry\\exec\\eval_4090_production_20261212\\tools\\compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"2435":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\s07_checks_wait_02.txt","465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a"],"2475":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\k407.py","b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab"],"2491":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.sh","c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b"],"2494":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\requests07\\K407_C01.sh","077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff"],"2500":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_sources_27.py","6dbda7f44bb0ff635421a1105b06e4ced8e12ee6e52dca6d4b4325776c433d0c"],"2501":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_sources_27.txt","107314a93ffa3cf191ddd977aeb614a967db71a0b337ba112fc1e25cd5857dcd"],"2502":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\PLAN_K407.txt","b2214dfecfa502f531314ff5b79817227a0cb50d46e682bc4f8b1c268534f5a2"],"2503":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\test07.py","62cb1b5860eb510082548e55514c18a93a26712ad87f756fb5e3023a16e0fb6f"],"2504":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\records\\test07.txt","a77f2ff5ce58178c733e26cc2351fbb6a3e939976b20cdacd491a80fe51e1d28"],"2507":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_K407_118_TWO_PACKINGS_20261227_r2.md","3af171767e311251ace6e8f44f49c830eaa40352d37dfb6719e1d283b95afddf"],"2508":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt","34a7e23a3fc204db7735a51049527a88ad775792a650e5db9a1a5c570b0f6015"],"2510":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\k407_118_F01.txt","484c11c647af20c0f42c2db1ff791eabe58c20d5af72956248b66d5c81a371aa"],"2511":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_ret_F_27.py","3f3bef497ad5d7d878c15b5afb56f47f6f8e733e1e083678232c2bfbea22104b"],"2512":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_ret_F_27.txt","ddb1eca6a93557e029e47e2e1aeec843813c383ec122e0ed85cad636ef0db225"],"2513":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\REPORT_K407_118.md","a4ffabfd77b0ab2c9507cc4cd45bd5d85f59051b7051e4b438fd92fe2e982001"],"2514":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\CLAIMS_REPORT_K407_118.txt","c83e469e3376892666b787a46e65d9c375b503ff788c194fa2f99dfbdcbe98cd"],"2515":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\records\\receive_F.txt","de146c83a34dce3e9f5aa0d1a6d836c6236aa9d0aa7cc41a8fd260a00f8365bc"],"2516":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\records\\receive_C.txt","e68c89935ec88bb838ad1ed9b6e65192f031aae63bdae71d21972c5f4a7b4b3d"],"2517":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\records\\basis7run.txt","b9cdb07b5b5a7c9d816645471759b9347d4015077c5ad30c2a3b97102e2e0744"],"2520":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\k407_118_C01.txt","94c0aec1247678bb46204af2fb3d866c84bc21e4e175228a4a5463f645d45a72"],"2521":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_ret_C_27.py","c48d9b413615a6eae5fa5fa3ff90b5deae2b8b52a367880560a3788d1c378bfb"],"2522":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_ret_C_27.txt","14d5dfffed6e35238560dbd6206f11dcb6ab747b2e404204d28e392bcb39099b"]}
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

import re
rc(2507)
rc(2513)
refs=[s.split(' | ') for s in lines(2513) if re.match(r'^C\d+ \| ',s)]
check('count',(len(refs),len(set(row[0] for row in refs))),(107,107))
root=Path.cwd().resolve()
for row in refs:
    cid,mode,name=row[:3]
    if not name.startswith('T5\\'):raise SystemExit(3)
    path=Path(name[3:]).resolve()
    if root not in path.parents:raise SystemExit(4)
    raw=path.read_bytes()
    if mode=='sha':check(cid,sha(raw),row[3])
    elif mode=='line':
        if not row[4].startswith('contains "') or not row[4].endswith('"'):raise SystemExit(5)
        check(cid,row[4][10:-1] in raw.decode('utf-8-sig').splitlines()[int(row[3])-1],True)
    else:raise SystemExit(6)
for k,tag,i,orig,mem in [(2510,'F',2515,2491,18985),(2520,'C',2516,2494,19209)]:
    check('signature',sha(buf[k]) in lines(i)[0],True)
    mark(i,2,'observed 0 expected 0')
    check('terminal',lines(i)[-1],'PASS '+tag+' only')
    mark(k,3,sha(buf[orig]))
    mark(k,5,str(mem)+' MiB')
    d=json.loads(lines(k)[8].split(' ',2)[2])
    check('same ledger',d['ledger'][0],d['ledger'][1])
    check('distinct headers',d['header'][0]!=d['header'][1],True)
for i in (2501,2512,2522):check('prior review',lines(i)[-1],'RESULT: PASS')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
