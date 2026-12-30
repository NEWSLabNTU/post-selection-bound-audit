"""Single isolated 28J acceptance. Only the adapter, 28I API, local plan and receipt are read."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import copy,json,sys,types,traceback

W = Path(__file__).resolve().parent
SELF = Path(__file__).resolve()
OLD = W.parent/'aux_28i'/'nm10_i.py'
NEW = W/'nm10_parent.py'
PLAN = W/'PLAN_NM10_PARENT_28J.md'
RECEIPT = W/'CLAIMS_PLAN_NM10_PARENT_28J.txt'
PINS = ((SELF,sys.argv[1]),(OLD,'0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9'),
        (NEW,'f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb'),
        (PLAN,sys.argv[2]),(RECEIPT,sys.argv[3]))


def sha(x):
    return sha256(x).hexdigest()


def encode(d):
    return (json.dumps(d,sort_keys=True,indent=1,ensure_ascii=False)+'\n').encode()


def load_module(path, raw):
    name=path.stem
    m=types.ModuleType(name)
    sys.modules[name]=m
    exec(compile(raw,str(path),'exec'),m.__dict__)
    return m


def check(f):
    def eq(name,x,y):
        print(name,'observed',repr(x),'expected',repr(y),file=f,flush=True)
        if type(x) is not type(y) or x!=y:
            raise AssertionError(name)

    def bind():
        raw={p:p.read_bytes() for p,_ in PINS}
        for p,d in PINS:
            eq(p.name,sha(raw[p]),d)
        rec=raw[RECEIPT].decode('utf-8-sig').splitlines()
        eq('plan receipt',rec[-1],'RESULT: PASS')
        eq('filled',[s for s in rec if s.startswith('draft sha256 after fill:')],
           ['draft sha256 after fill: '+sys.argv[2]])
        return raw

    raw=bind()
    i=load_module(OLD,raw[OLD])
    a=load_module(NEW,raw[NEW])
    counts=[0,0]
    def good(name,x,y):
        eq(name,x,y)
        counts[0]+=1

    def bad(name,code,fun,*args):
        try:
            fun(*args)
        except ValueError as ex:
            eq(name,str(ex),code)
        else:
            eq(name,'ACCEPTED',code)
        counts[1]+=1

    # Hand-written expected layouts independent of the receiving code.
    keys=['羽','B','a']
    listing=b''.join((json.dumps(dict(index=z,window_id=w,n_slots=k,n_candidates=n,all_equal=True),
                                  ensure_ascii=False)+'\n').encode()
                     for z,(w,k,n) in enumerate(zip(keys,[32,2,32],[5,0,1])))
    all_rows=[('羽',2,187),('B',0,2),('a',1,63)]
    cand_rows=[('羽',2,155),('a',1,31)]
    seed=20261006
    common=dict(seed=seed,schema='cl829-mtr-ledger-job-v1',mode='real',packing='formal',
                order='natural',selection='all',batch=128,strict=False,workers=2,
                windows_jsonl='toy-list',windows_jsonl_sha256=sha(listing),
                input_producer='toy-builder',windows_total=3,checkpoint_sha256=sha(b'toy-model'),
                gpu_name='mock')
    main_raw=encode(dict(common,kind='ledger',purpose='production',name='toy-formal',out='main'))
    scope=i.Scope('MTR/nuPlan/dev','06','toy-batch',common['checkpoint_sha256'],sha(listing),
                  'toy-view','toy-order','toy-rank',sha(main_raw))
    q=dict(schema='cl829-mtr-118-queue-v1',seed=seed,python=['toy-python'],cards={'gpu0':'X','gpu1':'Y'},
           tasks=[dict(name='externalF',kind='external',on={})],files=dict(a.PROGRAM))
    cpu={}
    def command(name,needs,tool,*args):
        cmd=['toy-python','-B',tool+'.py']+list(args)
        q['tasks'].append(dict(name=name,kind='command',on={'cpu':dict(needs=needs,cmd=cmd)}))
        cpu[name]=dict(task=name,lane='cpu',rc=0,t='toy',**{'pass':True})

    command('rbF',['externalF'],'readback_ledger','main',sha(main_raw),'toy-list',
            scope.inputs,'3','252','read-main')
    def readout(job,ledger,noise,windows,actions):
        return dict(problems=[],n_problems=0,windows=windows,actions=actions,
                    ledger_jsonl_sha256=ledger,job_sha256=job,packing='formal',noise=noise,
                    checkpoint_sha256=scope.weights,device='mock',largest_probability_sum_error=0,
                    **{'pass':True})

    # Six toy roles corresponding solely to the two lanes of the 06 format.
    jobs={}
    for task,method,zero,index in [('v','N2',True,0),('r','N1',True,0),('p','N2',False,1),
                                   ('w','N1',False,0),('b','N1b',False,0),('t','N2',False,0)]:
        item=i.Item(task,method,'ZERO' if zero else 'POS','toy-coverage-'+task)
        on={}
        for lane in ('gpu0','gpu1'):
            j=dict(common,kind='noise',name='job-'+task+'-'+lane,method=method,zero=zero,
                   purpose='check' if zero else 'production',out='dir-'+task,amplitude_index=index,
                   release='release-'+task+'-'+lane,gpu_uuid=q['cards'][lane])
            job=encode(j)
            h=sha(job)
            core=sha(json.dumps({k:v for k,v in j.items() if k!='release'},
                                sort_keys=True,separators=(',',':')).encode())
            on[lane]=dict(needs=['rbF'],job='card-'+j['name'],job_sha256=h,release=j['release'],
                          job_core_sha256=core,program='ledger_4090_r3.py')
            q['files'][on[lane]['job']]=h
        q['tasks'].append(dict(name=task,kind='ledger',on=on))
        done=dict(task=task,lane='gpu1',rc=0,waits=0,continued=0,t='toy',**{'pass':True})
        source=b'toy-only '+h.encode()
        rel=dict(schema='cl829-mtr-ledger-release-v1',seed=seed,job_core_sha256=core,
                 release_doc_sha256=sha(source),release_doc='toy')
        jobs[task]=(item,index,done,job,rel,source)
        limits=['3','252'] if method=='N2' else ['2','186']
        command('rb'+task,[task],'readback_ledger',j['out'],h+','+on['gpu0']['job_sha256'],
                'toy-list',scope.inputs,*limits,'read-'+task)
        if zero:
            command('gate'+task,[task,'rbF'],'judge_noise_prod',task.upper(),'main',j['out'],
                    *limits,'result-'+task)

    qb=encode(q)
    c=a.Receiver(scope,qb,sha(qb),listing)
    formal=c.main('externalF',main_raw)
    anchor=c.readback(formal,cpu['rbF'],{'read-main':readout(sha(main_raw),sha(b'main'),{},3,252)})
    got={k:c.noise(*args) for k,args in jobs.items()}
    good('P1 selected lane and independent job name',got['v'].info['name'],'job-v-gpu1')
    bad('P1 changed lane','LANE_JOB',c.noise,*jobs['v'][:2],dict(jobs['v'][2],lane='gpu0'),*jobs['v'][3:])
    bad('P1 changed seed','QUEUE_SEED',a.Receiver,replace(scope,seed='08'),qb,sha(qb),listing)
    bad('P1 released document','RELEASE',c.noise,*jobs['v'][:5],b'other')
    bad('P1 different queue pin','QUEUE_SHA',a.Receiver,scope,qb,sha(b'other'),listing)
    good('P2 index zero but positive',(got['t'].info['amplitude_index'],got['t'].item.amplitude),(0,'POS'))
    bad('P2 purpose crossing','NOISE_ROLE',c.noise,replace(jobs['t'][0],amplitude='ZERO'),*jobs['t'][1:])
    bad('P2 amplitude index','NOISE_ROLE',c.noise,jobs['t'][0],1,*jobs['t'][2:])
    bad('P2 formal as member','MAIN_AS_NOISE',c.ledger,formal,b'',{})
    good('P3 N2 all',c.layout(got['t']),all_rows)
    good('P3 N1 filtered after numbering',c.layout(got['r']),cand_rows)
    good('P3 N1b same support',c.layout(got['b']),cand_rows)
    bad('P3 changed original list bytes','LIST_SHA',a.Receiver,scope,qb,sha(qb),listing+b'\n')

    def verdict(rule,passed=True,cause=False):
        stats=(dict(windows=3,rows=252,equal=252,windows_same_inputs=3) if rule=='V' else
               dict(windows=2,rows=186,input_differs=0,kept_order_changes=0,top1_changes=int(not passed),
                    six_above_1mm=0,six_above_01mm=int(cause),all64_above_1mm=0,all64_above_01mm=0,
                    rows_failing=int(not passed),largest_six_mm=int(cause),largest_64_mm=0))
        return dict(gate=rule,counts=stats,cause_needed=cause,**{'pass':passed})
    v=c.gate(anchor,got['v'],cpu['gatev'],{'result-v':verdict('V')})
    r=c.gate(anchor,got['r'],cpu['gater'],{'result-r':verdict('R',True,True)})
    fail=c.gate(anchor,got['r'],dict(cpu['gater'],rc=1,**{'pass':False}),
                {'result-r':verdict('R',False)})
    good('P4 gate without waiting for zero readback',(v.passed,v.cause_needed),(True,False))
    good('P4 R retains cause',(r.passed,r.cause_needed),(True,True))
    good('P4 original fail retained',fail.passed,False)
    bad('P4 wrong zero parent','GATE_ARGS',c.gate,anchor,got['r'],cpu['gatev'],{'result-v':verdict('V')})
    bad('P4 positive substituted','GATE_ROLES',c.gate,anchor,got['t'],cpu['gatev'],{'result-v':verdict('V')})
    bad('P4 false flag','CAUSE_FLAG',c.gate,anchor,got['r'],cpu['gater'],
        {'result-r':dict(verdict('R',True,True),cause_needed=False)})
    bad('P4 rule name','VERDICT',c.gate,anchor,got['v'],cpu['gatev'],{'result-v':dict(verdict('V'),gate='R')})

    members=[]
    for task,run in got.items():
        j=run.info
        meta=dict(method=j['method'],amplitude_index=j['amplitude_index'],zero=j['zero'],windows_numbered=3,
                  noise_rows_sha256=a.PROGRAM['noise_rows.py'],cl286_forward_sha256=a.PROGRAM['cl286_forward.py'])
        n,total,layouts=(3,252,all_rows) if j['method']=='N2' else (2,186,cand_rows)
        ld=sha(('toy-ledger-'+task).encode())
        h=dict(version='mtr-query-ledger-1',kind='noise',packing='formal',batch_size=128,order='natural',
               strict_determinism=False,cache_header_sha256=scope.inputs,model={'checkpoint_sha256':scope.weights},
               flags=dict(device_name='mock',matmul_precision='highest',mode='real',deterministic_algorithms=False),
               window_order=[x[0] for x in layouts],code={'ledger_4090_r3.py':a.PROGRAM['ledger_4090_r3.py']},
               input_producer='toy-builder',job_sha256=run.sha,ledger_jsonl_sha256=ld,noise=meta,
               scientific_ledger=not j['zero'])
        hb=encode(h)
        result=dict(job=j['name'],job_sha256=run.sha,complete=True,windows=n,written=n,missing=0,
                    kept_from_before=0,actions=total,workers=[dict(index=z,error=None) for z in (0,1)],
                    worker_rc=[0,0],program_sha256=a.PROGRAM['ledger_4090_r3.py'],labels_read=False,
                    ledger_jsonl_sha256=ld,header_sha256=sha(hb))
        rb=readout(run.sha,ld,meta,n,total)
        read=c.readback(run,cpu['rb'+task],{'read-'+task:rb})
        ledger=c.ledger(run,hb,result)
        if task=='v':
            good('P5 read and result use selected job',(read.job.sha==run.sha,ledger.job.sha==run.sha),(True,True))
            bad('P5 incomplete result','RESULT',c.ledger,run,hb,dict(result,complete=False))
            bad('P5 worker exit','WORKERS',c.ledger,run,hb,dict(result,worker_rc=[1,0]))
            bad('P5 readback count','READBACK',c.readback,run,cpu['rbv'],{'read-v':dict(rb,actions=251)})
            bad('P5 different header bytes','RESULT',c.ledger,run,hb+b' ',result)
            bad('P5 wrong readback parent','READBACK_ARGS',c.readback,run,cpu['rbt'],{'read-t':rb})
            other=c.readback(run,cpu['rbv'],{'read-v':dict(rb,ledger_jsonl_sha256=sha(b'another'))})
            bad('P5 conflicting ledger id','JOIN',c.member,ledger,other,None,None)
        # Toy opaque draw counts stand in for independently registered counts.
        angles={w:9+ordinal for w,ordinal,num in layouts}
        sizes={187:[128,59],155:[128,27],2:[2],63:[63],31:[31]}
        sides={}
        for w,rank,num in layouts:
            sides[w]=dict(seed=seed,packing='formal',batch_size=128,strict=False,checkpoint_sha256=scope.weights,
                          n_actions=num,batches=sizes[num],noise=dict(method=j['method'],amplitude_index=j['amplitude_index'],
                          zero=j['zero'],window_ordinal=rank,n_angles=angles[w],
                          vectors_sha256=None if j['zero'] else sha(b'toy-vectors')))
        if task=='r':
            bad('P6 missing side','PENDING_SIDE',c.member,ledger,read,None,angles)
            wrong=copy.deepcopy(sides)
            wrong['羽']['noise']['window_ordinal']=1
            bad('P6 filtered renumber','DRAW',c.member,ledger,read,wrong,angles)
            wrong=copy.deepcopy(sides)
            wrong['羽']['batches']=[127,28]
            bad('P6 equal sum wrong batches','TAIL',c.member,ledger,read,wrong,angles)
            bad('P6 wrong independent angle count','DRAW',c.member,ledger,read,sides,dict(angles,a=99))
        member=c.member(ledger,read,sides,angles)
        good('P6 native item '+task,member==i.Member(scope,jobs[task][0],'noise',sha(jobs[task][3]),True,True),True)
        members.append(member)

    inv=tuple(x[0] for x in jobs.values())
    reg=i.Register(scope,'toy-register',True,i.USES,inv)
    order=i.Order(scope,reg.key,'noise_production','toy-order',inv)
    boundary=i.Main('06',scope.main_reference,('toy-ordinary',))
    expected=tuple(i.Member(scope,p[0],'noise',sha(p[3]),True,True) for p in jobs.values())
    prod=i.Production(scope,order.key,'noise_readback','toy-production',True,True,expected)
    args=('noise_score',reg,boundary,order,prod,tuple(reversed(members)))
    ans,follow=c.join(*args,(v,r))
    good('P7 original receiver retains cause without permit',(ans.code,ans.may_execute,follow),
         ('PENDING_NOISE_PERMIT',False,('r',)))
    stopped,_=c.join(*args,(v,fail))
    good('P7 retained failed verdict',(stopped.code,stopped.may_execute),('STOP_ZERO',False))
    bad('P7 wrong member evidence','PRODUCTION_BINDING',c.join,*args[:5],
        (replace(members[0],evidence='wrong'),)+tuple(members[1:]),(v,r))
    print('positive observations',counts[0],'expected',17,'single-field negatives',counts[1],
          'expected',23,file=f,flush=True)
    eq('coverage',counts,[17,23])
    bind()
    print('PASS: 28J buffer adapter only. No real inputs, outputs, execution or authority.',file=f)

with (W/'records/accept_parent.txt').open('x',encoding='utf-8') as f:
    try:
        check(f)
    except Exception:
        traceback.print_exc(file=f)
        raise
print('28J local adapter complete')
