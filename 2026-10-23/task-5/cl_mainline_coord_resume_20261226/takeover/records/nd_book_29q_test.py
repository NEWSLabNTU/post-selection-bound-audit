"""Local, inert fixtures only. Never call a worker, issuer or holder."""
from pathlib import Path
from types import ModuleType, SimpleNamespace
from hashlib import sha256
from copy import deepcopy
import json
import sys

D = Path(__file__).resolve().parent
def demand(v):
    if not v:
        raise AssertionError('fixture')


def load():
    demand(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    demand(sys.version_info[:2] == (3,12) and len(sys.argv) == 4)
    for name, approved in zip(('nd_book_29q_plan.txt', 'nd_book_29q_test.py', 'nd_book_29q.py'),sys.argv[1:]):
        path = D/name
        b = path.read_bytes()
        demand(sha256(b).hexdigest() == approved)
        print(name, approved)
    m = ModuleType('synthetic_nd_book')
    m.__file__ = str(path)
    exec(compile(b,str(path),'exec'), m.__dict__)
    return m


nd = load()
G, M = nd.G, nd.M
origin = nd.frame12860()
print('Administrative sample only',origin.number,'Taipei deadline_ns',origin.end)
now = origin.sampled_ns+100000000000
nd.time = SimpleNamespace(time_ns=lambda: now)
evidence = nd.pin(b'fictional controller ledger for unit tests only')
args = dict(attempt='SYNTHETIC-ONLY', admitted_ns=now, evidence=evidence)
rows = dict(other_control=(32*M,0,64,0),other_private=(16*M,0,18,0))
costs = dict(rows=rows, directory_and_metadata_bytes=M, max_decimal_digits=4300,
             owner_costs_checked=True, deployment_bound=True, observer_bound=True)
rejects = []


def reject(name, fn, *a, **kw):
    try:
        fn(*a, **kw)
    except ValueError as e:
        rejects.append(name)
        print('rejected',name, str(e))
    else:
        raise AssertionError(name)


def replacement(*, free=384*M, nodes=576, cpus=24, tasks=16,
                available=88*G, limits=None, **changes):
    # Local mock packet, no file or SSH record is changed.
    d = json.loads(origin.stdout)
    data, q = d['frame'], d['quota']
    data['affinity'] = list(range(cpus))
    data['home'].update(free_bytes=free,free_inodes=nodes)
    data['sample'].update(end_ns=origin.sampled_ns+1,usable_bytes=available,
                          quota_microcores=cpus*1000000,affinity_count=cpus,
                          pid_headroom=tasks)
    q.update(free=[free,nodes],account_candidate=[free,nodes])
    out = nd.receiver.wire(d)
    meta = dict(host='10.4.42.241', n=900000001, rc=0, request_sha256=nd.receiver.REQUEST,
                stdout_sha256=nd.pin(out),stderr_sha256=nd.pin(b''),synthetic=True)
    raw = nd.receiver.wire(meta)
    a = dict(number=meta['n'], stdout=out, stderr=b'', meta_raw=raw, wrapper_rc=0,
             stdout_pin=nd.pin(out), meta_pin=nd.pin(raw), projection=nd.pin(nd.receiver.wire(data)),
             sampled_ns=origin.sampled_ns+1, end=origin.end+60*10**9, scope_evidence=evidence,
             unit=4096, limits=limits or {r:(None,None) for r in nd.finite.ROLES})
    return nd.next_frame(**{**a,**changes})


def evaluate(frame):
    plan = nd.proposal(frame, **args)
    echo = nd.reservation(plan)
    decision = nd.choose(plan, **costs)
    terms, budget = nd.for_holder(plan,decision,echo)
    supply, group, by_cell = decision.choice
    demand(len(group)==1 and group[0].cell=='NDPNet' and set(by_cell)=={'NDPNet'})
    demand(echo == by_cell['NDPNet'] and echo is not by_cell['NDPNet'])
    demand(terms['confirmed_row'] == ('NDPNet',86400,32*G,frame.sampled_ns,frame.end))
    demand(supply.cpu_ids==(23,) and group[0].cpu==23 and group[0].threads==8)
    demand(len(supply.pending)==3 and supply.pending[-1]==(nd.dt.ref,32*G,0))
    demand(decision.outstanding==(192*M,192) and decision.external=='UNKNOWN')
    demand(terms['scope']['scratch']==192*M and terms['scope']['inodes']==384)
    demand(terms['chosen'][0]['rss_margin']==5138993031)
    spare = supply.available - sum(v-w for _,v,w in supply.pending)-32*G-8*G
    demand(spare==(1877049344 if frame.number==12860 else 0))
    demand(supply.free_bytes==(193508405248 if frame.number==12860 else 192*M))
    print('OK projection',frame.number,'cpu=23 tasks=8 extra_rss_bytes',spare,
          'disk_after_prior',supply.free_bytes,'exact independent echo',
          'separate 128MiB/256 + 64MiB/128 EXTERNAL_UNKNOWN')
    return plan, echo, decision, budget


plan, echo, decision, budget = evaluate(origin)
evaluate(replacement())
for part, size in [('admin',nd.ADMIN), ('private',nd.PRIVATE)]:
    demand(budget.apply(part,size,lambda:7)==7)
demand(budget.finish({'admin':nd.ADMIN,'private':nd.PRIVATE}))
reject('post-close',budget.apply,'admin',(0,0),lambda:None)
_, small = nd.for_holder(plan,decision,echo)
reject('private-overrun',small.apply,'private',(64*M+1,1),lambda:None)
reject('after-overrun',small.finish,{'admin':(0,0),'private':(0,0)})
reject('bad-meta',replacement,wrapper_rc=1)
reject('receipt-pin',replacement,meta_pin='0'*64)
reject('projection',replacement,projection='1'*64)
reject('missing-cpu',replacement,cpus=23)
reject('task-headroom',replacement,tasks=15)
reject('stale-frame-replay',replacement,number=12860)
reject('old-deadline-extension',nd.proposal,origin._replace(end=origin.end+1),**args)
reject('wrong-generation',nd.reservation,plan._replace(generation='a'*64))
reject('duplicated-dt',nd.proposal,origin,additional=(nd._base[-1],),**args)
for name, options in [('one-lower-ram',dict(available=88*G-1)),
                      ('one-lower-inodes',dict(nodes=575)),
                      ('one-block-lower',dict(free=384*M-4096)),
                      ('external-ceiling',dict(limits={k:(384*M-1,None) for k in nd.finite.ROLES}))]:
    reject(name,nd.reservation,nd.proposal(replacement(**options),**args))
for field in ('deployment_bound','observer_bound','owner_costs_checked'):
    reject(field,nd.choose,plan,**{**costs,field:False})
for name, patch in [('admin-ceiling',{'other_control':(128*M,0,10,0)}),
                    ('private-ceiling',{'other_private':(64*M+1,0,10,0)}),
                    ('private-inodes',{'other_private':(M,0,129,0)}),
                    ('over-credit',{'other_private':(M,M+1,5,0)})]:
    reject(name,nd.choose,plan,**{**costs,'rows':{**rows,**patch}})
nd.choose(plan,**{**costs,'rows':{**rows,'other_private':(65*M,M,129,1)}})
for key, value in [('cpu',22),('cpu',23.0),('placement','x'),('row',list(echo['row']))]:
    reject('echo-'+key,nd.for_holder,plan,decision,{**echo,key:value})
e = deepcopy(echo)
e['resources']['commitments'].pop()
reject('forgot-DT',nd.for_holder,plan,decision,e)
now = origin.end-1
nd.for_holder(plan,decision,echo)
now += 1
reject('at-expiry',nd.for_holder,plan,decision,echo)
now = origin.sampled_ns+1
reject('early',nd.reservation,plan)
print('rejections',len(rejects),'no actual reservation, private input, station, installer or worker')
print('RESULT: PASS')
