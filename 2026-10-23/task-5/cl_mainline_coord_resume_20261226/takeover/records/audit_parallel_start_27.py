# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2538":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],"2545":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_I01.sh","86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"],"2566":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_I01_20261228.md","05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513"],"2567":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_I01_20261228.txt","acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024"],"2570":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_FOLLOW_20261228_r3.md","48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb"],"2571":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt","360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4"],"2590":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_parallel_28.json","2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de"],"2591":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_PARALLEL_20261228.md","ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d"],"2592":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt","643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3"],"2593":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_schedule_27.py","4e8cd73dbe07be0c05c56097f256f9aafee879401fd1ea9f0f58ded2e6171f92"],"2594":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_schedule_27.txt","81aa9c2d7b522e070e25dedb48e19ff6f67b1e17c2eb5dd1c9eaa093cacf13e6"],"2595":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_PARALLEL_20261228_r3.md","705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c"],"2596":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt","f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd"],"2600":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_index_formal_prefix_28.json","cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc"],"2601":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\parallel_entry.py","7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc"],"2602":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_T01.sh","8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617"],"2603":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_P01.sh","229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226"],"2604":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_B01.sh","4805d87660cbe5ff155ef6fc7b007f4324d232a2321c93f78d03c391df404a34"],"2605":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_partial_27.py","86aec639996f43820d68fb34926b84082c0097babb1d63ec20e63aec8bfbefd8"],"2606":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\PLAN_28.txt","6791ff8bc32126079bf56c694de7abe941a61251d20fa018d05a64dfa25ba74c"],"2607":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_partial_27.txt","a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4"],"2608":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_DEV08_EARLY_COMPUTE_20261228.md","2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3"],"2609":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt","f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f"],"2610":["cl_mainline_coord_resume_20261226\\takeover\\records\\parallel_aux_ack_28.json","e9aebe5ff05290e1bf370956e34d80d3ff4d4c92516bbec774bf7ae0a9aface7"],"2611":["cl_mainline_coord_resume_20261226\\takeover\\records\\dev08_parallel_start_28.txt","4fd60fbb1a3d9e71535ab3828c338143a936aeca2c4b79d6c75768148fe53502"]}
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

from datetime import datetime,timezone,timedelta
for i in (2192,2566,2570,2591,2595,2608):rc(i)
for i in (2594,2607):check('tests:'+str(i),lines(i)[-1],'RESULT: PASS')
a=json.loads(buf[2610])
check('roles',[r['role'] for r in a['roles']],['key','mt241','wf142','denseowner','wf241'])
for r in a['roles']:
    u,v=r['assigned'],r['reply']
    check(r['role'],[u['threadId'],u['turnId'],bool(v['message'] and v['text'])],[v['thread'],v['turn'],True])
v=a['nu']
check('118',v['early'],dict(threadId=v['thread'],turnId=v['turn']))
check('118 receipt',any('EARLY 53/53' in t and 'B01' in t for _,t in v['earlyMessages']),True)
s=lines(2611)
rows={}
for n in s[1:]:
    if n.startswith('@'): tag=n[1:];rows[tag]=[]
    else:rows[tag].append(n)
check('I original',rows['I'][:12],json.loads(buf[2600])['lines'])
def events(tag,key):
    return [json.loads(x[len(key)+1:]) for x in rows[tag] if x.startswith(key+' ')]
def one(tag,key):
    en=events(tag,key)
    check('count '+tag+' '+key,len(en),1)
    return en[0]
def hh(t):
    return datetime.fromtimestamp(t,timezone(timedelta(hours=8))).strftime('%H:%M:%S')
for tag,k,step in [('I',2545,'rank'),('T',2602,'t3'),('P',2603,'format')]:
    r=rows[tag]
    check(tag+' job',r[1:4],['SCRIPT '+str(Path(pins[str(k)][0]).resolve()),'SCRIPT_SHA256 '+pins[str(k)][1],'--- remote output ---'])
    d=one(tag,'REQUEST')
    check(tag+' identity',(d['stage'],d['seed'],d['checkpoint_sha256']),(tag+'01',20261008,'1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db'))
    space=one(tag,'SPACE')
    check(tag+' capacity',[x>=y for x,y in zip(space['observed'],space['required'])],[True,True])
    check(tag+' last marker',r[-1].startswith('BEGIN ') and events(tag,'BEGIN')[-1]['step']==step,True)
check('both indices',[(e['step'],e['rc']) for e in events('I','EXIT')],[('index_formal',0),('index_certificate',0)])
idx=events('I','INDEXED')
check('sizes',[(e['role'],e['windows'],e['actions']) for e in idx],[('formal',2915,2563170),('certificate',2915,2563170)])
for tag,required in [('T',idx[:1]),('P',idx)]:
    pre=one(tag,'PREREQUISITES')
    check('pre '+tag,(pre['stage'],pre['indices']),(tag+'01',{e['role']:e['sha'] for e in required}))
    check('order '+tag,max(x['when'] for x in required)<=pre['when']<events(tag,'BEGIN')[-1]['when'],True)
card=one('T','CARD')
check('GPU1',[card['reading'].split(', ')[0],int(card['reading'].split(', ')[-1]),card['required']],['1',18996,4608])
check('118 starts',[hh(events(tag,'BEGIN')[-1]['when']) for tag in 'ITP'],['00:19:00','00:21:07','00:21:22'])
print('Start evidence only as of',s[0])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
