"""Local 30C diagnostic delta only. Do not import the launcher or observe a process."""
from pathlib import Path
import sys,ast,hashlib,json,copy
from types import SimpleNamespace as N
D=Path(__file__).resolve().parent
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def pin(p):return hashlib.sha256(p.read_bytes()).hexdigest()
check('checker',pin(Path(__file__)),sys.argv[1])
pins={"pair_live30c.py.in":"826ddfed616c6a2b1b6f98da9347668db2697128e76e164df40038a2affa4e0e","reader_live30c.py":"1252d38fec1af0a82d81e4943cf1a4d96da29dd0f6ea6a3d7501818d3df01d0a","instance_live30c.py":"8abd881cdd0fa2a929b2285192b2c4473b4196cb753d9df5e36418711ef7af27","LIVE_30C.plan":"7973c879fb8f338744bc452ce2b2061042ff66f1789b858d901ab456eed79658"}
for f,h in pins.items():check(f,pin(D/f),h)
def tree(f):return ast.parse((D/f).read_bytes(),feature_version=(3,10))
template=tree('pair_live30c.py.in')
reader=tree('reader_live30c.py')
issuer=tree('instance_live30c.py')
def const(t,k):return next(ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')==k)
check('chain',const(issuer,'ADAPTER')==pins['reader_live30c.py'] and const(reader,'REMOTE')==pins['pair_live30c.py.in'],True)
check('identity',const(template,'LABEL')==const(reader,'LABEL')=='P12_DT_30A01_LIVE',True)
check('operation',set(n.name for n in issuer.body if isinstance(n,ast.FunctionDef))>={'on_shift','available','review','stage_local'},True)
obs=next(n for n in template.body if getattr(n,'name','')=='observe')
def isolate(t,names,env):
    src=ast.Module([n for n in t.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[])
    exec(compile(src,'<pure isolated functions>','exec'),env)
calls=[n for n in ast.walk(obs) if isinstance(n,ast.Call)]
check('only three direct files',sorted(set(ast.literal_eval(n.args[1]) for n in calls if getattr(n.func,'id','')=='get')),['io','stat','wchan'])
check('frames',sum(getattr(n.func,'id','')=='frame' for n in calls),2)
check('sleep',[ast.literal_eval(n.args[0]) for n in calls if getattr(n.func,'attr','')=='sleep'],[60])
a={'PAIR':const(reader,'PAIR'),'IO':const(reader,'IO')}
isolate(reader,{'need','valid','deltas'},a)
pair=(110,800,120,830)
def payload(fd,key):
    n=0 if fd==1 else inc
    if key=='stat':
        return ('%s (py th) %s %d '%(pair[2*fd-2],'S' if fd==1 else 'R',1 if fd==1 else 110)
            +'0 '*9+str(17+n)+' '+str(9+n)+' '+'0 '*6+str(pair[2*fd-1])+' 0 0').encode()
    if key=='io':return (''.join(k+': '+str(5+n)+'\n' for k in a['IO'])+'cancelled_write_bytes: 0\n').encode()
    if key=='wchan':return b'do_wait' if fd==1 else b'0'
    raise ValueError
r={'get':payload}
isolate(template,{'need'},r)
isolate(obs,{'sample','exact'},r)
def frame(t):
    return dict(start=t,end=t+10,at=t+3,parent=r['sample'](1,110,800,None),child=r['sample'](2,120,830,110))
inc=0
first=frame(100)
inc=3000
last=frame(60000000110)
d=dict(zip(a['PAIR'],pair),hz=100,frames=[first,last])
v=a['deltas'](d,pair)
check('specific parent wait',v['parent']['wait'],['child','child'])
check('specific child CPU',v['child']['cpu'],60.)
check('I/O delta',v['child']['io']['read_bytes'],3000)
def reject(k,f,expect):
    try:f()
    except ValueError as e:actual=str(e)
    else:actual='accepted'
    check(k,actual,expect)
reject('source tick',lambda:r['exact'](2,120,829,110),'')
reject('source relationship',lambda:r['exact'](2,120,830,111),'')
reject('reply tick',lambda:a['deltas'](dict(d,child_tick=831),pair),'pair-link')
reject('missing frame',lambda:a['deltas'](dict(d,frames=[first]),pair),'samples')
short=copy.deepcopy(d)
short['frames'][1]['start']-=1
reject('short interval',lambda:a['deltas'](short,pair),'gap')
rev=copy.deepcopy(d)
rev['frames'][1]['child']['io']['syscr']=0
reject('reversal',lambda:a['deltas'](rev,pair),'reversal')
print('Synthetic administrative counter checks only. No private inputs, process or remote contact.')
