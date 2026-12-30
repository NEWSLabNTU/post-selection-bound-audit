"""29O: hermetic CPU-only exercise with an imbalanced, invented three-system ledger."""
import datetime as dt
import json, hashlib, math, sys, time
from types import ModuleType
from pathlib import Path
from dataclasses import replace
import numpy as np

D=Path(__file__).resolve().parent
ENG="7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
ORACLE="8cc035257c2d6a2922fc45d4ec15b10c9dc090a003ef9ae820a6171109ce453a"
PY="07c96337729e3c4c986e8f5660a97cb475c4c04842606be2654b37892af57de9"
NP="c8c1007668326afd3cf3b1d183e8bc1581430514af161672b4225c57487dd976"
SEEDS=(20261006,20261007,20261008)
checks=0
negative=0

def sha(b):
    return hashlib.sha256(b).hexdigest()

def encode(o):
    return (json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()

def check(label,a,b):
    global checks
    print(label,"observed",a,"expected",b,flush=True)
    if a!=b:
        raise AssertionError(label)
    checks+=1

def verified(name,want):
    path=D/(name+'.py')
    raw=path.read_bytes()
    check(name,sha(raw),want)
    mod=ModuleType(name)
    sys.modules[name]=mod
    mod.__file__=str(path)
    exec(compile(raw,str(path),'exec'),vars(mod))
    return mod

def wrong(label,reason,action):
    global negative
    try:
        action()
    except cg.Invalid as exc:
        seen=str(exc)
    else:
        seen='no rejection'
    check('reject '+label,seen,reason)
    negative+=1

def fake(s):
    return sha(('PC-FICTION-ONLY/'+s).encode())

def cases(seed):
    # The same target formula and roster across seeds. Inputs vary by system.
    days=['imaginary-day-%02d'%i for i in range(12)]
    ranks={}
    for part in (days[:6],days[6:]):
        order=sorted((hashlib.sha256(b'selector-fold-v1|'+x.encode()).digest(),x) for x in part)
        for i,(_,name) in enumerate(order):
            ranks[name]=i%5
    wlist=[]
    targets={}
    frame=np.arange(1.,31.)/32.
    for i,d in enumerate(days):
        for r in range(1+i%2):
            rec='rec-%02d-%d'%(i,r)
            for j in range(1+(i+r)%3):
                k=len(wlist)
                key='fiction-%04d'%k
                L=0 if i==0 or (j>0 and k%4==0) else 1+(k%2)
                people=31+L if L else (24 if i==0 else 31)
                names=tuple('extra%d'%ii for ii in range(L))
                pairs=tuple((o,ci) for o in range(1,32) for ci in range(L))
                v=.75 if k==1 else float(1+k%4)
                feature=((k*7+3)%17-8)/8.
                context=(feature,)+tuple(((k+t*5)%11)/16. for t in range(16))+(0.,)
                y=np.column_stack((frame*(1+k%6),frame*frame*(k%4-2)))
                e=np.column_stack((feature*frame,feature*(1-frame)*.5))
                if seed==20261007:
                    e=np.column_stack((frame*(k%5-2),frame*(k%3-1)*.5))*.125
                if seed==20261008:
                    e=np.zeros_like(y)
                p=np.array([.25,.25,.2,.15,.1,.05]) if k%2 else np.array([.1,.15,.3,.2,.15,.1])
                top=0 if k%2 else 2
                modes=np.stack([y+e+(m-top)*.125 for m in range(6)])
                targets[key]=(y,np.ones(30,dtype=np.uint8))
                wlist.append(cg.Window(key,d,'north' if i<6 else 'south',rec,ranks[d],v,people,names,
                                       pairs,context,modes,p,top))
    return tuple(wlist),targets

def issue(seed,batch):
    # Construct two distinct pre-read pins independently of cg.project().
    base={x:fake(x) for x in ('scope','registration','features','folds','cache_index','eval_list','dev_store','group_map')}
    values=[[r.key,r.day,r.city,r.recording,r.fold,r.speed,r.count,list(r.candidates)] for r in batch]
    base.update(program=ENG,runtime=runtime,roster=sha(encode(values)),columns=sha(encode(ref.truthless_columns())))
    system={x:fake('%d-%s'%(seed,x)) for x in ('ledger_header','ledger_index','checkpoint','authorization','reservation')}
    h=hashlib.sha256()
    for w in batch:
        h.update(encode([w.key,w.top]))
        for item in (w.context,w.modes,w.probabilities):
            h.update(np.asarray(item,dtype='<f8').tobytes(order='C'))
    system.update(projection=h.hexdigest())
    return dict(arm="Wayformer.nuPlan.dev.CG(F0).v1",seed=seed,profile="PC_SYNTHETIC",
                windows=len(batch),days=12,common=base,system=system)

class Mock:
    def __init__(self,seed,h,targets):
        self.seed=seed
        self.binding_sha256=h
        self.t=targets
        self.seen=[]
        self.ends=0
    def fetch(self,k):
        self.seen.append(k)
        return (k,*self.t[k])
    def finish(self,n):
        if n!=len(self.t) or self.seen!=list(self.t) or self.ends:
            raise AssertionError("mock order")
        self.ends+=1

def cohort():
    return cg.Cohort(profile='PC_SYNTHETIC',program=ENG,runtime=runtime)

def arguments(seed,batch,targets,b):
    buf=encode(b)
    sh=sha(buf)
    return dict(expected_sha256=sh,binding_bytes=buf,rows=batch,source=Mock(seed,sh,targets),
                put_and_readback=lambda x:x,synthetic_trace={})

def exact(a,b):
    return a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes()

def artificial(seed,batch,targets,b,harness):
    global negative
    tag=str(seed)+' '
    kwargs=arguments(seed,batch,targets,b)
    path=D/'records'/('synthetic%02d.json'%(seed%100))
    def output(raw):
        with path.open('xb') as stream:
            stream.write(raw)
        actual=path.read_bytes()
        saved.append(actual)
        return actual
    saved=[]
    kwargs['put_and_readback']=output
    print(tag,'start',dt.datetime.now().astimezone().isoformat())
    tic=time.perf_counter_ns()
    receipt=harness.fit_one(seed,**kwargs)
    elapsed=time.perf_counter_ns()-tic
    print(tag,'end',dt.datetime.now().astimezone().isoformat(),'fit_one_ns',elapsed)
    check(tag+'write count',len(saved),1)
    raw=saved[0]
    obj=json.loads(raw)
    check(tag+'readback receipt',receipt,dict(seed=seed,binding_sha256=sha(encode(b)),output_sha256=sha(raw),
          status='FIT_RETURNED',profile='PC_SYNTHETIC',windows=len(batch)))
    check(tag+'key passes',(kwargs['source'].seen==list(targets),kwargs['source'].ends),(True,1))
    check(tag+'envelope',{k:v for k,v in obj.items() if k!='model'},
        dict(seed=seed,profile='PC_SYNTHETIC',schema='WF-CG-F0-1',binding=sha(encode(b)),arm=b['arm']))
    expected,control=ref.compute(batch,targets)
    observed=obj['model']
    trace=kwargs['synthetic_trace']
    check(tag+'independent trace keys',sorted(trace),sorted(control))
    for key in ('X','idx','prior','ref'):
        check(tag+key+' bytes',sha(trace[key].tobytes()),sha(control[key].tobytes()))
        check(tag+key+' exact',exact(trace[key],control[key]),True)
    check(tag+'fold fits plus refit',(trace['solves'],control['solves']),(26,26))
    check(tag+'table shape',len(observed['rows']),480)
    for name in expected:
        check(tag+'independent '+name,sha(encode(observed[name])),sha(encode(expected[name])))
    check(tag+'model all fields',ref.compare(observed,expected),True)
    for part,field in [('ridge','ybar'),('calibration','cuts'),('rows','rate')]:
        mutant=json.loads(raw)['model']
        if part=='ridge':
            mutant[part][field][0]+=1.
        elif part=='calibration':
            mutant[part][0][field][0]+=1.
        else:
            mutant[part][0][field]=1.
        check(tag+'independent mismatch '+part,ref.compare(mutant,expected),False)
    check(tag+'no-menu first day',any(batch[t].day==batch[0].day for t in trace['idx']),False)
    check(tag+'P3 used',observed['fallback_count']>0,True)
    check(tag+'stationary column',observed['ridge']['keep'][17],False)
    # Compare gates and increments on every eligible window and every grid row.
    physical=control['idx']
    total=0
    duplicates=0
    for a,av in enumerate(ref.J.ALPHAS_B):
        for l,lam in enumerate(ref.J.LAM_GATED_B):
            field=control['prior'][a]
            common=field*lam
            replicas=np.broadcast_to(common,(201,)+common.shape)
            if not np.all(replicas==common):
                raise AssertionError('copies')
            duplicates+=1
            step=trace['prior'][a]*lam
            score=np.linalg.norm(step,axis=-1).mean(-1)*1000.
            benefit=ref.Q.corr_gain(trace['ref'],step)
            for g in range(12):
                row=observed['rows'][(8*a+l)*12+g]
                tau=float(row['tau'])
                inc,act,s=ref.J.cg_outer(control['ref'],field,lam,tau)
                on=cg.firing(score,tau)
                if not(exact(s,score) and exact(act,on) and exact(inc,np.where(on,benefit,0.))
                       and row['acted']==int(on.sum()) and row['support']==len(physical)):
                    raise AssertionError((a,l,g))
                total+=len(physical)
    check(tag+'kappa0 201 identical vectors',duplicates,40)
    check(tag+'supported actions and increments',total,len(physical)*480)
    if seed==20261008:
        w=observed['winner']
        check(tag+'zero tie',(w['row'],w['alpha'],w['lam'],w['grid'],w['tau']),(384,1e7,.1,1,'+inf'))
    wrong(tag+'repeated seed','once',lambda:harness.fit_one(seed,**kwargs))
    check(tag+'repeat stopped before fetch',(len(kwargs['source'].seen),len(saved)),(len(batch),1))
    return raw

def bad_examples(batch,targets,b,original):
    seed=20261006
    k=batch[0].key
    def reject(name,reason,args,fetches=0):
        h=cohort()
        wrong(name,reason,lambda:h.fit_one(seed,**args))
        check(name+' fetches',len(args['source'].seen),fetches)
        check(name+' stopped',h.census()['blocked'],True)
        return h
    def ordinary(rows=batch,token=b):
        return arguments(seed,rows,targets,token)
    a=ordinary()
    a['expected_sha256']=fake('mismatch')
    reject('independent digest','ticket',a)
    a=ordinary()
    a['source'].seed+=1
    reject('foreign reader','reader binding',a)
    reject('ticket of other seed','seed',ordinary(token=dict(b,seed=seed+1)))
    reject('wrong fold','fold',ordinary((replace(batch[0],fold=(batch[0].fold+1)%5),)+batch[1:]))
    reject('duplicate key','ordered keys',ordinary((batch[0],replace(batch[1],key=k))+batch[2:]))
    reject('wrong top','native',ordinary((replace(batch[0],top=1),)+batch[1:]))
    reject('candidate pair missing','menu',ordinary((batch[0],replace(batch[1],replacements=batch[1].replacements[:-1]))+batch[2:]))
    reject('speed pin','roster',ordinary((replace(batch[0],speed=3.),)+batch[1:]))
    reject('changed feature','projection',ordinary((replace(batch[0],context=(.125,)+batch[0].context[1:]),)+batch[1:]))
    reject('other program','software',ordinary(token=dict(b,common=dict(b['common'],program=fake('other')))))
    x=ordinary()
    mask=targets[k][1].copy()
    mask[29]=0
    x['source'].t={**targets,k:(targets[k][0],mask)}
    held=reject('invalid 30th bit','mask',x,1)
    wrong('restart on failed cohort','once',lambda:held.fit_one(seed,**x))
    check('no second read',x['source'].seen,[k])
    calls=[]
    def fetch(s):
        calls.append(s)
        return s,*targets[s]
    cur=cg.Once(tuple(targets),fetch)
    check('first read',exact(cur.take(k),targets[k][0]),True)
    wrong('duplicate window','cursor',lambda:cur.take(k))
    wrong('already failed','cursor',lambda:cur.take(batch[1].key))
    check('cursor invocation count',calls,[k])
    arr=np.array([0.,1.,np.inf,2.])
    check('threshold equality',cg.firing(arr,1.).tolist(),[False,False,False,True])
    bad=np.isfinite(arr)&(arr>=1.)
    check('inclusive threshold mutant',exact(cg.firing(arr,1.),bad),False)
    tiny=np.zeros((3,30,2))
    tiny[1]=1.
    cal=cg.calibration(tiny,np.array([2.,2.,2.]),np.arange(3))
    check('right boundary',cg.lookup(cal,2.)[1],0)
    check('one empty fallback',cg.lookup(cal,1.)[1],1)
    wrong('double empty','double empty',lambda:cg.lookup(cal,.25))
    data=json.loads(original)
    rowlist=data['model']['rows']
    rows=[dict(r,tau=float(r['tau'])) for r in rowlist]
    wrong('nonzero noise','pool order',lambda:cg.choose([dict(rows[0],kappa=.1)]+rows[1:]))
    wrong('non-grid scale','pool order',lambda:cg.choose([dict(rows[0],lam=0.)]+rows[1:]))
    wrong('drop one grid point','pool size',lambda:cg.choose(rows[:-1]))
    tol=[dict(r,U=-1.,rate=.75) for r in rows]
    tol[384].update(U=0.,rate=0.)
    tol[12]['U']=1e-6
    check('inclusive tolerance',cg.choose(tol)['row'],384)
    alternate=[dict(r) for r in tol]
    alternate[12]['U']=float(np.nextafter(1e-6,np.inf))
    check('outside tolerance',cg.choose(alternate)['row'],12)
    good=data['model']['winner']
    altered=dict(good,tau=1234567.25)
    check('one altered gate rejected by independent comparison',ref.compare(good,altered),False)
    data['model']['winner']=altered
    wrong('output tamper','readback',lambda:cg.validate_output(encode(data),original))

def main():
    global cg,ref,runtime
    script,plan=sys.argv[1:]
    check('script.before',sha(Path(__file__).read_bytes()),script)
    check('plan.before',sha((D/'PLAN_O.tsv').read_bytes()),plan)
    check('python',sha(Path(sys.executable).read_bytes()),PY)
    check('numpy',sha(Path(np.__file__).read_bytes()),NP)
    runtime=sha(encode(dict(python=PY,numpy_init=NP,version=np.__version__)))
    print("PC synthetic runtime",runtime)
    cg=verified('cg_single',ENG)
    ref=verified('reference_o',ORACLE)
    check('frozen grids',(cg.ALPHA,cg.LAMBDA,cg.RHO,cg.TOL_MM),
          (ref.J.ALPHAS_B,ref.J.LAM_GATED_B,ref.PC.RHOS,ref.PC.SEL_TOL_MM))
    check('column sequence',cg.COLUMNS==ref.truthless_columns(),True)
    check('entry seeds',cg.SEEDS,SEEDS)
    h=cohort()
    for seed in SEEDS:
        batch,t=cases(seed)
        b=issue(seed,batch)
        check(str(seed)+' design',(len(batch),len(set(w.day for w in batch)),len(set(w.recording for w in batch))),
              (36,12,18))
        if seed==SEEDS[0]:
            first=batch,t,b
        if seed==SEEDS[1]:
            for key in ('common','seed link'):
                def crossover():
                    fake_b=issue(seed,batch)
                    if key=='common':
                        fake_b['common']['group_map']=fake('changed-map')
                    else:
                        fake_b['system']['checkpoint']=first[2]['system']['checkpoint']
                    args=arguments(seed,batch,t,fake_b)
                    sandbox=cohort()
                    sandbox.reserved[SEEDS[0]]=first[2]
                    wrong('cross-system '+key,key,lambda:sandbox.fit_one(seed,**args))
                    check(key+' calls',args['source'].seen,[])
                crossover()
        result=artificial(seed,batch,t,b,h)
        if seed==SEEDS[0]:
            sealed=result
    check('three synthetic seeds',h.census(),dict(attempted_reads={k:36 for k in SEEDS},
          total=108,unique=36,completed=list(SEEDS),blocked=False))
    bad_examples(*first,sealed)
    check('script.after',sha(Path(__file__).read_bytes()),script)
    check('plan.after',sha((D/'PLAN_O.tsv').read_bytes()),plan)
    check('engine.after',sha((D/'cg_single.py').read_bytes()),ENG)
    check('oracle.after',sha((D/'reference_o.py').read_bytes()),ORACLE)
    print("PASS SYNTHETIC ONLY checks",checks,"including expected cg.Invalid",negative)

if __name__=='__main__':
    main()
