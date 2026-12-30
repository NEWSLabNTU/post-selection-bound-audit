"""Only PC_SYNTHETIC. Child fixtures use the pinned fit_one, never a real reader."""
from multiprocessing import get_context
from pathlib import Path
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
OUT = HERE/'records'
T5 = HERE.parents[6]
STEP = T5/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o'
sys.path.insert(0,str(HERE))
import cg_supervisor_o as api

raw = (STEP/'cg_single.py').read_bytes()
if api.digest(raw)!=api.PROGRAM:
    raise AssertionError('engine source')
cg = ModuleType('cg_single')
sys.modules['cg_single'] = cg
exec(compile(raw,'cg_single.py','exec'),vars(cg))
np = cg.np
A,B,C = cg.SEEDS


def check(label,actual,expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:
        raise AssertionError(label)


def h(text):
    return api.digest(text.encode())


def rows(seed):
    days = {'day%02d'%i:'toy' for i in range(10)}
    mapping = cg.ordered_folds(days)
    answer=[]
    for i,day in enumerate(days):
        menu = i!=9
        answer.append(cg.Window('fiction-%02d'%i,day,'toy','record%d'%i,mapping[day],2.,
            32 if menu else 30,('slot',) if menu else (),
            tuple((o,0) for o in range(1,32)) if menu else (),
            tuple(float(i+j) for j in range(18)),np.full((6,30,2),(i+seed-A)*.01),
            np.array([.5,.1,.1,.1,.1,.1]),0))
    return tuple(answer)


def binding(case,seed):
    d = cg.project(rows(seed))
    common = {k:h('common-'+k) for k in cg.COMMON}
    common.update(runtime=h('pc'),program=api.PROGRAM,columns=d['columns'],roster=d['roster'])
    if case=='drift' and seed==B:
        common['features']=h('other')
    system={k:h(case+str(seed)+k) for k in cg.PER_SEED}
    system['projection']=d['projection']
    if case=='reused' and seed==B:
        system['authorization']=h(case+str(A)+'authorization')
    return cg.canonical(dict(seed=seed,arm=cg.ARM,profile='PC_SYNTHETIC',
                             windows=10,days=10,common=common,system=system))


def make(case):
    def root(suffix):
        p=OUT/(case+'_'+suffix)
        p.mkdir()
        m=p.stat()
        return api.Root(str(p),m.st_dev,m.st_ino)
    ts=tuple(api.Ticket(s,case+str(s),api.digest(binding(case,s))) for s in cg.SEEDS)
    return api.Plan(case,'PC_SYNTHETIC',h('pc'),ts,root('admin'),root('private'))


def child(plan,seed):
    case = plan.batch
    windows = rows(seed)
    expected = api.digest(binding(case,seed))
    events = []
    used = []
    def allow(s,p,stage):
        return (s,p)==(seed,expected) and not (case=='withdraw' and stage=='open')
    class Source:
        def fetch(self,key):
            used.append(key)
            return key,np.zeros((30,2)),np.ones(30,dtype=bool)
        def finish(self,n):
            events.append('closed')
            return case!='badclose' and n==len(used)
    def start(s,p):
        api.need((s,p)==(seed,expected) and not events,'opening')
        for entry in ('slot','consumed','opening'):
            api._record(plan,s,entry)
        events.extend(('activation','h5'))
        source=Source()
        source.seed,source.binding_sha256=s,p
        return source
    def audit(s,p):
        return dict(seed=s,binding_sha256=p,activations=events.count('activation'),
            h5_checks=events.count('h5')+int(case=='account'),fetches=len(used),
            unique=len(set(used)),keys_sha256=api.digest(cg.canonical(used)),
            closed=events.count('closed')==1)
    def seal(r):
        # Synthetic administrative evidence only. No access rights are changed.
        api.need(events==['activation','h5','closed'] and used==[w.key for w in windows],
                 'access trace')
        api._mark(plan,seed,'toy-seal',dict(identity=r['output_sha256']))
        return True
    api.worker_exit(plan,seed,engine=cg,binding_bytes=binding(case,seed),rows=windows,
                    authorize=allow,open_source=start,audit_source=audit,seal=seal)
    if case=='nonzero':
        raise SystemExit(7)


def one(plan,seed):
    def launch(s):
        p = get_context('spawn').Process(target=child,args=(plan,s))
        p.start()
        return p
    def confirm(r):
        return plan.batch!='unsealed' and r['exit']==0 and api._record(
            plan,seed,'toy-seal')==dict(identity=r['output_sha256'])
    def reconcile(r):
        return (plan.batch!='unknown' and r['audit']['fetches']==10 and r['exit']==0
                and api._record(plan,seed,'exit')['pid']==r['pid'])
    return api.supervise(plan,seed,authorize=lambda *_:True,launch=launch,
                         confirm_seal=confirm,reconcile=reconcile)


def refuse(title,call,error,reason=None):
    try:
        call()
    except error as exc:
        check(title,str(exc) if reason else type(exc).__name__,reason or error.__name__)
        return
    raise AssertionError(title)


def exists(plan,seed,suffix):
    return (plan.admin.checked()/(str(seed)+'.'+suffix)).exists()


def main():
    check('PC only',cg.ARM,api.ARM)
    plan=make('good')
    refuse('early 07',lambda:one(plan,B),FileNotFoundError)
    check('no early slot',exists(plan,B,'slot'),False)
    for seed in cg.SEEDS:
        check('only public fields',one(plan,seed),dict(seed=seed,status='ACCOUNTED'))
        record=api._record(plan,seed,'closed')
        check('true exit',record['exit'],0)
        check('private accounting',tuple(record['audit'][k] for k in
              ('activations','h5_checks','fetches','unique','closed')),(1,1,10,10,True))
    refuse('duplicate',lambda:one(plan,A),FileExistsError)
    for case in ('drift','reused'):
        p=make(case)
        check(case+' initial',one(p,A)['status'],'ACCOUNTED')
        refuse(case,lambda:one(p,B),api.Hold,'child exit')
        check(case+' before open',(exists(p,B,'consumed'),exists(p,B,'opening')),(True,False))
    for case,reason,rc,opened,access,sealed in (
         ('badclose','child exit',1,True,False,False),
         ('account','child exit',1,True,False,False),
         ('withdraw','child exit',1,False,False,False),
         ('occupied','child exit',1,True,True,False),
         ('nonzero','child exit',7,True,True,True),
         ('unsealed','seal evidence',0,True,True,True),
         ('unknown','reconciliation',0,True,True,True)):
        p=make(case)
        if case=='occupied':
            api._once(p.private,str(A)+'.cg-dev',b'fiction')
        refuse(case,lambda:one(p,A),api.Hold,reason)
        check(case+' actual child exit',api._record(p,A,'exit')['exit'],rc)
        check(case+' durable state',tuple(exists(p,A,x) for x in
            ('slot','consumed','opening','access','sealed','closed')),
            (True,True,opened,access,sealed,False))
        refuse(case+' no advance',lambda:one(p,B),FileNotFoundError)
        refuse(case+' no retry',lambda:one(p,A),FileExistsError)
        if case=='occupied':
            check('existing unchanged',api._read(p.private,str(A)+'.cg-dev')==b'fiction',True)
            refuse('readback differs',lambda:api._exact(p.private,str(A)+'.cg-dev',b'fiction!'),
                   api.Hold,'readback')
    print('RESULT: PASS')


if __name__=='__main__':
    main()
