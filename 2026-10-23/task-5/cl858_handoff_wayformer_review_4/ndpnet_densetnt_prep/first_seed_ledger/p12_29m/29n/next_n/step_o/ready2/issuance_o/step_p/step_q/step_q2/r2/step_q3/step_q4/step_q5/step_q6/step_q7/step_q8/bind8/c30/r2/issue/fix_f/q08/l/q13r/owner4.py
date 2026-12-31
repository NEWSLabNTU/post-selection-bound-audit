"""Original holder library only. Load authenticated originals in a private context.
No grant or accounting authority here. All parameters remain inside custody."""
from pathlib import Path,PurePosixPath
from hashlib import sha256
import os,stat
def need(ok,k):
    if not ok:raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def connect(Y,M,A,*,folder,side_receipt,client_bytes,parent_bytes,trust):
    S,_=Y.service(folder,side_receipt)
    base=M.Bound(client_bytes,M.CLIENT,parent_bytes)
    augmented,C=S.augment(A,base,trust)
    return S,augmented,C
def compare(P,slots,expected,proposed,caps):
    return P.approve_fields(slots,expected,proposed,caps)
def project(U,P,J,K,M,C,*,g,witness,terms,last_check_ns,bill,trust,grant_bytes,
            grant_cap,issuer_pin,pair,loader,independent_fields,caps):
    derived,proposed=U.prepare(M,C,J,K,g=g,witness=witness,terms=terms,
        last_check_ns=last_check_ns,bill=bill,trust=trust,grant_bytes=grant_bytes,
        grant_cap=grant_cap,issuer_pin=issuer_pin,pair=pair)
    names=K.slots(bill)
    approved=compare(P,names,independent_fields,proposed,caps)
    _,observed,measured=K.pack(J,bill,K.originals(loader),derived,pair,approved,issuer_pin)
    need(measured==caps and observed==independent_fields,'projection')
    raw=derived['entry_n.py']
    slot=names['entry_n.py']
    need(approved[slot]==(h(raw),len(raw),caps[slot]) and len(raw)<=caps[slot],'entry')
    return derived,approved
def extra(Y,S,files,unit,*,side_reflected,other):
    """other covers pending original software, directory/atomic/FIFO costs and failures.
    Never report a reflected component here and again in U.reserve."""
    need(type(unit) is int and unit>0 and type(side_reflected) is bool,'unit')
    need(type(other) is tuple and len(other)==2 and all(type(i) is int and i>=0 for i in other),'other')
    need(S.MAXLOG==8388608,'journal')
    b,n=Y.cost(files,unit)
    if side_reflected:b,n=0,0
    return other[0]+b+((S.MAXLOG+unit-1)//unit)*unit,other[1]+n+3
def limits(rows):
    for k,b,n in [('other_control',128<<20,256),('other_private',64<<20,128)]:
        a,r,i,s=rows[k]
        need(all(type(x) is int and x>=0 for x in (a,r,i,s))
             and 0<=a-r<=b and 0<=i-s<=n,'ceiling')
def install(F,Y,U,P,K,J,*,side_receipt,readback_map,sealed,rows,approved_fields,
            trust,index,parent_map):
    # Separate authorized one-use install process, with complete external approval.
    _,files=Y.service(Y.SIDE,side_receipt)
    limits(rows)
    route,gross=U.verify(P,K,J,sealed=sealed,rows=rows,approved_fields=approved_fields,
                         trust=trust,index=index,parent_map=parent_map)
    result=F.private(z_bytes=files['deploy_q2.py'],readback_map=readback_map,
        sealed=sealed,committed_growth=gross,approved_fields=approved_fields,
        approved_index=index,approved_trust=trust)
    need(result==route,'installed-entry')
    return result
def check_pair(names,root,installed,approved,fields,entry):
    k=names['entry_n.py']
    pin,n,cap=fields[k]
    need(installed==approved==(str(PurePosixPath(root)/k),pin),'entry-pair')
    need(type(n) is type(cap) is int and 0<n<=cap and type(entry) is bytes
         and n==len(entry) and h(entry)==pin,'installed-entry')
def paths(S,trust,attempt):
    folder=PurePosixPath(trust[0]).parent
    names=tuple(PurePosixPath(s) for s in S.locations(trust))
    a=PurePosixPath(attempt)
    need(a.is_absolute() and '..' not in a.parts and len(set(names))==15 and
         all(p.parent==folder and a not in p.parents and p!=a for p in names),'attempt')
    return names
def ready(S,trust,attempt,base):
    names=paths(S,trust,attempt)
    folder=Path(names[0].parent)
    S.protected(folder)
    need(folder.stat().st_dev==base.stat().st_dev,'volume')
    for n in names:
        try:os.lstat(n)
        except FileNotFoundError:continue
        raise ValueError('occupied')
def clean(Y,F,M,K,J,*,side_receipt,readback_map,installed_pair,approved_pair,
          attempt,bill,table,parent_map,index,approved_fields,g,witness,terms,
          trust,grant_bytes,grant_cap,last_check_ns):
    # Only after independent receipts, real debit, clean parent and renewed lock.
    S,files=Y.service(Y.SIDE,side_receipt)
    Z=F.fresh(files['deploy_q2.py'],readback_map)
    F.verify(Z,F.TARGET)
    M.scope(J,g,witness,terms,g['epoch'],last_check_ns,grant_bytes)
    K.terms_ok(J,trust,grant_bytes,g['epoch'],grant_cap)
    names=K.slots(bill)
    need(set(approved_fields)==set(names.values()) and len(approved_fields)==5,'inventory')
    k=names['entry_n.py']
    raw=F.readback(F.ROOT/k,approved_fields[k][0])
    check_pair(names,F.ROOT,installed_pair,approved_pair,approved_fields,raw)
    need(raw.startswith(S.prefix(files['worker_q3.py'],trust)),'prefix')
    ready(S,trust,attempt,F.BASE)
    return S.start(parent_home=str(F.TARGET/'parent'),independent_pin=Z.BUNDLE[Z.LIVE][1],
        root=str(F.ROOT),entry_pair=installed_pair,attempt=attempt,bill=bill,table=table,
        parent_map=parent_map,index=index,approved_fields=approved_fields,g=g,witness=witness,
        terms=terms,trust=trust,grant_bytes=grant_bytes,grant_cap=grant_cap)
