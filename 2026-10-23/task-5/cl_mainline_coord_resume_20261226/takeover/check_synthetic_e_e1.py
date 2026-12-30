from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"650":["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],"651":["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],"680":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_28e.json","ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12"],"681":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],"682":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],"685":["cl_mainline_coord_resume_20261226\\takeover\\records/pc_writer_stop_28e.json","44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391"],"686":["cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_RESUME_PC_WRITER_28E.md","5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b"],"687":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt","5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54"],"690":["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],"691":["cl1329_keyan11\\range_a04_28e\\cases_e.py","593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629"],"692":["cl1329_keyan11\\range_a04_28e\\verify_e.py","7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d"],"693":["cl1329_keyan11\\range_a04_28e\\gate_e.py","43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"],"694":["cl1329_keyan11\\range_a04_28e\\records\\writer_change_e.txt","f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb"],"695":["cl1329_keyan11\\range_a04_28e\\PLAN_A04_COUNTS_28E.md","e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea"],"696":["cl1329_keyan11\\range_a04_28e\\CLAIMS_PLAN_A04_COUNTS_28E.txt","7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb"],"697":["cl1329_keyan11\\range_a04_28e\\run_e.py","58abba93a28f12fc33166cb3dacf97e19908bbd50bbee7a63ee8677b02687f9a"],"698":["cl1329_keyan11\\range_a04_28e\\records\\run_e.txt","11dbaba0f340a20f6a538d42ef4dd68630556b80592505fe336ba0ab5c781a49"],"699":["cl_mainline_coord_resume_20261226\\takeover\\records/steps_28e.json","4e68745616484b318bfd5920829056068897a74eda97830e4d670b96a812c666"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

pair(681)
pair(686)
pair(695)
s=json.loads(v[699])
check("same recipient",s['info']['threadId'],json.loads(v[685])['reply']['threadId'])
check('return',json.loads(s['dispatch']['result'])['turnId'],s['info']['turnId'])
for i in (680,681,682,685,686,687):
    check("resume "+str(i),pins[str(i)][1] in s['dispatch']['prompt'],True)
plan=[j for j,x in enumerate(s['keys']) if pins['695'][1] in x['command'] and 'gate_plan_e.txt' in x['command']]
run=[j for j,x in enumerate(s['keys']) if pins['697'][1] in x['command'] and 'records/run_e.txt' in x['command']]
check('plan before run', len(plan)==len(run)==1 and plan[0]<run[0],True)
check('both local exits',[s['keys'][j]['exitCode'] for j in plan+run],[0,0])
for i in (690,691,692):
    check('plan code '+str(i),pins[str(i)][1] in v[695],True)
lines=v[698].splitlines()
for line in lines:
    if ' observed ' in line:
        a,b=line.split(' observed ',1)[1].split(' expected ',1)
        if line.startswith('WOMD missing panels observed '):
            # Compare the full mapping with the original exact type, keys, values and array order.
            for side in (a,b):
                parsed=ast.parse(side,mode='eval').body
                check('keys unique and complete',sorted(ast.literal_eval(x) for x in parsed.keys),['coarse_no_unknown','inside_gt31'])
            check('observed mapping',json.dumps(ast.literal_eval(a),sort_keys=True),json.dumps(ast.literal_eval(b),sort_keys=True))
        elif a!=b:check('raw mismatch',a,b)
check('raw lines',len(lines),140)
check('props',[s for s in lines if s.startswith('property ')],['property 1 RESULT: PASS','property 2 RESULT: PASS'])
check('exit',lines[-4:],['child exit observed 0 expected 0','RESULT: PASS','post observed '+pins['697'][1]+' expected '+pins['697'][1],'exit observed 0 expected 0'])
for i in (650,651,690,691,692,693,694,695,696):
    name=pins[str(i)][0].split('\\')[-1]
    for tag in ['before','after']:
        check(tag+' '+name,[s.split(' observed ')[1].split(' ')[0] for s in lines if s.startswith(tag+' ') and name+' observed ' in s],[pins[str(i)][1]])
# Read literals only. Do not import the implementation, fixture builder or verifier.
assign={x.targets[0].id:x.value for x in ast.parse(v[691]).body
        if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)}
cases=ast.literal_eval(assign['CASES'])
def decode(node):
    if isinstance(node,ast.List):return [decode(n) for n in node.elts]
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='panel':
        return [list(map(int,w)) for w in ast.literal_eval(node.args[0]).split()]
    return ast.literal_eval(node)
def matrix(lo,hi):
    belongs=lambda x,j: (x is None if j==3 else x is not None and (0,.5,5)[j]<=x<(.5,5,float('inf'))[j])
    return [[sum(1 for n,v,flag in cases if lo<=n<=hi and flag in group and belongs(v,k))
             for k in range(4)] for group in ('ynu','y','n','u')]
top=float('inf')
check('boundary counts',sorted({r[0] for r in cases}),[0,14,15,31,32,44,45,64,65,66])
check('distinct eligibility at 32',sorted(x[2] for x in cases if x[0]==32),['n','u','y'])
check('grand hand',decode(assign['TOTAL']),matrix(0,top))
coarse=[matrix(a,b) for a,b in ((0,14),(15,31),(32,top))]
fine=[[lab,matrix(a,b)] for lab,a,b in (('32-44',32,44),('45-64',45,64),('65+',65,top))]
actual=[[n,matrix(n,n)] for n in sorted({r[0] for r in cases})]
check('WOMD original',decode(assign['COARSE']),coarse)
check('WOMD new',decode(assign['FINE']),fine)
check('nuPlan original count',decode(assign['ACTUAL']),actual)
for j in range(4):
    check('within-parent '+str(j),[sum(line[j][k] for _,line in fine) for k in range(4)],coarse[2][j])

sections=v[698].split('synthetic cell ')[1:]
check('grid',[s.splitlines()[0] for s in sections],
      ['WOMD '+m for m in ('AutoBot','NDPNet','Wayformer','DenseTNT','MTR')]+['nuPlan_dev '+m for m in ('AutoBot','Wayformer','MTR')])
for sec in sections:
    name=sec.splitlines()[0]
    dev=name.startswith('nuPlan_dev')
    def stored(label):
        a=[s.split(' observed ',1)[1].split(' expected ',1)[0] for s in sec.splitlines() if s.startswith(label+' observed ')]
        if len(a)!=1:check('unique '+label,len(a),1)
        return a[0]
    check(name+' grand',ast.literal_eval(stored('four whole margins')),matrix(0,top))
    if dev:
        check(name+' actual',ast.literal_eval(stored('dev actual object counts')),{'actual':actual})
    else:
        check(name+' coarse',ast.literal_eval(stored('coarse direct hand')),coarse)
        check(name+' fine',ast.literal_eval(stored('WOMD missing panels'))['inside_gt31'],fine)
    for key in ('accepted candidate exact','base unchanged','input unchanged'):
        check(name+' '+key,stored(key),'True')
    if name.endswith('AutoBot'):
        for key in ('lose missing window','dev budget row' if dev else 'parent as extra row','wrong axis','extra identifier'):
            check(name+' '+key,stored(key),'counts-only')
        for key in ('substitute eligibility','unknown to no'):
            check(name+' '+key,stored(key),'old-status')
        check(name+' speed',stored('cross speed edge'),'old-marginal' if dev else 'old-by-band')
        check(name+' original',stored('original after counterexamples'),'True')
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS literal matrices vs single capture. No import or experiment.')
