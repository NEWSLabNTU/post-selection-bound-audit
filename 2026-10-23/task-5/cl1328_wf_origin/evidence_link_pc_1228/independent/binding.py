"""Pure PC contract. NO verification of signatures, acquisition, access right, or release here.

The original independently trusted controller must supply both authenticators.
They return projections of verified records, never user booleans or actual files.
A match is only a relation among attestations. No externally supplied text is echoed.
"""
from typing import Protocol

RUN = 'WF-MAIN-CL1313-a01'
HOST = 'newslab-server-241'
OP = '01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
SEEDS = (20261006, 20261007, 20261008)
STEPS = (('prelabel', None), *(('seed', s) for s in SEEDS), ('pool', None))
WRITERS = ('supervisor','parent','operator_main','output','reduced','receipt',
           'item7','readers39/items18_k31')
MEMBERS = ('ADMIN_PRIVATE.json', 'NATIVE_PRIVATE.json', 'REDUCED.bin')
POOL = ('CORE_PRIVATE.json', 'SUPPLEMENT_PRIVATE.json')
AGREE, LACK, BAD = 'MATCH', 'UNPROVEN', 'CONFLICT'
EMPTY = object()

class Reference(Protocol):
    def authenticated_reference(self, run, purpose, handle):
        """Independent, previously authenticated historical anchors. None if unavailable."""
class Custody(Protocol):
    def authenticated_custody(self, run, purpose, handle):
        """Authenticated administrative projections tied to original bytes. None if unavailable."""

def field(d, key):
    if type(d) is dict:
        return d.get(key, EMPTY)
    if type(d) in (list,tuple) and type(key) is int and 0 <= key < len(d):
        return d[key]
    return EMPTY

def get(d, *keys):
    for k in keys:
        d=field(d,k)
    return d

def join(*checks):
    if BAD in checks:return BAD
    if not checks or any(x!=AGREE for x in checks):return LACK
    return AGREE

def eq(*xs):
    known=[v for v in xs if v is not EMPTY]
    if any(type(v)!=type(known[0]) or v!=known[0] for v in known):return BAD
    return AGREE if len(known)==len(xs) else LACK

def pin(*xs):
    for v in xs:
        if v is EMPTY:continue
        if type(v) is not str or len(v)!=64 or len(set(v))==1 or any(c not in '0123456789abcdef' for c in v):
            return BAD
    return eq(*xs)

def pos(*xs):
    if any(v is not EMPTY and (type(v) is not int or v<=0) for v in xs):return BAD
    return eq(*xs)

def count(xs,n):
    if xs is EMPTY:return LACK
    return AGREE if type(xs) in (tuple,list) and len(xs)==n else BAD

def identity(record):
    return join(*(eq(v,field(record,k)) for k,v in (
        ('run',RUN),('host',HOST),('op',OP),('attempt',1),('downstream_release',False))))

def _chain(i, plan, links, row, parent, pids):
    kind,seed=STEPS[i]
    start,commit,wait,exitrow=(field(row,k) for k in ('start','commit','wait','exit'))
    previous=plan if i==0 else field(links,i-1)
    pid=field(commit,'pid')
    checks=[pin(field(links,i),field(exitrow,'digest')),
            pin(field(exitrow,'wait'),field(wait,'digest')),
            pin(field(exitrow,'commit'),field(commit,'digest')),
            pin(field(start,'digest'),field(commit,'start'),field(wait,'start')),
            pin(previous,field(start,'previous'),field(commit,'previous')),
            pin(plan,field(start,'plan'),field(commit,'plan')),
            eq(i,field(start,'index')),eq(kind,field(commit,'role')),eq(seed,field(commit,'seed')),
            pos(parent,field(start,'parent'),field(commit,'parent'),field(wait,'parent')),
            pos(pid,field(wait,'pid'),field(exitrow,'pid')),
            eq(0,field(wait,'rc'),field(exitrow,'rc'))]
    if type(pid) is int:
        if pid in pids or pid==parent:checks.append(BAD)
        pids.add(pid)
    times=[field(d,'at') for d in (start,commit,wait)]
    checks.extend(pos(x) for x in times)
    if all(type(x) is int for x in times) and times!=sorted(times):checks.append(BAD)
    return join(*checks)

def compare(ref_source:Reference, site_source:Custody, ref_handle, site_handle):
    """Return fixed status keys only. Does not execute, query or sign. No public data path."""
    answer={'downstream_release':False,'scope':'RELATIONS_ONLY'}
    if ref_source is None or site_source is None or ref_source is site_source:
        return dict(answer,source=LACK,overall=LACK)
    try:
        r=ref_source.authenticated_reference(RUN,'ADMIN_BINDING_ONLY',ref_handle)
        c=site_source.authenticated_custody(RUN,'ADMIN_BINDING_ONLY',site_handle)
        if r is None or c is None:return dict(answer,source=LACK,overall=LACK)
        if r is c or type(r) is not dict or type(c) is not dict:
            return dict(answer,source=BAD,overall=BAD)
        a,b,order,ack,loaded,chain=(field(c,k) for k in
            ('9763','9767','9771','9772','runtime','chain'))
        checks={'identity':join(identity(r),identity(c),identity(order)),
                'origin_separation':pin(field(r,'origin')),'custody_origin':pin(field(c,'origin'))}
        if checks['origin_separation']==checks['custody_origin']==AGREE and r['origin']==c['origin']:
            checks['origin_separation']=BAD
        for k,rec in (('9763',a),('9767',b),('9771',order),('9772',ack)):
            checks[k+'.source']=join(eq(int(k),field(rec,'n')),eq(0,field(rec,'rc')),
                pin(get(r,'meta',k),field(rec,'meta')))
        tree=field(r,'tree')
        checks['9763.entry']=join(pin(tree,field(a,'tree')),eq(False,field(a,'issued')))
        checks['9767.install']=join(pin(tree,field(b,'tree')),eq(False,field(b,'issued')),
            pin(field(r,'archive'),field(b,'archive')),pin(field(r,'manifest'),field(b,'manifest')),
            pin(field(r,'prepared'),field(b,'prepared')))
        checks['9771.order']=join(eq('WF_SUMMARY_ONLY',field(order,'scope')),
            eq(list(SEEDS),field(order,'seeds')),pin(field(r,'tree'),field(order,'tree')),
            pin(field(r,'envelope'),field(order,'envelope')),
            pin(field(r,'manifest'),field(b,'manifest'),field(order,'manifest'),field(order,'reviewed_manifest')),
            pin(field(r,'prepared'),field(b,'prepared'),field(order,'prepared')))
        checks['9772.start']=join(pin(field(r,'envelope'),field(order,'envelope'),field(ack,'envelope')),
            pos(field(ack,'pid'),field(loaded,'callback_pid')))
        for k in ('handler','receiver'):
            checks[k+'.bound']=pin(field(r,k),field(order,k),get(order,'scope_programs',k))
            checks[k+'.loaded']=pin(field(r,k),field(order,k),field(loaded,k))
        checks['runtime.install']=join(pin(tree,field(loaded,'tree')),
            pin(field(r,'envelope'),field(loaded,'envelope')),
            pin(field(b,'manifest'),field(loaded,'manifest')),
            pin(field(b,'prepared'),field(loaded,'prepared')),
            pin(field(r,'plan'),field(loaded,'plan'),field(chain,'plan')))
        for k in WRITERS:
            checks['writer.'+k]=pin(get(r,'writers',k),get(loaded,'writers',k))
        links=field(chain,'exits')
        rows=field(chain,'records')
        plan=field(r,'plan')
        checks['chain']=join(pin(field(r,'internal'),field(chain,'internal')),
            eq(False,field(chain,'downstream_release')),count(links,5),count(rows,5))
        prefix=join(*checks.values())
        per={}
        pids=set()
        for i,(role,s) in enumerate(STEPS):
            row=field(rows,i)
            tag=role if s is None else str(s)
            link=_chain(i,plan,links,row,field(chain,'parent'),pids)
            members={}
            for k in (MEMBERS if role=='seed' else POOL if role=='pool' else ()):
                members[k]=pin(get(row,'commit','files',k))
            named=join(*members.values()) if members else AGREE
            prefix=join(prefix,link,named)
            part={'commit_link':link,'recorded_members':members,'through_step':prefix}
            if members:
                # Separate independent historical comparison. Never compare a payload.
                echoes={k:pin(get(r,'member_evidence',tag,k),get(row,'commit','files',k)) for k in members}
                part['independent_members']=echoes
                part['linked_and_independent']=join(prefix,*echoes.values())
            per[tag]=part
        answer.update(source=checks,steps=per,through_pool=prefix,
                      overall=join(prefix,*(x['linked_and_independent'] for x in per.values()
                                            if 'linked_and_independent' in x)))
        return answer
    except Exception:
        return dict(answer,source=LACK,overall=LACK)
