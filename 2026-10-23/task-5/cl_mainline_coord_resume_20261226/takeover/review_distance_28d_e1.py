from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"574":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"575":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"602":["cl1329_keyan11\\range_a04_28d\\history28d.py","03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04"],"603":["cl1329_keyan11\\range_a04_28d\\summary28d.py","06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59"],"614":["cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md","66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"],"615":["cl1329_keyan11\\range_a04_28d\\CLAIMS_HANDOFF_A04_28D.txt","42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"],"625":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_28d.json","e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8"],"628":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_question_reply_28d.json","a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799"],"629":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md","bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"],"630":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt","8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"],"631":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_order_reply_28d.json","a75ad41ac6add2101fb61645226580c3b5a2189030e25f66e18a6c14caec2a6d"],"650":["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],"651":["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],"652":["cl1329_keyan11\\range_a04_28d_distance\\cases_d1.py","c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16"],"653":["cl1329_keyan11\\range_a04_28d_distance\\verify_d1.py","1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971"],"654":["cl1329_keyan11\\range_a04_28d_distance\\PLAN_A04_DISTANCE_28D_01.md","4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0"],"655":["cl1329_keyan11\\range_a04_28d_distance\\CLAIMS_PLAN_A04_DISTANCE_28D_01.txt","785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590"],"656":["cl1329_keyan11\\range_a04_28d_distance\\records\\run_d1.txt","06e8698d8c2a622cd3916f1229f08c2f19b55228dfc447811bf53b2797f47582"],"657":["cl1329_keyan11\\range_a04_28d_distance\\records\\distance_d1.diff","2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2"],"658":["cl1329_keyan11\\range_a04_28d_distance\\HANDOFF_A04_DISTANCE_28D_01.md","ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"],"659":["cl1329_keyan11\\range_a04_28d_distance\\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt","3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"],"660":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_distance_28d.json","df1066a25fc91df67c41f4794465f7f1fd58578fe6db351493475cc03c908900"],"663":["cl1329_keyan11\\range_a04_28d_distance\\records\\audit_d1.txt","fed09dc1af7135be3486e90a491a4fd310535ceacc4c3b275789628941be7d8c"],"664":["cl1329_keyan11\\range_a04_28d_distance\\run_d1.py","e3c48c15c7f3c4c1eb1bb1bbcd28aced096b66c9d681a81708507f7644021dde"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')
# Independent audit, no imports of the studied modules, actors or datasets.
from math import dist
from difflib import unified_diff
for i in (574,614,629,654,658):pair(i)
q=json.loads(v[628])
notice=json.loads(v[631])
check("owner referral",'你去问主线总表（二）会话' in q['direct']['msg']['content'][0]['text'],True)
check("answer linkage",json.loads(q['question']['output'])['turnId'],notice['actual']['thread'])
check("scope first",q['firstReply']['messages'][0]['id'],notice['response']['messages'][0]['id'])
for label in ('双方同时有效','对象提前消失不能回填锚点','固定原点','分母为零记 NA','不新增读取'):
    check(label,label in notice['actual']['prompt'],True)
run=json.loads(notice['dispatch']['result'])
item=json.loads(v[660])
check('same nd',run['threadId'],json.loads(v[625])['nd']['threadId'])
check('same response',item['turnId'],run['turnId'])
check('completed',item['status'],'completed')
for i in [658,659]:check('last receipt '+str(i),pins[str(i)][1] in item['messages'][-1]['text'],True)
check('dispatch acknowledged',notice['receipt']['turnId'],run['turnId'])
check('witness original',pins['629'][1] in v[658],True)
check('pinned before trial',pins['653'][1] in v[654],True)
for k in [650,651,652,653,654,655,657,602,603]:
    h=pins[str(k)][1]
    check('runner input '+str(k),h in v[664],True)
    for tag in ['before ','after ']:
        check(tag+'matched '+str(k),sum(l.startswith(tag) and l.endswith('observed '+h+' expected '+h) for l in v[656].splitlines()),1)
for k in [650,651,652,653,664]:
    check('predeclared '+str(k),any(pins[str(k)][1] in m['text'] and '事前 SHA' in m['text'] for m in item['messages']),True)
for tag in ('pre','post'):
    check('run script '+tag,tag+' observed '+pins['664'][1]+' expected '+pins['664'][1] in v[656],True)
check('audit',v[663].strip().splitlines()[-1],'exit observed 0 expected 0')
code=v[650]
left=code[:code.index('def paired_distances(')]
right=code[code.index('def measures('):]
call='paired_distances(w.others,w.pose) if c.domain=="WOMD" else '
check('new call',right.count(call),1)
check('history stripped',(left+right.replace(call,''))==v[602],True)
code=v[651]
left=code[:code.index("    ans['distance_definition']")]
right=code[code.index('    near=['):]
check('summary stripped', (left+right).replace('from history_d1 import','from history28d import')==v[603],True)
# Decode literal synthetic positions only. No program or archive execution.
def scal(v):
    if isinstance(v,ast.Tuple):return tuple(scal(a) for a in v.elts)
    if isinstance(v,ast.Name):return data[v.id]
    if isinstance(v,ast.BinOp) and isinstance(v.op,(ast.Mult,ast.Add)):
        a,b=scal(v.left),scal(v.right)
        return a*b if isinstance(v.op,ast.Mult) else a+b
    return ast.literal_eval(v)
data={}
for i in ast.parse(v[652]).body:
    if isinstance(i,ast.Assign) and i.targets[0].id in ('POSE','LEFT','CASES'):
        data[i.targets[0].id]=scal(i.value)
ref={i.targets[0].id:ast.literal_eval(i.value) for i in ast.parse(v[653]).body if isinstance(i,ast.Assign) and isinstance(i.targets[0],ast.Name) and i.targets[0].id in ('W','N')}
check('six named cases',[r[0] for r in data['CASES']],list('ABCDEF'))
def ruler(tracks,w):
    end=[];hist=[]
    for track in tracks:
        for age,x in enumerate(reversed(track),1):
            if x is None:continue
            if w:
                e=data['POSE'][-age]
                if e is not None:
                    gap=dist(x,e[:2]);hist.append(gap)
                    if age==1:end.append(gap)
            else:
                hist.append(dist(x,(0,0)))
        if not w:
            last=next((x for x in reversed(track) if x is not None),None)
            if last is not None:end.append(dist(last,(0,0)))
    return tuple(min(a,default=None) for a in (end,hist))
for k in ('W','N'):
    calc=tuple(ruler(row[2],k=='W') for row in data['CASES'])
    check('independent reference '+k,calc,ref[k])
    if k=='W':
        for i,tag,den in ((0,'last',3),(1,'history',4)):
            real=sorted(p[i] for p in calc if p[i] is not None)
            check('denominator '+tag,len(real),den)
            check('six windows '+tag,v[656].count('2.'+tag+' support observed '+str((den,6-den))+' expected '+str((den,6-den))),5)
            cnt=[sum(x<=t for x in real) for t in [2,5,10,20]]
            check('thresholds '+tag,v[656].count('2.'+tag+' <= thresholds observed '+str(cnt)+' expected '+str(cnt)),5)
for dom,models in [('WOMD',['AutoBot','Wayformer','NDPNet','DenseTNT','MTR']),('nuPlan_dev',['AutoBot','Wayformer','MTR'])]:
    for m in models:
        name=dom+' '+m
        for line in ['same object inputs observed True expected True','hand pairs (matched,total) observed (6, 6) expected (6, 6)','exact retained canonical bytes observed True expected True']+(['dev exact incl both distances observed True expected True'] if dom=='nuPlan_dev' else []):
            check(name+' '+line,v[656].splitlines().count(name+' '+line),1)
for i in [1,2]:
    check('increment '+str(i),v[656].splitlines().count('increment '+str(i)+' RESULT: PASS'),1)
check('single exit',v[656].strip().splitlines()[-1],'exit observed 0 expected 0')
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS: desktop synthetic increment and documents only. No field execution or data access.')
