# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2403":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],"2408":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],"2418":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_two118_owner_27.py","3d75894ff4108eb939d7e2aa2be1be60a6bb0c3339611be6fd766444c7718074"],"2419":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_two118_owner_27.txt","a1a5ece525ad62fbe5f938838a9ab65409af7a188547d236c55b6f82049ab104"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2439":["cl1332_mtr_nuplan_118\\exec\\report_s08\\DIGESTS_S08.txt","b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca"],"2469":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_scope_27.py","21a70c32d1d3863110eb5a635aed85173d299930eb8c3396f35d3e9437c9288d"],"2470":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_scope_27.txt","22d1fcbf19c9dbe67b20e70ba5df620d462ef5328a1a931dc020eb137ba52b55"],"2513":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\REPORT_K407_118.md","a4ffabfd77b0ab2c9507cc4cd45bd5d85f59051b7051e4b438fd92fe2e982001"],"2514":["cl1332_mtr_nuplan_118\\run_k407_118_pc01\\CLAIMS_REPORT_K407_118.txt","c83e469e3376892666b787a46e65d9c375b503ff788c194fa2f99dfbdcbe98cd"],"2523":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_archive_27.py","f1a8a513611aa2a18707809908f513a254faf509a5d1056ea0e647c2621d30a2"],"2524":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_archive_27.txt","79e708fb5a1c05ebe3b6a4f690dee67a8b61cc166121bdba458517d494883630"],"2525":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_K407_118_20261228_r2.md","0321b1d54e555a3010fc4a1f985521f428089cc4bccea629b8ee0d0a16d5d3fb"],"2526":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_K407_118_20261228_r2.txt","b5039c77befdc6dcaa468156126637b506bcb61fc62adb6adec59bc8925806a9"],"2538":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],"2539":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\PLAN_DEV08.txt","cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de"],"2542":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\records\\test08.txt","ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3"],"2544":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\records\\pack08.txt","c3c6db0ace05a687604d1bc45ca58964246b5a155de41abd93fb6ac005c10eea"],"2545":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_I01.sh","86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"],"2546":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_T01.sh","9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83"],"2547":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_B01.sh","416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"],"2548":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_P01.sh","a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9"],"2559":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_desk_27.py","0b88f36bf31a8de5ecd68bd8ddbf12d68e734c117615e234b45e53f74a57344e"],"2560":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_desk_27.txt","e8ee2abc2c83b17b5337e1916fdfd744858370b2baa35336cfe2fa47de2fbeea"],"2566":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_I01_20261228.md","05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513"],"2567":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_I01_20261228.txt","acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024"],"2570":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_FOLLOW_20261228_r3.md","48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb"],"2571":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt","360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4"],"2573":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_start_28.json","13fbb9f73e23c54f6a301581a0103c20c71c299daa0179a6bc9ba2b04bbe12ab"],"2574":["cl_mainline_coord_resume_20261226\\takeover\\records\\follow08_ack_28.json","9eaada099924d090c3071244fa42c0b4577b2cfcf418b983c9823cb6d1b88c0c"]}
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

from datetime import datetime
for i in [2192,2400,2420,2513,2525,2566,2570]:rc(i)
prefix=json.loads(buf[2573])
a=prefix['lines_1_9']
check('origin',prefix['log'].split('\\')[-1],'dev08_118_I01.txt')
check('start',a[0].split()[0],'PC_START')
check('script',Path(a[1].split(' ',1)[1]),Path(pins["2545"][0]).resolve())
check('request digest',a[2],'SCRIPT_SHA256 '+sha(buf[2545]))
check('seq',[l.split()[0] for l in a[5:]],['REQUEST','SPACE','REUSE','BEGIN'])
q,s,t,b=[json.loads(z.split(' ',1)[1]) for z in a[5:]]
check('seed-stage',(q['seed'],q['stage']),(20261008,'I01'))
def tick7(raw):
    import re
    m=re.fullmatch(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})\.(\d{1,7})([+-]\d{2}:\d{2})',raw)
    if not m:raise ValueError('timestamp format')
    return int(datetime.fromisoformat(m[1]+m[3]).timestamp())*10000000+int(m[2].ljust(7,'0'))
check('prior',tick7(a[0].split()[1]) < tick7(prefix['observed']),True)
for term in [q['checkpoint_sha256'],t['windows_sha'],t['list_sha']]:check('bound:'+term,term in buf[2538].decode(),True)
check('volume',s['required'],[40000000000,500000000000])
check('space',len(s['observed'])==2 and all(x>=y for x,y in zip(s['observed'],s['required'])), True)
check('first',b['step'],'index_formal')
handoff=json.loads(buf[2574])
check('order',handoff['order'],pins['2570'])
check('receipt',handoff['receipt'],pins['2571'])
check('role',handoff['ack']['thread'],'01a2374b-9adf-7122-8e4f-82852e1ca366')
print('I01 START ONLY, FOLLOW ACK ONLY')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
