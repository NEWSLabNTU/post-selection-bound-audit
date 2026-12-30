from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"570":["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],"571":["cl_mainline_range_table_20261224\\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt","dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67"],"572":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_A04_diagnostic_28d.json","d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d"],"574":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"575":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"579":["cl_mainline_coord_resume_20261226\\takeover\\records/first_ack_28d.json","3728d0dc18026dc2fab553890c69b2a5cd1ed7f0f5893dbf31ac49eb92cc5653"],"583":["cl_mainline_coord_resume_20261226\\takeover\\route_check28d.py","469c29254452f9b3f7e79a62fee80ccced686ea8608b33a83d45d759eaa22066"],"584":["cl_mainline_coord_resume_20261226\\takeover\\records\\route_check28d.txt","e7b8937eb1c2f44124a3ceabec9d7f2a838c2830d80deccd231412ca0bacc4fb"],"585":["cl1329_keyan11\\range_a04_28d\\method28d.txt","dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e"],"590":["cl1328_wf_origin\\range_a04_28d\\HANDOFF_A04_WF_WOMD_28D.md","936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d"],"591":["cl1328_wf_origin\\range_a04_28d\\CLAIMS_HANDOFF_A04_WF_WOMD_28D.txt","387fa5d29980d7c243b32b05b37b7c272197abc863d64752bb66f1b8a47570cd"],"596":["cl1331_wf_nuplan_142\\range_a04_28d\\NW_A04_DEV_28D.md","a6786d8d2c7f6bb06157af9fc6a8eb93b0fe04bc03b08682cfc81bebc0cc371c"],"597":["cl1331_wf_nuplan_142\\range_a04_28d\\CLAIMS_NW_A04_DEV_28D.txt","6868165e5d8d8eff8844b3df9b08bcd6f8f463ae10c07d3ba7da58c0b2708789"],"600":["cl1329_keyan11\\range_a04_28d\\PLAN_A04_28D.md","a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5"],"601":["cl1329_keyan11\\range_a04_28d\\CLAIMS_PLAN_A04_28D.txt","e959a50b47e667ac690195b94213aa5603cfe8ddb3f0cc15f1b846a4068df6fd"],"602":["cl1329_keyan11\\range_a04_28d\\history28d.py","03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04"],"603":["cl1329_keyan11\\range_a04_28d\\summary28d.py","06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59"],"604":["cl1329_keyan11\\range_a04_28d\\verify28d.py","357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1"],"605":["cl1329_keyan11\\range_a04_28d\\run28d.py","3316b1192aeb3f8693c61e42c3c001752c131f23ad308eb74f375a215d3f88f5"],"606":["cl1329_keyan11\\range_a04_28d\\records\\run28d.txt","3c96d65f6c222d3858d4cb42ed96f6cf00ec53fc95bb6e9823e1efa79872c48a"],"607":["cl1329_keyan11\\range_a04_28d\\records\\gate_plan28d.txt","245f82ee5caad5c83fab5eaaa6102c22488455e49b79173a28c872eec4758ccc"],"608":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md","de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9"],"609":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt","142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e"],"610":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28d\\A04_DENSE_28D.md","f1cbd54bf12fa994e8191180198b8ed708ec1e2328994665f05a02e0094cd155"],"611":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28d\\CLAIMS_A04_DENSE_28D.txt","31134d65d3825efd62f0f6b68e34d27dab3917db51081a5aaf24cb35e61973be"],"612":["cl1332_mtr_nuplan_118\\range_a04_28d\\HANDOFF_NM_A04_28D.md","ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577"],"613":["cl1332_mtr_nuplan_118\\range_a04_28d\\CLAIMS_HANDOFF_NM_A04_28D.txt","a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078"],"614":["cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md","66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"],"615":["cl1329_keyan11\\range_a04_28d\\CLAIMS_HANDOFF_A04_28D.txt","42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"],"616":["cl1329_keyan11\\range_a04_28d\\CONDITIONAL_REGISTER_28D.md","2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819"],"617":["cl1329_keyan11\\range_a04_28d\\CLAIMS_CONDITIONAL_REGISTER_28D.txt","b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb"],"618":["cl1329_keyan11\\range_a04_28d\\records\\audit28d.txt","fbab442089848ce458a9a3264b0e3d138dd6c59ed3665e810118c96e588b5af3"],"619":["cl1329_keyan11\\range_a04_28d\\records\\audit28d_e1.txt","e5cb330c1c12db9f7010561e14641904144098bb3b682b93b31d4773b6dfaa48"],"620":["cl1329_keyan11\\range_a04_28d\\records\\reason28d.txt","75706eec2500792d7121e978976dfd152e9ae54d80e3ea5f3fd44faf8f4d9b9a"],"621":["cl1329_keyan11\\range_a04_28d\\records\\audit28d_e1.diff","38874dacfef10227529bca6f7813dda80669362632e1a98083533dd3c328f6b1"],"622":["cl1329_keyan11\\range_a04_28d\\records\\raw28d.txt","6593e1647a5b0bf10fc214ade439064c760361d451e8e3cd397244f4c053bad2"],"625":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_28d.json","e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8"],"628":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_question_reply_28d.json","a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799"],"629":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md","bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"],"630":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt","8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

from datetime import datetime
from math import isclose,pi,sqrt
for i in (570,574,590,596,600,608,610,612,614,616,629):
    pair(i)
old=json.loads(v[579])["receivers"]
got=json.loads(v[625])
expected={'nd':614,'d':610,'wf':590,'mt':608,'nm':612,'nw':596}
check('six',set(got),set(expected))
for k,i in expected.items():
    for name in ['threadId','turnId','start']:
        check('dispatch continuity '+k+' '+name,got[k][name],old[k][name])
    check('closed '+k,got[k]['status'],'completed')
    check('order pin '+k,pins['574'][1] in v[i],True)
    check('announced file '+k, pins[str(i)][1] in got[k]['messages'][-1]['text'], True)
    print('receipt digest repeated in last message (separate from file check)', k, pins[str(i+1)][1] in got[k]['messages'][-1]['text'])
for i in (600,616):
    check('same task '+str(i),pins['574'][1] in v[i],True)
msgs=[x['text'] for x in got['nd']['messages']]
for i in [585,600,602,603,604,605]:
    check('pre-run message '+str(i),any(pins[str(i)][1] in x for x in msgs[:10]),True)
check('plan pins validation script',pins['604'][1] in v[600],True)
rec=v[606].splitlines()
for i in [585,600,601,602,603,604,607]:
    h=pins[str(i)][1]
    check('runner lock '+str(i),h in v[605],True)
    for s in ['before ','after ']:
        check(s+'match '+str(i),sum(x.startswith(s) and x.endswith('observed '+h+' expected '+h) for x in rec),1)
for s in ['pre','post']:
    check('runner '+s,s+' observed '+pins['605'][1]+' expected '+pins['605'][1] in rec,True)
times=[datetime.fromisoformat(next(x.split(' ')[1] for x in rec if x.startswith(s+' '))) for s in ('BOUND','START','FINISH')]
check('sequence',times[0]<times[1]<times[2],True)
check("counts", [sum(s.startswith(str(i)+'.') and ' observed ' in s for s in rec) for i in (1,2,3)], [19,16,30])
for i in [1,2,3]:
    check('property '+str(i),rec.count('p%d RESULT: PASS'%i),1)
check('child RC','child exit observed 0 expected 0' in rec,True)
check('finish',rec[-1],'exit observed 0 expected 0')
def value(label):
    return next(t.split(' observed ',1)[1].split(' expected ',1)[0] for t in rec if t.startswith(label+' observed '))
def val(label):return ast.literal_eval(value(label))
check("linear 8t+t^2",val("1.linear"),[.05,2.,0.,0.,0.])
c=val('1.circle wrap')
check('circle yaw & chord speed times yaw',all(abs(x-y)<=1.e-9 for x,y in zip(c,[0.,0.,pi,2*sqrt(2)*pi])) and len(c)==4,True)
check('missing interval not linked',val('1.gap no bridge')[:2],[None,None])
check('earlier disappearing object, anchor origin',val('1.CL162 last-valid and min'),[3.,2.])
check('no future time',value('1.future time'),'clock')
check('separate sidecar digest',value('1.future sidecar'),next(t.split(' expected ')[1] for t in rec if t.startswith('1.future sidecar ')))
# Original fixture has boundary ages and known pairs; no assumption about field budgets.
sample=[(14,0.,'no'),(15,.049,'yes'),(15,.05,'no'),(31,.5,'unknown'),(32,5.,'yes'),(32,None,'unknown'),(0,4.,'no')]
for key,subset in [('2.WOMD exact edges',sample),('2.near strict',[r for r in sample if r[1] is not None and r[1]<.05])]:
    result=[]
    for j,(lo,hi) in enumerate([(-1,14),(14,31),(31,float('inf'))]):
        result.append([j]+[sum(lo<n<=hi and t==label for n,s,t in subset) for label in ('yes','no','unknown')])
    check(key,val(key),result)
check('different menus',val('2.same count different eligibility'),[[15,True],[15,False]])
check('dev unbinned',val('2.nuPlan raw count'),[[15,101,0,0]])
check('valid missing velocity histogram',val('3.speed edges'),[3,2,1])
check('top coverage ties',val('3.top all ties'),dict(recordings=51,vehicle_days=51,windows=101))
for label,code in [('2.self included','self'),('2.early truncation','full-pool'),('2.wrong model','menu-id'),('3.support permutation','identity'),('3.menu permutation','menu-id'),('3.no extras raw_rows','aggregate-only'),('3.no extras recording_id','aggregate-only'),('3.no extras restricted','aggregate-only')]:
    check(label,value(label),code)
for s in ['四种世界','关窗照入','M0 为 0','甲不正','E[J−V]','E[F−V]','F 不取 J 的权重','不增验收门','MTR WOMD 另案']:
    check('register '+s,s in v[616],True)
check('first scan retained',v[618].strip().splitlines()[-1],'exit observed 1 expected 0')
check('caption term', 'historical SSH records.' in v[622],True)
check('corrected audit',v[619].strip().splitlines()[-1],'exit observed 0 expected 0')
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS. Documentary receipts and selected synthetic properties only. No live adapter, coverage certification, real input or approval.')
