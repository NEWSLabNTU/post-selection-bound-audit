"""Local exclusive access and full-journal adapters. No transport or release function.
Only a separately authorized holder may use the two future methods inside one retained lock."""
import sys,os,ctypes as c,msvcrt,hashlib,datetime
from pathlib import Path
from contextlib import contextmanager,ExitStack
D=Path(__file__).resolve().parent
def enforce(value,key):
    if not value:raise ValueError(key)
for file,expected in [('private_o.py','9d355a29621cb6b893c4f2cf8fe24ef16c5cb1bbea09aeed26893097a6732a81'),
                      ('journal_o.py','93639411884a996c982759b963af1931b52080e6dfa723f3b9bad07688ecf0c4')]:
    enforce(hashlib.sha256((D/file).read_bytes()).hexdigest()==expected,'binding')
sys.path.insert(0,str(D))
import private_o as p
import journal_o as j
from private_o import P,I,w,call,ref,adv,krn,Header,ok
enforce(Path(p.__file__)==D/'private_o.py' and Path(j.__file__)==D/'journal_o.py' and
        (p.PORT,p.WRAP,p.s.BOUND)==(j.DOMAIN,j.BASE,j.PIN),'imports')
@contextmanager
def exclusive(path,user):
    h=p.newhandle(str(path),0x80020000,0,None,3,0x00200000,None)
    ok(h not in (P(-1).value,None))
    with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDONLY|os.O_BINARY),'rb') as stream:
        obj=p.identity(h,path,False)
        p.security(h,user,False)
        b=stream.read()
        yield b
        enforce(obj==p.identity(h,path,False),'changed')
        p.security(h,user,False)
def ace(cnt,kind,flags,mask,directory,owner_only):
    enforce(cnt==1 and kind==0 and (flags&~16)==(3 if directory else 0)
            and mask==0x1f01ff and owner_only is True,'inherited-acl')
def descendant(h,user,directory):
    # Windows may set or omit INHERITED_ACE. Check effective permissions in either encoding.
    owner,acl,sd=P(),P(),P()
    rc=call(adv,'GetSecurityInfo',[P,I,I,P,P,P,P,P],I)(h,1,5,ref(owner),None,ref(acl),None,ref(sd))
    enforce(rc==0 and owner.value and acl.value,'get-acl')
    try:
        ptr=P()
        ok(call(adv,'GetAce',[P,I,P])(acl,0,ref(ptr)))
        who=c.c_wchar_p()
        ok(call(adv,'ConvertSidToStringSidW',[P,P])(owner,ref(who)))
        try:correct=who.value==user and bool(call(adv,'EqualSid',[P,P])(owner,ptr.value+8))
        finally:call(krn,'LocalFree',[P],P)(who)
        ace(Header.from_address(acl.value).count,w.BYTE.from_address(ptr.value).value,
            w.BYTE.from_address(ptr.value+1).value,I.from_address(ptr.value+4).value,directory,correct)
    finally:call(krn,'LocalFree',[P],P)(sd)
@contextmanager
def inherited(path,user,directory):
    h=p.newhandle(str(path),0x20081 if directory else 0x80020000,1,None,3,0x02200000,None)
    ok(h not in (P(-1).value,None))
    try:
        ident=p.identity(h,path,directory)
        descendant(h,user,directory)
        yield ident
        enforce(p.identity(h,path,directory)==ident,'changed')
        descendant(h,user,directory)
    finally:ok(p.close(h))
@contextmanager
def locked():
    user=p.s.owner()
    with p.chain(user) as (root,seq),exclusive(root/'prepared.json',user) as raw,\
         p.held(root/'ssh_log.py',user,False),p.held(root/'INSTALL_30A1.sh',user,False):
        enforce(raw==p.contents(root,user,seq),'binding')
        yield root,user
        enforce(raw==p.contents(root,user,seq),'binding')
def history(log,user,count):
    enforce(type(count) is int and 0<=count<=2,'attempts')
    slots=[j.serial(i+1) for i in range(count)]
    expected=set(slots)|({'index.jsonl'} if count else set())
    enforce({x.name for x in log.iterdir()}==expected,'occupancy')
    if not count:return [],b''
    with ExitStack() as held:
        rows=[]
        for name in slots:
            place=log/name
            held.enter_context(inherited(place,user,True))
            enforce({x.name for x in place.iterdir()}==j.FILES,'entries')
            entry={}
            for k in j.FILES:
                held.enter_context(inherited(place/k,user,False))
                entry[k]=(place/k).read_bytes()
            rows.append(entry)
        held.enter_context(inherited(log/'index.jsonl',user,False))
        return rows,(log/'index.jsonl').read_bytes()
def read(root,user,name):
    with p.held(root/name,user,False):
        return (root/name).read_bytes()
def prior(root,user,n,requests):
    groups,index=history(root/'ssh_log',user,n-1)
    if n==1:
        enforce(not requests,'prior')
        return
    prev=read(root,user,'retained1.json')
    entry=read(root,user,'issued1.json')
    data=j.json.loads(prev)
    enforce(type(data) is dict and j.wire(data)==prev and data['issued']==j.sha(entry) and
            data['evidence']==j.reconcile(groups,index,requests,data['outer']),'previous')
# No invocation in this order. The issuer supplies independent evidence only after a new order.
@contextmanager
def before(root,user,*,number,purpose,attempt,authorized_key,release_pin,request,expected_pin,timeout):
    k=j.key(number,attempt,purpose)
    enforce(j.wire(k)==j.wire(authorized_key) and j.digest(release_pin) and j.digest(expected_pin)
            and type(request) is bytes and j.sha(request)==expected_pin and request.isascii()
            and b'\r' not in request and (expected_pin==j.PIN)==(number==1),'independent-release')
    enforce(type(timeout) is int and timeout>(86400 if number==2 else 0),'foreground')
    old=[] if number==1 else [read(root,user,'INSTALL_30A1.sh')]
    prior(root,user,number,old)
    record=j.wire(dict(key=k,release=release_pin,request=expected_pin,wrapper=j.BASE,timeout=timeout))
    p.write(root/('issued%d.json'%number),record,user)
    name='INSTALL_30A1.sh' if number==1 else 'CONTROL_AND_RUN.sh'
    if number==2:p.write(root/name,request,user)
    with p.held(root/name,user,False):
        enforce((root/name).read_bytes()==request,'input')
        yield (sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',str(root/name),'--timeout',str(timeout))
def after(root,user,*,number,outer):
    j.serial(number)
    enforce(type(outer) is int,'wait')
    # Save even a nonzero process exit before testing success.
    p.write(root/('wait%d.json'%number),j.wire(dict(outer=outer)),user)
    requests=[read(root,user,k) for k in ('INSTALL_30A1.sh','CONTROL_AND_RUN.sh')[:number]]
    groups,index=history(root/'ssh_log',user,number)
    issued=read(root,user,'issued%d.json'%number)
    rec=j.json.loads(issued)
    enforce(j.wire(rec)==issued and rec['request']==j.sha(requests[-1]) and rec['wrapper']==j.BASE and
            rec['key']==j.key(number,rec['key']['attempt'],rec['key']['purpose']),'issued')
    bound=j.reconcile(groups,index,requests,outer)
    data=j.wire(dict(outer=outer,issued=j.sha(issued),evidence=bound))
    p.write(root/('retained%d.json'%number),data,user)
    return rec['key'],bound[-1]
