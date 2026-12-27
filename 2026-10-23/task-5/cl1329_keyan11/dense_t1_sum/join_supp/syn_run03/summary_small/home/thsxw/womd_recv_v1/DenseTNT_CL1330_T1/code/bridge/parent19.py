"""Original restricted parents only. No main, network setup, private file or grant creation.
Attach one already authorized reader scope. Two independent host plans must pin the
same six public offers before any opening. No ephemeral private key goes to the relay."""
import os, time, resource, select, threading, struct
from contextlib import contextmanager
from pathlib import Path
from . import sealed, site18_pc
from .transfer import need, pinned, SEEDS, sha
from .reader import ident
from .routes_c18 import pipe_key

OWNER='07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3'
CHECK='89254cc20f7f006f45722b8d62a3e0bea74cd8ef95ae5d55f92d21b7f12d42a0'
SEALED='f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93'
ROLES=('B2-private-link','table-consumer')
HOSTS=('118','241')
# 8-byte header and 64-byte Ed25519 signature included. Never use the public seed-0 limits.
READY,ACK=649,270
MAX_NPZ=3999999
LIMITS=(2*MAX_NPZ+658,READY+ACK)

def spec(scope,pair,s,seconds):
    pinned(pair)
    need(scope in ('E9','T1') and s in SEEDS and type(seconds) is int and 0<seconds<=86400)
    return dict(profile='DenseTNT-C19-restricted',scope=scope,pair=pair,seed=s,
                seconds=seconds,limits=list(LIMITS),public_check=CHECK,direct=False)

def offers_for_binding(host,scope,pairs,seconds):
    """Called once on each original host by the authorized parent. Only .public is exchanged."""
    need(sha(Path(sealed.__file__).read_bytes())==SEALED)
    site18_pc.original(host)
    need(os.geteuid()==os.getuid()==1000090 and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(len(set(pairs.values()))==3)
    return {str(s):sealed.Offer(spec(scope,pairs[str(s)],s,seconds),host=='118') for s in SEEDS}

class Wire:
    """Owned endpoint of an authorized binary leg. Enforce expiry even on partial writes."""
    def __init__(self,r,w,until):
        need(pipe_key(r,os.O_RDONLY)!=pipe_key(w,os.O_WRONLY))
        self.r,self.w,self.until=r,w,until
        for fd in (r,w):os.set_blocking(fd,False)
    def wait(self,write):
        left=self.until-time.monotonic()
        need(left>0)
        a,b,_=select.select([] if write else [self.r],[self.w] if write else [],[],left)
        need(a or b)
    def get(self,n):
        need(0<n<=1048608)
        out=bytearray()
        while len(out)<n:
            self.wait(False)
            b=os.read(self.r,n-len(out))
            need(b)
            out.extend(b)
        return bytes(out)
    def put(self,b):
        view=memoryview(b)
        while view:
            self.wait(True)
            n=os.write(self.w,view[:4096])
            need(n>0)
            view=view[n:]
    def end_write(self):
        os.close(self.w)
        self.w=None
    def expect_eof(self):
        self.wait(False)
        need(os.read(self.r,1)==b'')
    def close(self):
        for fd in (self.r,self.w):
            if fd is not None:os.close(fd)
        self.r=self.w=None

def forward(rx,tx,lo,hi,final):
    """One intact Channel message. No second parse of its payload."""
    def exact(n):
        v=bytearray()
        while len(v)<n:
            b=rx.get(n-len(v)) if isinstance(rx,Wire) else rx.read(n-len(v))
            need(b)
            v.extend(b)
        return bytes(v)
    header=exact(8)
    n,m=struct.unpack('>II',header)
    need(m==64 and n<=8388608 and lo<=8+n+m<=hi)
    def put(b):
        if isinstance(tx,Wire):tx.put(b)
        else:need(tx.write(b)==len(b))
    put(header)
    left=n+m
    while left:
        size=min(left,65536)
        put(exact(size))
        left-=size
    if final:
        if isinstance(rx,Wire):rx.expect_eof()
        else:need(rx.read(1)==b'')
        if isinstance(tx,Wire):tx.end_write()
        else:tx.close()
    elif not isinstance(tx,Wire):tx.flush()

class Pump:
    def __init__(self,ep,leg,source,maximum,last):
        self.ep,self.leg,self.source,self.maximum=ep,leg,source,maximum
        self.last=last
        self.ok=False
        r,w=os.pipe()
        a,b=os.pipe()
        self.rx,self.tx=r,b
        self.local=Wire(a,w,leg.until)
        self.thread=threading.Thread(target=self.run,daemon=True)
    def run(self):
        try:
            send=(self.local,self.ep.outgoing)
            receive=(self.ep.incoming,self.local)
            up,down=(receive,send) if self.source else (send,receive)
            forward(*up,READY,READY,False)
            forward(*down,660,2*self.maximum+658,True)
            forward(*up,ACK,ACK,True)
            self.digests=self.ep.finish()
            if self.last:
                self.leg.end_write()
                self.leg.expect_eof()
            self.ok=True
        except BaseException:
            self.ok=False
        finally:
            self.local.close()
            if self.last or not self.ok:self.leg.close()
    def finished(self):
        self.thread.join(max(0,self.leg.until-time.monotonic()))
        need(not self.thread.is_alive() and self.ok and time.monotonic()<self.leg.until)
        need(self.ep.finish()==self.digests)
        return True

class Parent:
    """An original one-scope capability. The existing Stage.one claims open before route_once."""
    def __init__(self,reg,source,consumer,reading,host,offers,leg_fds):
        self.i=HOSTS.index(host)
        self.reg,self.plans,self.reading=reg,(source,consumer),reading
        self.p=self.plans[self.i]
        self.pin=ident(self.p)
        self.pins=tuple(map(ident,(*self.plans,reading)))
        self.offers=offers
        self.used=[]
        self.active=None
        self.failed=False
        self.keys=set()
        need(set(offers)==set(map(str,SEEDS)))
        need(source['c19']==consumer['c19'])
        self.policy=source['c19']
        need(self.policy['owner']==OWNER and self.policy['check']==CHECK)
        need(self.policy['sealed']==SEALED and self.policy['scope']==reading['scope'])
        need(set(self.policy['public'])==set(offers))
        need(type(self.policy['expiry']) is int and time.time()<self.policy['expiry'])
        need(sha(Path(sealed.__file__).read_bytes())==SEALED)
        need(os.getuid()==os.geteuid()==1000090 and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
        need('SSLKEYLOGFILE' not in os.environ)
        site18_pc.original(host)
        need(self.p['host']==host and self.p['stage']==ROLES[self.i])
        for k in offers:
            pubs=self.policy['public'][k]
            need(len(pubs)==2 and offers[k].public==pubs[self.i] and not offers[k].used)
            for j,pub in enumerate(pubs):
                need(set(pub)=={'spec','keys','source'} and pub['source'] is (j==0))
                need(sealed.wire(pub['spec'])==sealed.wire(spec(reading['scope'],self.p['pair'][k],int(k),self.policy['seconds'])))
                data=bytes.fromhex(pub['keys'])
                need(len(data)==64 and data.hex()==pub['keys'])
                self.keys.update((data[:32],data[32:]))
        need(len(self.keys)==12)
        self.released()
        until=min(min(o.expiry for o in offers.values()),
                  time.monotonic()+self.policy['expiry']-time.time())
        need(until>time.monotonic())
        self.leg=Wire(*leg_fds,until)
    def released(self):
        need(not self.failed and time.time()<self.policy['expiry'])
        need(tuple(map(ident,(*self.plans,self.reading)))==self.pins)
        for p in self.plans:
            need(p['public_check']==CHECK and p['transport']=='DenseTNT-C18-pc-memory')
            need(p['direct'] is p['pc_persist'] is p['pc_decrypt'] is p['through_B3'] is False)
            need(type(p['max_table_bytes']) is int and 0<p['max_table_bytes']<=MAX_NPZ)
        site18_pc.link18.private_pair(self.reg,*self.plans,self.reading)
        return True
    def matches(self,pin,h):
        need(self.active is not None and pin==self.pin and self.h==h==ident(self.active))
        need(time.time()<self.policy['expiry'] and time.monotonic()<self.pump.leg.until)
        return True
    def verify_relay_release(self,pin,h,check):
        need(check==CHECK and self.matches(pin,h))
        return self.released()
    def verify_channel_attestation(self,pin,h):
        need(self.matches(pin,h))
        c=self.active
        pubs=self.policy['public'][str(c['seed'])]
        need(c['session']==sha(sealed.wire(pubs))==self.ep.channel)
        need(c['local_key']==pubs[self.i]['keys'][64:] and c['peer_key']==pubs[1-self.i]['keys'][64:])
        need(c['role']==ROLES[self.i] and c['peer']==ROLES[1-self.i])
        need(c['pair']==self.p['pair'][str(c['seed'])] and c['plan']==pin)
        need(pipe_key(self.pump.rx,os.O_RDONLY)==c['rx'] and pipe_key(self.pump.tx,os.O_WRONLY)==c['tx'])
        return True
    def verify_relay_eof(self,pin,h):
        need(self.matches(pin,h) and self.pump.finished())
        self.closed=True
        return True
    def sign_local(self,key,msg):
        need(self.matches(self.pin,self.h) and key==self.active['local_key'])
        return self.ep.sign(msg)
    def verify_remote(self,key,msg,sig):
        need(self.matches(self.pin,self.h) and key==self.active['peer_key'])
        return self.ep.verify_peer(msg,sig)
    @contextmanager
    def route_once(self,pin,role,seed,pair):
        k=str(seed)
        need(self.active is None and self.released() and pin==self.pin and role==ROLES[self.i])
        need(len(self.used)<3 and SEEDS[len(self.used)]==seed and self.p['pair'][k]==pair)
        self.used.append(seed)
        self.closed=False
        offer=self.offers.pop(k)
        pubs=self.policy['public'][k]
        leg=self.leg
        need(leg.until>time.monotonic())
        try:
            self.ep=offer.open_once(pubs[1-self.i],leg)
            need(self.ep.authenticated_pair(pair,seed,self.i==0))
            pump=self.pump=Pump(self.ep,leg,self.i==0,self.p['max_table_bytes'],seed==SEEDS[-1])
            c=dict(plan=pin,role=role,peer=ROLES[1-self.i],pair=pair,seed=seed,private=True,
                   encrypted=True,authenticated=True,direct=False,through_B3=False,
                   local_host=HOSTS[self.i],remote_host=HOSTS[1-self.i],session=self.ep.channel,
                   local_key=pubs[self.i]['keys'][64:],peer_key=pubs[1-self.i]['keys'][64:],
                   rx=pipe_key(pump.rx,os.O_RDONLY),tx=pipe_key(pump.tx,os.O_WRONLY),
                   owner=OWNER,transport='DenseTNT-C18-pc-memory',profile='restricted-calibration',
                   pc_decrypt=False,pc_persist=False,public_check=CHECK)
            self.active,self.h=c,ident(c)
            need(self.verify_channel_attestation(pin,self.h))
            pump.thread.start()
            yield c,pump.rx,pump.tx
            need(self.closed and self.matches(pin,self.h))
        finally:
            self.failed=not self.closed
            self.active=None
            if self.failed and (not hasattr(self,'pump') or not self.pump.thread.is_alive()):
                leg.close()
    def complete(self):
        need(not self.failed and self.closed and self.used==list(SEEDS) and not self.offers)
        need(self.leg.r is self.leg.w is None)

def provide118(scope,registry,source,receiver,reading,observed,offers,leg_fds):
    parent=Parent(registry,source,receiver,reading,'118',offers,leg_fds)
    out=site18_pc.provide118(scope,registry,source,receiver,reading,observed,parent,parent)
    parent.complete()
    return out

def consume241(scope,registry,source,receiver,reading,observed,offers,leg_fds,
               cfg,runtime,main,paper,same,out,recipient):
    parent=Parent(registry,source,receiver,reading,'241',offers,leg_fds)
    answer=site18_pc.consume241(scope,registry,source,receiver,reading,observed,parent,parent,
                               cfg,runtime,main,paper,same,out,recipient)
    parent.complete()
    return answer
