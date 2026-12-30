from pathlib import Path
from hashlib import sha256
import types,json,time
W=Path(__file__).resolve().parent
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def h(b):return sha256(b).hexdigest()
def eq(n,x,y=True):
    print(n,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(n)
def no(n,f):
    try:f()
    except (ValueError,KeyError):eq(n,'deny','deny')
    else:eq(n,'accept','deny')
def read(n,p):
    b=n.read_bytes()
    eq(n.name,h(b)==p)
    return b
md=read(A/'ND_BOOK_30A.md','8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba')
ack=read(A/'CLAIMS_ND_BOOK_30A.txt','ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61')
wire=read(W/'records/link.txt','e11b30dd9bbf2bc264471e5e4959c72a0963039fd2d05d965c57f9adb1cc6440')
row=wire.decode('utf-8-sig').strip().split(' | ')
entry,pack,main,items,join=row[-5:]
p=types.ModuleType('pack')
p.__file__=str(W/'pack_live.py')
exec(compile(read(Path(p.__file__),pack),p.__file__,'exec'),vars(p))
p.pair(md,ack)
j=p.bridge()
for n in (7912,7913,7914,7918,7919,7920,8148,8149):
    line,=[x.split(' | ') for x in md.decode('utf-8-sig').splitlines() if x.startswith('C%d | sha | '%n)]
    read(T/line[2][3:],line[3])
script=read(W/'dispatch_live.ps1',entry)
eq('single dispatch',script.count(b'--script ')==1 and pack.encode() in script and b'pack_live.py' in script)
src,software,pins=p.original()
eq('on-site original',h(src)==main and src.index(b'ref=I.admin')<src.index(b'witness=R.evidence')<src.index(b'R.current(')<src.index(b'outer.install'))
eq('current pin',items==j.SOFT==p.MAP and pins['issue']==j.ISSUE30 and join==p.JOIN)
inv=j.inventory()
Q,S,M,K,J,Y,F,Z=[j.module(inv,k) for k in ('issue','S','M','K','J','side','phase','Z')]
eq('book',Q.PINS['B']==j.BOOK30)
reg=j.registered30()
eq('times',(int(row[6]),int(row[7])),(reg['admitted_ns']//10**9,reg['row'][4]//10**9))
j.fresh(j.compare30(reg),reg['admitted_ns'])
no('changed generation',lambda:j.compare30(dict(reg,generation='0'*64)))
epoch='synthetic-only-not-issued'
observer='/synthetic/observer'
v,nested=j.scope30()
proofs={r:dict(epoch=epoch,sha256=f['sha256'],isolated_no_label=True,embedded={k:dict(sha256=z,isolated_no_label=True) for k,z in nested[r].items()}) for r,f in v['files'].items()}
raw,trust=j.private30(epoch=epoch,observer=observer,proofs=proofs,quote=reg,
          valid_from_ns=reg['admitted_ns'],valid_until_ns=reg['expires_ns'])
eq('projection',trust==(j.VIEW,h(raw),epoch))
no('extra control',lambda:j.control30(epoch,observer,proofs,json.dumps(dict(json.loads(raw),extra=1)).encode(),len(raw)+200,reg))
attest=dict(order='ND_TWO_BYTES_29Q7',authenticated_attempt=j.ATTEMPT,authenticated_epoch=epoch,
            rows={'reference_n.py':(1078,True),'landing_pin.py':(74,True)})
def simulate(a):
    return j.reviewer30(trust=trust,attestation=a,side_receipt=Y.PINS,support_receipt=F.expect(Z))
ind=simulate(attest)
no('wrong attested attempt',lambda:simulate(dict(attest,authenticated_attempt='mock')))
expected,issuer,caps=ind
eq('five software slots',len(expected),5)
_,C=S.augment(j.module(inv,'A'),M.Bound(j.source(inv,'client_q.py'),M.CLIENT,j.source(inv,'parent_q.py')),trust)
built=K.compose(C,J,trust=trust,grant_bytes=raw,epoch=epoch,issuer_pin=issuer,grant_cap=len(raw))
slots=K.slots(j.source(inv,'bill'))
eq('derived',len(built)==3 and all(expected[slots[k]]==(h(b),len(b)) for k,b in built.items()))
approved={k:(pin,n,caps[k]) for k,(pin,n) in expected.items()}
holder={'epoch':epoch,'listed':j.listed30(epoch,observer,proofs)}
desk=dict(observer=observer,grant_bytes=raw,quote=reg)
review=dict(grant_cap=len(raw),approved_fields=approved,issuer_pin=issuer,trust=trust)
def test(review_epoch):
    return j.assemble30(holder=holder,desk=desk,review=review,authenticated_review=ind,authenticated_epoch=review_epoch,registered=reg)
eq('boxed sections',set(test(epoch))==set(p.SECTIONS))
no('different review epoch',lambda:test(epoch+'x'))
eq('channels',len(list(j.role_rows30(trust,observer))),5)
fake=('Action: run\n'+wire.decode('utf-8-sig').strip()).encode()
receipt=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+h(fake)+'\nRESULT: PASS').encode()
keys=dict(zip(('entry','binder','main','inventory','join'),row[-5:]))
eq('machine',p.order(fake,receipt,int(row[6]),keys),int(row[7]))
no('cutoff',lambda:p.order(fake,receipt,int(row[7]),keys))
print('RESULT: PASS')
