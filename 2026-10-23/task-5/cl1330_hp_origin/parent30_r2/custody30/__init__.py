"""Trusted site import for the unchanged ac2/site_bootstrap.py, outside the run tree."""
from .base import Client as BaseClient,Reader,collect
from .channel import C,H,decode,need,birth,Link
from datetime import date
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace as NS
import os,socket,struct,sys,stat

BUNDLE='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
RECEIVER='5117c6cb020102283febfac90630a3218177b8a0d2d353397925edef93bd2771'
ANCHOR=Path(__file__).resolve().with_name('peer.json')
_once=False

def public(hexkey):
    from .verify import Public
    return Public(hexkey)

def unpack(d):
    from q6 import Plan
    p=dict(d['plan'])
    p['scopes']=tuple(p['scopes'])
    t=NS(plan=Plan(**p),signatures=tuple(bytes.fromhex(x) for x in d['signatures']))
    for k in ('identity','independent_run','ev','branch','run_fields','bundle','start'):
        setattr(t,k,d[k])
    for k in ('before','after','original_config','manifest'):setattr(t,k,bytes.fromhex(d[k]))
    need(t.bundle==BUNDLE==H(t.manifest) and t.branch in ('A','C') and t.plan.run==t.independent_run)
    need(len(t.signatures)==2 and all(len(x)==64 for x in t.signatures))
    return t

class Local:
    """Existing in-domain handoff only. No index, token or private value goes to the desk."""
    def __init__(self,fd,pin):
        need(type(fd) is int and fd>2 and len(bytes.fromhex(pin))==32)
        os.set_inheritable(fd,False)
        self.fd,self.pin=fd,pin
    def verified_inputs(self,b):
        fd,self.fd=self.fd,None
        with os.fdopen(fd,'rb') as f:raw=f.read()
        need(H(raw)==self.pin)
        v=decode(raw)
        need(v['identity']==b.identity and v['run']==b.run and v['plan_hash']==b.plan_hash)
        rows=v['index_rows']
        need(isinstance(rows,list) and len(rows)==4817)
        need(H('\n'.join(sorted(r['window_id'] for r in rows)).encode())==self.order)
        tokens={k:tuple(bytes.fromhex(x) for x in values) for k,values in v['tokens'].items()}
        need(all(values and all(values) for values in tokens.values()))
        return rows,NS(**v['stats']),tokens

class Client(BaseClient):
    def reader_for(self,b):
        from site_entry import QUOTA
        need(self.state=='park' and b.pid==os.getpid())
        self.state='held'
        peer=self.reg.attach_reader(b)
        # Protect even the in-domain handoff. Use the original verifier again at entry.
        need(peer.attest_isolated_namespace(self.t.plan) is True)
        checks=NS(t=self.t,binding=b,policy=peer.policy,owner_key=peer.owner_key,peer=peer)
        need(Reader.verify_permissions(checks,QUOTA,b,self.t.signatures) is True)
        return Reader(self.t,b,peer,self.local)

class Peer:
    def __init__(self,reg,b):
        self.b,self.link,self.policy=b,reg.link,self
        self.owner_key,self.counter_key=reg.owner,reg.counter
        self.observed_fingerprint,self.authorized_binding,self.approved_bundle=self.link.ask('attach',b.fingerprint())
        need(self.observed_fingerprint==self.authorized_binding==b.fingerprint() and self.approved_bundle==BUNDLE)
    def exchange(self,frame):
        return C(self.link.ask('account',decode(frame)))
    def attest_isolated_namespace(self,plan):
        need(H(C(asdict(plan)))==self.b.plan_hash)
        return self.link.ask('isolation',self.b.fingerprint()) is True
    def taipei_today_and_acceptance(self):
        today,accepted=self.link.ask('clock',self.b.fingerprint())
        return date.fromisoformat(today),None if accepted is None else date.fromisoformat(accepted)

class Registrar:
    def __init__(self,link,t,anchor):
        self.link,self.t=link,t
        self.owner,self.counter=public(anchor['owner']),public(anchor['counter'])
        need(self.owner.public_bytes_raw()!=self.counter.public_bytes_raw())
    def authenticate_order(self,t):
        from site_entry import EXTENDED
        need(t is self.t and t.plan.host=='241' and t.plan.purpose==EXTENDED and t.plan.release==t.run_fields['release_sha256'])
        need(H(t.start.encode())==t.run_fields['shared_log_start_line_sha256'])
        return self.link.ask('authority',[t.identity,t.independent_run,H(C(asdict(t.plan))),t.branch]) is True
    def admit_original_slot(self,*args):return NS(**self.link.ask('slot',list(args)))
    def observe_parked(self,b,cmd):return self.link.ask('observe',[b.pid,b.birth,b.fingerprint(),cmd])
    def attach_reader(self,b):return Peer(self,b)
    def exit_observed(self,pid,status,rc):return self.link.ask('exit',[pid,status,rc])
    def post_check_in_ordinary_domain(self,b,status):return self.link.ask('collect',[b.fingerprint(),status])

def current():
    global _once
    need(not _once and sys.flags.isolated and sys.dont_write_bytecode)
    _once=True
    # The independent launcher provisions this metadata in its immutable site import
    # domain. No fallback to argv, environment, cwd, incoming keys or a test provider.
    need(ANCHOR.is_file() and not ANCHOR.is_symlink() and not os.access(ANCHOR,os.W_OK)
         and not os.access(ANCHOR.parent,os.W_OK))
    anchor=decode(ANCHOR.read_bytes())
    need(anchor['receiver']==RECEIVER and anchor['bundle']==BUNDLE)
    who=(anchor['pid'],anchor['uid'])
    need(os.getppid()==who[0] and birth(who[0])==anchor['birth'])
    sock=socket.socket(fileno=0)
    need(sock.family==socket.AF_UNIX and sock.type==socket.SOCK_SEQPACKET)
    need(struct.unpack('3i',sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))[:2]==who)
    need(sock.getsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED)==1)
    os.set_inheritable(0,False)
    link=Link(sock,who)
    data=link.ask('order',BUNDLE)
    # Same pinned cwd as site_bootstrap.process; do not take a module root from argv.
    root=Path.cwd().resolve()
    raw=bytes.fromhex(data['manifest'])
    need(H(raw)==BUNDLE)
    names=set()
    for row in raw.decode().splitlines():
        h,name=row.split('\t')
        names.add(name)
        path=root/name
        need(not path.is_symlink() and H(path.read_bytes())==h)
    need({p.name for p in root.iterdir() if p.suffix in ('.py','.json','.sh')}==names)
    sys.path.insert(0,str(root))
    import q6,site_entry
    for m in (q6,site_entry):need(Path(m.__file__).resolve()==root/(m.__name__+'.py'))
    t=unpack(data)
    local=Local(anchor['input_fd'],anchor['input_sha256'])
    local.order=t.plan.order
    reg=Registrar(link,t,anchor)
    return Client(t,reg,local)
