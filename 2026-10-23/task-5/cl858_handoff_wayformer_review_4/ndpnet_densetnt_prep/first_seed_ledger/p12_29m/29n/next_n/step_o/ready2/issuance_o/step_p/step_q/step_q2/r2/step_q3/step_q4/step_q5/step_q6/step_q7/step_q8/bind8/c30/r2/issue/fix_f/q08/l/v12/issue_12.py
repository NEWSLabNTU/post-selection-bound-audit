"""NDPNet 29Q4 protected in-memory projections only. No launcher, authority or CLI.
Use independently authenticated modules at their reviewed locations. No logging.
"""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import time

PINS={
    "B": "386a754b6df671ffdc800af882396d299123aa75c744ab029ad6dee7afffe11c",
    "S": "73168131fdd52d8aaed543b31a1c1d312a1921462b397292e8acfea60109a192",
    "M": "9a84ebd9827bbf9b33db041cf8a5b9e157c7eb1d1c7b92f4bab613570b2898ca",
    "A": "6dc9521b74f408ac8c65dbf781f1a336503f13e25417f9388a5c0072be8595a0",
    "U": "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3",
    "P": "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a",
    "K": "1ddd71f5bc7a60def7d8be4c10566f790bbba40e34e336c8c501eb96d31a6d6b",
    "J": "5ff56a236bdb08d2dcaa5a0caf61732cabefa716ca14c247ee20e2bbc01e4d87",
    "Z": "38059c44adb913bbb273d92b7cfb63d2f87910ba5dee75e4f04895cdfdef73bf",
    "outer": "2981e65409b89c885e919ba74b951df7c99d14bd5df522de07c9eef8145fb655",
    "worker": "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
}
CELL='NDPNet'
ADMIN=(128<<20,256)
PRIVATE=(64<<20,128)

def need(ok):
    if not ok:
        raise ValueError('q4-binding')

def same(a,b):
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
    if isinstance(a,(list,tuple)):
        return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    return a==b

def code(b,key):
    need(type(b) is bytes and sha256(b).hexdigest()==PINS[key])

def check(**mods):
    # Drift check. The original authority must verify bytes BEFORE importing.
    for key,m in mods.items():
        p=Path(m.__file__)
        need(p.is_absolute() and p.resolve(strict=True)==p)
        code(p.read_bytes(),key)

def open_plan(B,frame,*,attempt,admitted_ns,evidence,additional):
    check(B=B)
    plan=B.proposal(frame,attempt=attempt,admitted_ns=admitted_ns,
                    evidence=evidence,additional=additional)
    return plan,B.reservation(plan)

def row_scope(quote,trust,g):
    """The only pre-debit field J.members consumes. No live terms or fake echo."""
    row=quote['row']
    need(type(row) is tuple and len(row)==5 and row[:3]==(CELL,86400,32<<30)
         and all(type(n) is int for n in row[1:]) and row[3]<=quote['admitted_ns']<row[4]
         and same(g['confirmed_row'],list(row)) and same(g['admitted_ns'],quote['admitted_ns'])
         and g['epoch']==trust[2] and quote['cpu']==16 and quote['resources']['cores']==6000000)
    return {'confirmed_row':row}

def bind(S,M,A,J,K,*,client_bytes,parent_bytes,trust,grant_bytes,grant_cap,
         g,witness,quote):
    check(S=S,M=M,A=A,J=J,K=K)
    scope=row_scope(quote,trust,g)
    now=time.time_ns()
    need(quote['admitted_ns']<=now<quote['row'][4])
    M.scope(J,g,witness,scope,trust[2],now,grant_bytes)
    K.terms_ok(J,trust,grant_bytes,trust[2],grant_cap)
    C=M.Bound(client_bytes,M.CLIENT,parent_bytes)
    return S.augment(A,C,trust)

def review(S,M,A,J,K,U,P,*,bill,loader,original_sizes,**context):
    """Independent review. No proposals, derived bytes or issuer from the holder."""
    check(U=U,P=P)
    a,c=bind(S,M,A,J,K,**context)
    return U.independent(P,K,c,a,bill=bill,loader=loader,original_sizes=original_sizes,
                         trust=context['trust'])

def prepare(S,M,A,J,K,U,*,bill,pair,issuer_pin,**context):
    """Original custodian. Keep derived and pair here. Send only proposed for comparison."""
    check(U=U)
    _,c=bind(S,M,A,J,K,**context)
    x=context
    scope=row_scope(x['quote'],x['trust'],x['g'])
    now=time.time_ns()
    need(x['quote']['admitted_ns']<=now<x['quote']['row'][4])
    return U.prepare(M,c,J,K,g=x['g'],witness=x['witness'],terms=scope,
        last_check_ns=now,bill=bill,trust=x['trust'],grant_bytes=x['grant_bytes'],
        grant_cap=x['grant_cap'],issuer_pin=issuer_pin,pair=pair)

def nonnegative(v):
    need(type(v) is tuple and len(v)==2 and all(type(n) is int and n>=0 for n in v))
    return v

def add(*pairs):
    return tuple(map(sum,zip(*(nonnegative(v) for v in pairs))))

def controls(Z,*,unit,parent_files,parent_present,side_files,side_present,
             additional_gross,additional_present):
    """Account each file once. Other charges exclude these files, log and FIFO nodes.
    parent_present/side_present contain names actually reflected in this frame.
    Additional gross includes full support, FIFO metadata and all concurrent peaks.
    """
    check(Z=Z)
    need(type(unit) is int and unit>0)
    gross=Z.measure(parent_files,unit,frozenset())
    pending=Z.measure(parent_files,unit,parent_present)
    need(set(side_files)=={'service_q3.py','worker_q3.py','deploy_q2.py'} and
         type(side_present) is frozenset and side_present<=set(side_files))
    up=lambda n:(n+unit-1)//unit*unit
    for f,key in (('service_q3.py','S'),('worker_q3.py','worker'),('deploy_q2.py','Z')):
        code(side_files[f],key)
    side=(sum(up(len(x)) for x in side_files.values()),len(side_files))
    reflected=(sum(up(len(side_files[f])) for f in side_present),len(side_present))
    credit=tuple(a-b for a,b in zip(gross,pending))
    need(all(n<=g for n,g in zip(nonnegative(additional_present),nonnegative(additional_gross))))
    return (add(gross,side,(up(8<<20),3),additional_gross),
            add(credit,reflected,additional_present))

def compare(U,P,K,*,bill,reviewed,proposed,unit,grant_cap,control,
            private_extra,private_reflected):
    """Independent recomputation for signing. No signature created."""
    check(U=U,P=P,K=K)
    expected,issuer_pin,caps=reviewed
    slots=K.slots(bill)
    need(issuer_pin==expected[slots['issuer_n.py']][0] and
         same(caps,{k:v[1] for k,v in expected.items()}))
    fields=U.approve(P,K,bill,expected,proposed,caps)
    gross,present=control
    need(all(v<=n for v,n in zip(nonnegative(present),nonnegative(gross))))
    need(all(v<=n for v,n in zip(nonnegative(private_reflected),nonnegative(private_extra))))
    rows,extra=U.reserve(P,K,bill=bill,unit=unit,approved_fields=fields,grant_cap=grant_cap,
        control_extra=gross,control_reflected=present,private_extra=private_extra,
        private_reflected=private_reflected)
    validate(rows,unit)
    return fields,rows,extra

def validate(rows,unit):
    need(type(unit) is int and unit>0 and set(rows)=={'other_control','other_private'})
    for k,lim in (('other_control',ADMIN),('other_private',PRIVATE)):
        a,b,c,d=rows[k]
        need(same(rows[k],(a,b,c,d)) and all(type(v) is int for v in (a,b,c,d))
             and 0<=b<=a and 0<=d<=c and 0<a-b<=lim[0] and 0<c-d<=lim[1])
    a,b,c,d=rows['other_control']
    need(a-b>=((8<<20)+unit-1)//unit*unit and c-d>=3)

def evidence(costs,deployment,observer):
    need(costs is True and deployment is True and observer is True)

def choose(B,plan,quote,*,rows,directory_and_metadata_bytes,max_decimal_digits,
           owner_costs_checked,deployment_bound,observer_bound):
    check(B=B)
    evidence(owner_costs_checked,deployment_bound,observer_bound)
    validate(rows,plan.frame.unit)
    need(same(B.reservation(plan),quote))
    return B.choose(plan,rows=rows,directory_and_metadata_bytes=directory_and_metadata_bytes,
        max_decimal_digits=max_decimal_digits,owner_costs_checked=owner_costs_checked,
        deployment_bound=deployment_bound,observer_bound=observer_bound)

def handover(B,plan,decision,echo):
    """Only by the desk after a real debit. Keep the WriteBudget with its authority."""
    check(B=B)
    return B.for_holder(plan,decision,echo)

def check_terms(quote,terms):
    need(set(terms)=={'sample','scope','chosen','confirmed_row'} and
         same(terms['confirmed_row'],quote['row']) and type(terms['chosen']) is tuple)
    need(len(terms['chosen'])==1)
    task=terms['chosen'][0]
    parts=tuple(task.get(k) for k in ('source','other_inputs','fit_draw_retained',
                                      'processes_allocator','rss_margin'))
    need(all(type(n) is int and n>0 for n in parts))
    need(task['cell']==CELL and same(task['tasks'],16) and same(task['wall_limit_s'],86400)
         and same(sum(parts),32<<30) and same(task['scratch'],192<<20)
         and same(task['inodes'],384))

def installation(U,P,K,J,*,outer_bytes,bill,table,loader,derived,pair,approved_fields,
                 issuer_pin,trust,grant_bytes,grant_cap,root,parent_map,index,unit,rows,extra):
    """One private argument map for the independently authenticated outer.install.
    No install here. Use authenticated index, trust, approved_fields and rows.
    """
    check(U=U,P=P,K=K,J=J)
    code(outer_bytes,'outer')
    validate(rows,unit)
    pos=K.slots(bill)['entry_n.py']
    entry=(str(PurePosixPath(root)/pos),approved_fields[pos][0])
    sealed=dict(bill=bill,table=table,loader=loader,derived=derived,pair=pair,
        approval=approved_fields,issuer_pin=issuer_pin,trust=trust,grant_bytes=grant_bytes,
        epoch=trust[2],grant_cap=grant_cap,root=root,entry=entry,parent_map=parent_map,
        index=index,unit=unit,extra=extra)
    candidate,gross=U.verify(P,K,J,sealed=sealed,rows=rows,approved_fields=approved_fields,
                           trust=trust,index=index,parent_map=parent_map)
    need(same(candidate,entry) and same(gross,P.quoted_growth(rows)))
    return dict(sealed=sealed,committed_growth=gross,approved_fields=approved_fields,
                approved_index=index,approved_trust=trust)

def execution(M,K,J,*,quote,terms,entry_pair,parent_home,independent_pin,root,attempt,
              bill,table,parent_map,index,approved_fields,g,witness,trust,grant_bytes,grant_cap):
    """Fresh holder after independent installation readback. No sealed inputs here."""
    check(M=M,K=K,J=J)
    row_scope(quote,trust,g)
    check_terms(quote,terms)
    name=K.slots(bill)['entry_n.py']
    need(same(entry_pair,(str(PurePosixPath(root)/name),approved_fields[name][0])))
    J.key(index)
    now=time.time_ns()
    need(quote['admitted_ns']<=now<quote['row'][4])
    M.scope(J,g,witness,terms,g['epoch'],now,grant_bytes)
    K.terms_ok(J,trust,grant_bytes,g['epoch'],grant_cap)
    return dict(parent_home=parent_home,independent_pin=independent_pin,root=root,
        entry_pair=entry_pair,attempt=attempt,bill=bill,table=table,parent_map=parent_map,
        index=index,approved_fields=approved_fields,g=g,witness=witness,terms=terms,
        trust=trust,grant_bytes=grant_bytes,grant_cap=grant_cap)
