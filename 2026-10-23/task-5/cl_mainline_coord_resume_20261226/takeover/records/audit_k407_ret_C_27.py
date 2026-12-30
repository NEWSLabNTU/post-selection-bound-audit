# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2048":["cl776_server118_survey\\exec\\records\\known_hosts_118_ed25519","af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2426":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"2434":["cl829_mtr_formal_training_entry\\exec\\eval_4090_production_20261212\\tools\\compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"2435":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\s07_checks_wait_02.txt","465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a"],"2442":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\gpu0_formal_off_s08.json","d46f200ae733bb7f417d01bf66bcedc2695c55adb113ec6522b037ccfb294b5d"],"2475":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\k407.py","b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab"],"2476":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.pins.json","30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d"],"2477":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_C01.json","703ae5cce2da426cf8c9c383ddbe541c4baf6c4a2673647e81e340742c2f6aae"],"2478":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\ledger_4090_s07_g0.py","3e3bd0f782fd14b8d1d900d4a269d001fd48cc7fcb0bbbd7df892c0d9f94503a"],"2491":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.sh","c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b"],"2492":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.json","aafd67df32838b1b0ee61c7447215bc38e06ed301bad9011e50bd2dda6d1f006"],"2493":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc02\\requests07\\K407_F01.pins.json","1f5c20325c6c8d58a018d87f855f9056a386cfb9655fb9afb5364a1940a6c4f8"],"2494":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\requests07\\K407_C01.sh","077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff"],"2500":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_sources_27.py","6dbda7f44bb0ff635421a1105b06e4ced8e12ee6e52dca6d4b4325776c433d0c"],"2501":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_k407_sources_27.txt","107314a93ffa3cf191ddd977aeb614a967db71a0b337ba112fc1e25cd5857dcd"],"2502":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\PLAN_K407.txt","b2214dfecfa502f531314ff5b79817227a0cb50d46e682bc4f8b1c268534f5a2"],"2503":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\test07.py","62cb1b5860eb510082548e55514c18a93a26712ad87f756fb5e3023a16e0fb6f"],"2504":["cl1332_mtr_nuplan_118\\prep07_08_20261227_pc03\\records\\test07.txt","a77f2ff5ce58178c733e26cc2351fbb6a3e939976b20cdacd491a80fe51e1d28"],"2505":["cl_mainline_coord_resume_20261226\\takeover\\records\\k407_slot_27.json","ec0667a72ff849c1651b370e8a2ef8d55d59a5f91db52d29b356b0249aa53c00"],"2507":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_K407_118_TWO_PACKINGS_20261227_r2.md","3af171767e311251ace6e8f44f49c830eaa40352d37dfb6719e1d283b95afddf"],"2508":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt","34a7e23a3fc204db7735a51049527a88ad775792a650e5db9a1a5c570b0f6015"],"2510":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\k407_118_F01.txt","484c11c647af20c0f42c2db1ff791eabe58c20d5af72956248b66d5c81a371aa"],"2520":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\k407_118_C01.txt","94c0aec1247678bb46204af2fb3d866c84bc21e4e175228a4a5463f645d45a72"]}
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
import re
rc(2507)
def audit(tag,ix,jx,mx,rx,b,workers):
    rec=[l for l in lines(rx) if l.strip()]
    print('record',tag,sha(buf[rx]))
    p=json.loads(buf[mx]); job=json.loads(buf[jx])
    def pref(t):
        a=[l for l in rec if l.startswith(t+' ')]
        check(t,len(a),1)
        return a[0][len(t)+1:]
    check('source',Path(pref('SCRIPT')).resolve(),Path(pins[str(ix)][0]).resolve())
    check('body',pref('SCRIPT_SHA256'),sha(buf[ix]))
    check('both run signatures', (rec[0].startswith('PC_START '),rec[-1].startswith('PC_END ')),(True,True))
    ts=[datetime.fromisoformat(pref(w)) for w in ('PC_START','PC_END')]
    check('strict timing',all(t.utcoffset()==timedelta(hours=8) for t in ts) and ts[0]<ts[1],True)
    check('order', [s.split()[0] for s in rec if s.split()[0] in {'REQUEST','BASE','SUPERVISE_EXIT','PACKING','END_K407','SSH_EXIT'}], ['REQUEST','BASE','SUPERVISE_EXIT','PACKING','END_K407','SSH_EXIT'])
    check('returns', [pref(t) for t in ('SUPERVISE_EXIT','END_K407','SSH_EXIT')],['0']*3)
    want=next(s for s in lines(2501) if s.startswith('request '+tag+' ')).split()
    rq=pref('REQUEST').split()
    check('chain',[rq[0],rq[-1],want[2]],['K407_'+tag+'01',want[-1],sha(buf[ix])])
    pre=pref('BASE')
    check('history', pre.split()[:2],[p['head'],p['ledger']])
    nums=tuple(map(int,re.findall(r'\d+',pre.split('free_B',1)[1])))
    check('volume',len(nums)==4 and nums[2:]==(job['local_free_min'],job['out_free_min']) and nums[0]>=nums[2] and nums[1]>=nums[3],True)
    pin,body=pref('PACKING').split(' ',1)
    d=json.loads(body)
    check('receipt',sha((json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()),pin)
    expect=dict(seed=20261007,pair='K4f' if tag=='F' else 'K4c',job=sha(buf[jx]),driver=sha(buf[2478]),cuda=job['gpu_uuid'],workers=[0]*workers,windows=32,actions=18832,comparable=True,original_holds=True,byte_all=True,eligible=True,original_equal_actions=18832,byte_equal_actions=18832,byte_equal_by_field={k:18832 for k in ['traj','probs','kept_ids','kept_traj','top1']},matmul='highest')
    for k,x in expect.items():check(tag+' '+k,d[k],x)
    check('indices',len(d['header'])==len(d['ledger'])==2 and d['header'][0]==p['head'] and d['ledger'][0]==p['ledger'] and all(re.fullmatch('[a-f0-9]{64}',z) for z in d['header']+d['ledger']+[d['cmp_sha256']]),True)
    check('mode',[job['batch'],job['workers'],job['purpose'],job['gpu_uuid']],[b,workers,'check',json.loads(buf[2442])['gpu_uuid']])
    print('times',*ts, 'result',pin,'comparison',d['cmp_sha256'])
    return ts

tf=audit('F',2491,2492,2493,2510,128,2)
tc=audit('C',2494,2477,2476,2520,1,8)
check('sequence',tf[1]<tc[0],True)
check('same selection',json.loads(buf[2492])['selection']==json.loads(buf[2477])['selection'],True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
