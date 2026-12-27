"""Administrative frames only. No listener, reconnect, signing handle or private content in Origin."""
import os,json,re,stat,struct
from pathlib import Path
from dataclasses import asdict
from datetime import datetime
from custody30.channel import C,H,decode,need
from custody30 import RECEIVER
from site_entry import EXTENDED
from q6 import separate

LIMIT=1048576
READER='a46e61aabe6c98016ba8e56c45d54c1030b5432a3fc37e25e006b4593358c125'
SEAL='ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5'
def take(stream,n):
    data=bytearray()
    while len(data)<n:
        part=stream.read(n-len(data))
        need(part)
        data.extend(part)
    return bytes(data)
def receive(stream):
    n,=struct.unpack('!I',take(stream,4))
    need(0<n<=LIMIT)
    return decode(take(stream,n))
def write(stream,x):
    raw=C(x)
    need(0<len(raw)<=LIMIT)
    packet=struct.pack('!I',len(raw))+raw
    need(stream.write(packet)==len(packet))
    stream.flush()
class Pipe:
    def __init__(self,rx,tx):
        self.rx,self.tx,self.held=rx,tx,False
    def ask(self,kind,fields):
        need(not self.held)
        self.held=True
        nonce=os.urandom(16).hex()
        write(self.tx,[nonce,kind,fields])
        n,k,res=receive(self.rx)
        need((nonce,kind)==(n,k))
        self.held=False
        return res

def binding_fields(b):
    return [b.identity,b.run,b.fingerprint(),b.plan_hash,b.pid,b.birth,b.ev,b.disclosure,b.bundle,
            b.fields()['shared_log_start_line_sha256']]
def messages(g):
    p=g.plan
    return tuple(C(dict(domain='CL1230-Q6-v1',plan=asdict(p),count=1,op=k,target=t,expiry=g.expiry))
                 for k,t in (('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')))
def ordinary(p):
    # Point reads only, no directory enumeration and no links at any component.
    need(str(Path(p))==p and p.startswith('/') and '..' not in Path(p).parts)
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW
    d=os.open('/',flags)
    try:
        for k in Path(p).parts[1:-1]:
            nxt=os.open(k,flags,dir_fd=d)
            os.close(d)
            d=nxt
        f=os.open(Path(p).name,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK,dir_fd=d)
        try:
            a=os.fstat(f)
            need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and 0<a.st_size<=65536 and stat.S_IMODE(a.st_mode)==0o600)
            raw=os.read(f,a.st_size+1)
            z=os.fstat(f)
            need(z.st_size==a.st_size==len(raw) and a.st_ctime_ns==z.st_ctime_ns)
            return raw
        finally:os.close(f)
    finally:os.close(d)

def marker(g,x,observe):
    b=g.binding
    r=b.fields()
    ts=x['time']
    need(datetime.strptime(ts,'%Y-%m-%dT%H:%M:%S%z').strftime('%Y-%m-%dT%H:%M:%S%z')==ts)
    rec=dict(event='reserved_before_open',purpose=EXTENDED,mode='real',run_root=r['run_root'],
        config_sha256=r['config_sha256'],release_sha256=r['release_sha256'],
        shared_log_start_line_sha256=r['shared_log_start_line_sha256'],reader_sha256=READER,
        seal_manifest_sha256=SEAL,pid=b.pid,time=ts,binding_sha256=b.fingerprint())
    need(C(x)==C(rec))
    if observe:
        # rec above is rebuilt in prepared_log insertion order, never incoming wire order.
        for p,obj,sort in ((r['run_dir']+'/ACCESS_LOG_HO7B_MULTI.jsonl',rec,True),
                      (r['run_root']+'/run/ACCESS_HO7B.jsonl',dict(rec,attempt=1),False)):
            separate(g.plan.leaf,(p,))
            need(ordinary(p)==(json.dumps(obj,sort_keys=sort,ensure_ascii=False,allow_nan=False)+'\n').encode())
    return rec

def event(g,e,observe):
    state=e['status']
    need(e['run']==g.binding.run)
    if state=='directory-created':
        need(set(e)=={'status','run','sequence'} and type(e['sequence']) is int and e['sequence']>0)
        return e
    keys=set('run plan_sha256 write_sha256 bytes bytes_supplied written write_complete file_sync close_complete directory_sync readback expiry counts status'.split())
    need(state in ('unknown-stop','written'))
    if state=='written':keys.add('receipt_sha256')
    need(set(e)==keys and e['plan_sha256']==g.binding.plan_hash and e['expiry']==g.expiry)
    need(re.fullmatch('[0-9a-f]{64}',e['write_sha256']) and e['directory_sync']=='not attempted' and e['readback'] is False)
    need(type(e['counts']) is list and len(e['counts'])<=2 and all(type(i) is int and i>0 for i in e['counts']))
    need(type(e['bytes']) is int and type(e['bytes_supplied']) is int and e['bytes']==e['bytes_supplied']>0)
    need(e['written'] is None or (type(e['written']) is int and 0<=e['written']<=e['bytes']))
    flags=[e[k] for k in ('write_complete','file_sync','close_complete')]
    need(all(type(v) is bool for v in flags))
    if state=='written':
        r=dict(e)
        receipt=r.pop('receipt_sha256')
        need(all(flags) and len(e['counts'])==2 and e['written']==e['bytes'] and receipt==H(C(r)))
        if observe:
            separate(g.plan.leaf,(g.plan.receipt,))
            need(ordinary(g.plan.receipt)==C(r))
    return e

class Origin:
    """241 observer. The only upstream method receives strictly projected fields."""
    def __init__(self,grant,pipe):
        self.g,self.pipe=grant,pipe
        self.b=grant.binding
        self.fp=self.b.fingerprint()
        self.msg=messages(grant)
        self.i=0
        need(pipe.ask('bind',binding_fields(self.b))==[self.fp])
    def invoke(self,raw):
        fp,i,k,data=decode(raw)
        need(fp==self.fp and type(i) is int and i==self.i+1 and 1<=i<=6)
        self.i=-99
        if k=='start':
            need(data==[x.hex() for x in self.msg])
            out=[H(x) for x in self.msg]
        elif k=='link_reader':out=marker(self.g,data,True)
        elif k=='reserve_once':
            need(i in (3,5))
            idx=0 if i==3 else 1
            m=self.msg[idx]
            need(data==[m.hex(),self.g.signatures[idx].hex()])
            need(self.g.owner_key.verify(self.g.signatures[idx],m) is None)
            out=H(m)
        else:
            need(k=='acknowledge')
            out=event(self.g,decode(bytes.fromhex(data)),True)
        result=self.pipe.ask('account',[fp,i,k,out])
        need(result[:2]==[fp,i] and len(result)==4)
        need(self.g.counter_key.verify(bytes.fromhex(result[3]),C(result[2])) is None)
        self.i=i
        return C(result)
    def exit(self,status,rc):
        need(self.pipe.ask('exit',[self.fp,self.b.pid,self.b.birth,status,rc])==[self.fp])

class Desktop:
    """PC only. The authenticated transport supplies peer; no authority comes from the message."""
    def __init__(self,db,grant,peer):
        import receiver30_r2 as receiver
        need(H(Path(receiver.__file__).read_bytes())==RECEIVER)
        self.desk=receiver.Desk(db,grant,peer)
        self.g,self.b,self.nonces,self.i=grant,grant.binding,set(),-1
        self.msg=messages(grant)
    def handle(self,frame):
        nonce,k,x=frame
        need(re.fullmatch('[0-9a-f]{32}',nonce) and nonce not in self.nonces)
        self.nonces.add(nonce)
        prior=self.i
        self.i=-99
        fp=self.b.fingerprint()
        if k=='bind':
            need(prior==-1 and C(x)==C(binding_fields(self.b)))
            out=[fp]
            self.i=0
        elif k=='exit':
            need(prior>=0 and C(x[:3])==C([fp,self.b.pid,self.b.birth]) and len(x)==5)
            status,rc=x[3:]
            need(type(status) is int and status>=0 and type(rc) is int)
            expected=-(status&127) if status&127 else (status>>8)&255
            need(rc==expected)
            self.exit_status=(status,rc)
            out=[fp]
        else:
            need(k=='account')
            f,i,op,data=x
            need(f==fp and type(i) is int and i==prior+1 and 1<=i<=6)
            if op=='start':
                need(data==[H(m) for m in self.msg])
                args=(self.msg,)
            elif op=='reserve_once':
                need(i in (3,5))
                idx=0 if i==3 else 1
                need(data==H(self.msg[idx]))
                args=(self.msg[idx],self.g.signatures[idx])
            elif op=='link_reader':args=(marker(self.g,data,False),)
            else:
                need(op=='acknowledge')
                args=(C(event(self.g,data,False)),)
            ack,proof=self.desk.invoke(op,*args)
            out=[fp,i,ack,proof.hex()]
            self.i=i
        return [nonce,k,out]
    def serve(self,rx,tx):
        while not hasattr(self,'exit_status'):
            write(tx,self.handle(receive(rx)))
        return self.exit_status

def accept(rx,tx,check_binding):
    """PC caller supplies check_binding(fields) -> existing db, verified grant, authenticated peer."""
    frame=receive(rx)
    nonce,kind,fields=frame
    need(kind=='bind' and type(fields) is list and len(fields)==10)
    need(re.fullmatch('[0-9a-f]{32}',nonce))
    need(type(fields[4]) is int and fields[4]>0 and fields[7] in ('A','C'))
    need(all(re.fullmatch('[0-9a-f]{64}',fields[i]) for i in (0,1,2,3,8,9)))
    desk=Desktop(*check_binding(fields))
    write(tx,desk.handle(frame))
    return desk.serve(rx,tx)
