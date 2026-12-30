# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2429":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_SCORE_GATES.md","060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a"],"2432":["cl1332_mtr_nuplan_118\\exec\\score_gates\\chain_gates.sh","ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2458":["cl1332_mtr_nuplan_118\\exec\\score_gates\\make_receipts_mtr.py","b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"],"2590":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_parallel_28.json","2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de"],"2591":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_PARALLEL_20261228.md","ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d"],"2592":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt","643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3"],"2608":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_DEV08_EARLY_COMPUTE_20261228.md","2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3"],"2609":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt","f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f"],"2610":["cl_mainline_coord_resume_20261226\\takeover\\records\\parallel_aux_ack_28.json","e9aebe5ff05290e1bf370956e34d80d3ff4d4c92516bbec774bf7ae0a9aface7"],"2611":["cl_mainline_coord_resume_20261226\\takeover\\records\\dev08_parallel_start_28.txt","4fd60fbb1a3d9e71535ab3828c338143a936aeca2c4b79d6c75768148fe53502"],"2613":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel_start_27.txt","23bca677682cf1a3ef23dbc2ebc37a32882bf89f533f1b66bfbd9a473c90d785"],"2620":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\b01_defer_receipt.py","61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"],"2621":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\COMPUTE_B01.sh","f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7"],"2622":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\PLAN_B01_28.txt","f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a"],"2623":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_b01_defer_27.py","05bee42b7140c55471a69c0a2a2cfd85c9ce68ef7b34e7875460175ed2590d7e"],"2624":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_b01_defer_27.txt","e5c564260fb57a6ee803cd3e2b0eea613b03c50cabf6c205896eef1a2924003f"],"2625":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_B01_COMPUTE_20261228_r5.md","2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2"],"2626":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt","407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53"],"2642":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_schedule_evidence_history_27.txt","ece7348531d61fcdd513179e79489854a28551d0621f24448a1aec7c681a9f1f"],"2643":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\start_four_28.txt","c7e78043925fe62a461daebe848ac891aa583cf508bd2357c597c63663ac994f"],"2644":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\ack_b01_28.json","fbd4f2004f39311b97eb4e90555212d8e6a87f191a59288079a2bb2a5d30c485"]}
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
rc(2625)
check('first audit',lines(2613)[-1],'RESULT: PASS')
check('fixture',lines(2624)[-1],'RESULT: PASS')
a=json.loads(buf[2644])
check('intersection',a['sent'],{'threadId':'01a2374b-9adf-7122-8e4f-82852e1ca366','turnId':a['turn']})
check('order',a['order'],pins['2625'])
check('receipt',a['receipt'],pins['2626'])
m=lines(2643)
check('earlier matching snapshot',m[1:m.index('@B')]==lines(2611)[1:],True)
r=m[m.index('@B')+1:]
check('B request',r[1:4],['SCRIPT '+str(Path(pins['2621'][0]).resolve()),'SCRIPT_SHA256 '+pins['2621'][1],'--- remote output ---'])
check('B markers',[x.split()[0] for x in r[5:]],['REQUEST','PREREQUISITES','SPACE','CARD','BEGIN'])
d,p,s,c,b=[json.loads(x.split(' ',1)[1]) for x in r[5:]]
def evt(role,step):
    return json.loads(next(x.split(' ',1)[1] for x in m[m.index('@'+role)+1:] if x.startswith(step+' ')))
check('seed and model',(d['seed'],d['checkpoint_sha256'],d['stage']),(20261008,evt('I','REQUEST')['checkpoint_sha256'],'B01'))
check('index',(p['stage'],p['indices']),('B01',{'formal':evt('I','INDEXED')['sha']}))
check('size',[x>=y for x,y in zip(s['observed'],s['required'])],[True,True])
check('card',c['reading'].rsplit(',',1)[0],evt('T','CARD')['reading'].rsplit(',',1)[0])
check('reading and required',[int(c['reading'].rsplit(',',1)[1]),c['required']],[17245,9216])
check('chronology',evt('T','BEGIN')['when']<evt('P','BEGIN')['when']<d['when']<p['when']<s['when']<c['when']<b['when'],True)
check('start B',(b['step'],datetime.fromtimestamp(b['when'],timezone(timedelta(hours=8))).strftime('%H:%M:%S')),('b10','00:28:05'))
print('Only start verified at',m[0])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
