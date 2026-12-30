# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2538":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],"2539":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\PLAN_DEV08.txt","cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de"],"2541":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\tests_posix08.py","5d30066374f3662e1a9af090521d0c4c5360d918e50880ea7826bf3f5eda0f9e"],"2542":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\records\\test08.txt","ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3"],"2544":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\records\\pack08.txt","c3c6db0ace05a687604d1bc45ca58964246b5a155de41abd93fb6ac005c10eea"],"2545":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_I01.sh","86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"],"2546":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_T01.sh","9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83"],"2547":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_B01.sh","416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"],"2548":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_P01.sh","a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9"],"2559":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_desk_27.py","0b88f36bf31a8de5ecd68bd8ddbf12d68e734c117615e234b45e53f74a57344e"],"2560":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_desk_27.txt","e8ee2abc2c83b17b5337e1916fdfd744858370b2baa35336cfe2fa47de2fbeea"],"2566":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_I01_20261228.md","05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513"],"2567":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_I01_20261228.txt","acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024"],"2570":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_FOLLOW_20261228_r3.md","48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb"],"2571":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt","360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4"],"2573":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_start_28.json","13fbb9f73e23c54f6a301581a0103c20c71c299daa0179a6bc9ba2b04bbe12ab"],"2574":["cl_mainline_coord_resume_20261226\\takeover\\records\\follow08_ack_28.json","9eaada099924d090c3071244fa42c0b4577b2cfcf418b983c9823cb6d1b88c0c"],"2578":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_start_ticks_27.py","10927ead154d84c9e5489481c55c65178fa773ac655179454180c02cbce1ae8b"],"2579":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dev08_start_ticks_27.txt","e207652529afa79b7319078e090654e1405a00c6bce9dce7d9f83948e72a75af"],"2584":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],"2585":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"]}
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
rc(2584)
rc(2566)
rc(2570)

refs=[s.split(' | ') for s in lines(2584) if re.match(r'^C\d+ \| ',s)]
check('count',(len(refs),len(set(row[0] for row in refs))),(137,137))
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

for i in [2545,2546,2547,2548,2538,2542,2566,2567,2570,2571]:
    check('matched original '+str(i),pins[str(i)][1] in buf[2584].decode('utf8'),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
