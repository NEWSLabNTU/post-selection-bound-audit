"""NDPNet owner-only order of operations. No CLI, credential or transport.
Use separately authorized trusted software contexts and immutable arguments.
This library verifies content. It cannot authenticate the caller, acquire the
reservation, verify the observer service or consume the external attempt.
No bytes, paths, pins, control objects or errors with values may be logged.
"""
from hashlib import sha256
from pathlib import PurePosixPath
import ast
import re

LOADER='b4cdfe3ff83c104e71d0759718ec935a1b36d069a00b046fa1b12cdb9fb27304'
BILL='cd95728ff52937c20e4714090f8225d39ba268d2cd31aee710d0c4a304006a13'
PAIR={'reference_n.py','landing_pin.py'}
THREE={'issuer_n.py','keeper_n.py','entry_n.py'}
def need(x,k):
    if not x:raise ValueError(k)
def digest(raw):
    need(type(raw) is bytes,'bytes')
    return sha256(raw).hexdigest()
def pin(s):return type(s) is str and re.fullmatch('[a-f0-9]{64}',s) is not None
def pos(x):return type(x) is int and x>0

def originals(loader):
    """Read two constants from C710 as syntax. No import of original bindings."""
    need(digest(loader)==LOADER,'loader')
    node,=[n.value for n in ast.parse(loader).body if isinstance(n,ast.Assign)
           and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='SOURCES']
    need(isinstance(node,ast.Dict),'syntax')
    result={}
    for k,v in zip(node.keys,node.values):
        name=ast.literal_eval(k)+'.py'
        if name in PAIR:
            need(name not in result and isinstance(v,ast.Tuple) and len(v.elts)==2,'source')
            result[name]=ast.literal_eval(v.elts[1])
    need(set(result)==PAIR and all(map(pin,result.values())),'pair')
    return result

def slots(bill):
    need(digest(bill)==BILL,'bill')
    dirs=set()
    names={}
    for row in bill.decode('ascii').splitlines():
        lane,_,rel,_=row.split('\t')
        p=PurePosixPath(rel)
        if lane=='software':dirs.update(p.parents)
        else:
            need(lane=='private' and p.name not in names,'slot')
            names[p.name]=rel
    need(set(names)==PAIR|THREE and all(PurePosixPath(n).parent in dirs for n in names.values()),'layout')
    return names

def terms_ok(J,trust,grant_bytes,epoch,grant_cap):
    need(type(trust) is tuple and len(trust)==3 and J.absolute(trust[0])
         and type(epoch) is str and epoch and trust[2]==epoch,'trust')
    need(digest(grant_bytes)==trust[1],'control')
    need(pos(grant_cap) and 0<len(grant_bytes)<=grant_cap,'control-size')

def pack(J,bill,source,derived,pair,approval,issuer_pin):
    """Approval maps exact bill keys to (independent digest, length, cap).
    All five approvals come from outside this call. No self-signed pins."""
    names=slots(bill)
    need(set(source)==set(pair)==PAIR and set(derived)==THREE and
         set(approval)==set(names.values()),'inventory')
    locks,observed,caps={},{},{}
    for name,n in names.items():
        h,length,cap=approval[n]
        need(pin(h) and pos(length) and pos(cap) and length<=cap,'allowance')
        if name in PAIR:need(h==source[name],'source-lock')
        if name=='issuer_n.py':need(h==issuer_pin,'issuer')
        b=pair[name] if name in PAIR else derived[name]
        need(digest(b)==h and len(b)==length,'payload')
        locks[n],observed[n],caps[n]=h,(h,len(b)),cap
    n=names['entry_n.py']
    need(pin(locks[n]),'entry')
    return locks,observed,caps

def compose(C,J,*,trust,grant_bytes,epoch,issuer_pin,grant_cap):
    """Authorized original protected assembler only. C is C1228, J is C6714.
    Independent reviewer approves render(*trust) before this call, then
    approves keeper and entry bytes separately before the final acceptance."""
    terms_ok(J,trust,grant_bytes,epoch,grant_cap)
    need(pin(issuer_pin),'issuer')
    return C.assemble_private(issuer_pin,*trust)

def verify(J,*,bill,table,loader,derived,pair,approval,issuer_pin,trust,
           grant_bytes,epoch,grant_cap,root,entry,parent_map,index,unit,extra):
    """Shared non-writing checks. Caller has already verified C6756, signed
    scope, actual grant linkage, fresh instance, placement and authority."""
    terms_ok(J,trust,grant_bytes,epoch,grant_cap)
    locks,observed,caps=pack(J,bill,originals(loader),derived,pair,approval,issuer_pin)
    need(digest(derived['issuer_n.py'])==issuer_pin,'issuer')
    route=J.route(bill,table,parent_map,locks,observed,root,entry,
                  len(grant_bytes),caps,grant_cap,index)
    growth=J.charge(unit,tuple(caps.values()),grant_cap,extra)
    return locks,route,growth

def install_once(C,J,*,committed_growth,**sealed):
    """Only at the approved original target, inside its locked one-use issue.
    The original owner authenticates sealed as one complete release and consumes
    the externally authorized slot, never this code. No fallback or second try.
    C.complete_tree checks each existing program, exclusively adds five slots
    and rereads the actual bytes before returning the count.
    """
    locks,route,growth=verify(J,**sealed)
    sw=C.load(C.D/'software.py',C.SOFT)
    need(sealed['root']==str(sw['HOME']/sw['NEW']/'t5'),'target')
    need(type(committed_growth) is tuple and len(committed_growth)==2 and
         all(type(x) is int and x>=v for x,v in zip(committed_growth,growth)),'growth')
    n=C.complete_tree(sealed['derived'],sealed['pair'],locks,sealed['bill'])
    need(type(n) is int and n==5,'readback')
    return route
