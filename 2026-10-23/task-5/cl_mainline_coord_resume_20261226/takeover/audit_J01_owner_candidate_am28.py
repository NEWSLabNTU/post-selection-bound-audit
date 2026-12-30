from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"61":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\PENDING_J01.sh","b20d5c19212efd829848833de90dfac772c51b45fdc2743b42dca890d1539c80"],"62":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\bridge28.py","e0016572f7b39ca71ec70e09b195ace3dbf436fdbc2e94a003f1669dfe6c21af"],"63":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\join28.py","3862b48e403aa29e0d217ca038edc557f34e3beaa9a3fa8460a7bf4f4f9641d6"],"64":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\receive28.py","6dcc33a71c09d37ca998a5c9ba52d9131de0e059a2a882688fa9831b8361c9cc"],"65":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\build28.py","4553b52725ff661d576ba782039be3f65c25b4fff6dcea43968609f43fa63d6f"],"66":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\test28.py","87205ab45dbe4012f9114e8c36f65e8dada68a8754f151427d07290b131fef6e"],"67":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\PLAN_J01_PC28.txt","a9e85d4f80485856f568c523fdf852a6c6e04212f63459fecbccf2977ce5971f"],"68":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\records\\build28.txt","945dbfc1ce1f0e7ca8dd2dd21d14f32db203502051568129a6b1cfed94ec133f"],"69":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\join28.diff","5ce87144e85bc64a8d9ca73533ad5d2070648755ad7b185269c7eb2781274c2c"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2922":["cl1332_mtr_nuplan_118\\exec\\score_gates\\neighbours.py","da9295aa6adfae1676617d8155f4729b77f392a1c32783240d7dd092d4ebd1a4"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3308":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01_reconcile01.txt","e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2"],"3321":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh","0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1"],"3516":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\LINKED_J01.sh.in","f8b5169c72b477997d7d817cd37be7ebeb123b5a0e40d3554d9696f95a2d7a7e"],"3529":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"3541":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\READ_D01_FLAGS.sh","247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b"],"3580":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_D01_flags01.txt","707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea"],"3587":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_F01.txt","df7dd2a026721d9ac695ad6bf37e4f89dd8177a6c34d4c12d464b811ebaea021"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}
# Static AST inspection only. Never execute the scientific program here.
def lines(rc,name):
    [r]=[json.loads(l.split(' ',1)[1]) for l in v[rc].splitlines() if l.startswith(name+' ')]
    return r
def parse(s):
    return ast.parse('\n'.join(s.splitlines()[4:-1]))
def grab(s,k):
    [x]=[l[len(k)+1:] for l in s.splitlines() if l.startswith(k+'=')]
    return ast.literal_eval(x)
def fn(s,n):
    [a]=[f for f in ast.parse(s).body if isinstance(f,ast.FunctionDef) and f.name==n]
    return ast.get_source_segment(s,a)
j=v[61]; jbody='\n'.join(j.splitlines()[4:-1])
check('head',j.splitlines()[:4],v[3516].splitlines()[:4])
check('eof',j.splitlines()[-1],'END_ACTION_08')
a=parse(j); q=a.body[-1].value
check('entry', [ast.unparse(q.func),ast.unparse(q.args[0].func)],['sys.exit','main28'])
args=q.args[0].args
check('role',[ast.literal_eval(x) for x in args[:4]],['J01',0,[0,2147483648,40000000000,500000000000],[0]*4])
d=lines(3529,'REVIEW');f=lines(3587,'REVIEW');g=lines(3308,'G01_RECONCILE')
parents={'D01':d['proof'],'F01':f['proof'],'G01':g['link']}
check('direct bind',ast.literal_eval(args[-1]),parents)
check('parent pins',grab(j,'EXACT'),parents)
check('G parts',grab(j,'G_PARTS'),g['parts_pin'])
check('G origin',grab(j,'BOUND')==grab(v[3321],'BOUND'),True)
check('D receipt origin',grab(j,'PRECISION')==grab(v[3541],'BOUND'),True)
check('D rules',grab(j,'D_RULES'),lines(3580,'D01_FLAGS')['rules'])
check('time bounds',grab(j,'INTERVAL'),{stage:[lines(r,mark)['when'] for mark in ['BEGIN','PROCESS_EXIT']] for r,stage in [(3529,'D01'),(3587,'F01')]})
check('agree prior F and G',ast.literal_eval(parse(v[3321]).body[-1].value.args[0].args[-1]),dict(G01=g['link']))
for k in ('CASE','SEED','ORDERS','CK','WL','GATE','CODE','JOB_SHA','DETAIL','PY'):
    check('identity '+k, all(grab(v[t],k)==grab(j,k) for t in [3516,3221,3222,3321]),True)
check('gate program',grab(j,'GATE'),pins['2457'][1])
check('D program',grab(j,'D_PROGRAM'),sha(grab(v[3221],'BUNDLE')['precision28.py'][0].encode()))
check('only judge',list(grab(j,'BUNDLE')),['neighbours28.py'])
n,pin=grab(j,'BUNDLE')['neighbours28.py']
check('embedded bytes',sha(n.encode()),pin)
check('version',all(grab(v[k],'BUNDLE')['neighbours28.py']==(n,pin) for k in [3516,3222,3321]),True)
check('registered judge',fn(n,'judge')==fn(v[2922],'judge'),True)
check('in-memory consumer',grab(j,'BRIDGE')==v[62],True)
check('CPU body',v[63].strip() in jbody,True)
check('one CPU process',len([n for n in ast.walk(a) if isinstance(n,ast.Call) and ast.unparse(n.func)=='subprocess.run']),1)
check('one judge',len([n for n in ast.walk(ast.parse(v[62])) if isinstance(n,ast.Call) and ast.unparse(n.func)=='N.judge']),1)
check('no parent template left',re.findall(r'@[A-Z0-9_]+@',j),[])
for k in ['coverage','outcome','survey','budget','keys','environment','wire','g_link','g_exact','f_identity','tied_parents']:
    check(k,fn(jbody,k)==fn('\n'.join(v[3516].splitlines()[4:-1]),k),True)
check('post',sha(script.read_bytes()),sys.argv[1])
