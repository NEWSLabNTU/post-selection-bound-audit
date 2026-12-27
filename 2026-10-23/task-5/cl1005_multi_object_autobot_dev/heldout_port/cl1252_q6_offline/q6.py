"""Retention creation protocol. The caller must inject trusted services, never a run config."""
from dataclasses import dataclass, asdict
from datetime import date,timedelta
from pathlib import PurePosixPath as P
from hashlib import sha256
from typing import Protocol
import json, os, re

class Stop(Exception):
    pass

def need(condition):
    if not condition:
        raise Stop('retention refused or unresolved')

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()

def digest(data):
    return sha256(data).hexdigest()

def deadline(accepted):
    fixed=date(2027,6,30)
    return min(fixed,accepted+timedelta(days=30)) if accepted else fixed

def disposition(today,accepted,leaf,named_host=None,named_path=None):
    if today<deadline(accepted):
        return 'retain'
    if named_host=='241' and named_path==leaf:
        return 'expired: verify spoken owner instruction outside this program'
    return 'expired: quarantine and notify owner'

def path(s):
    need(type(s) is str and s.startswith('/') and not s.startswith('//') and str(P(s))==s
         and '..' not in P(s).parts and s!='/' and '\x00' not in s and '\\' not in s)
    return P(s)

def separate(leaf,roots):
    p=path(leaf)
    need(roots)
    for root in roots:
        r=path(root)
        need(r!=p and r not in p.parents and p not in r.parents)

@dataclass(frozen=True)
class Plan:
    run: str
    release: str
    order: str
    leaf: str
    receipt: str
    scopes: tuple
    purpose: str
    host: str='241'

class Trusted(Protocol):
    """Pinned outside the run. Verification uses distinct owner and accounting keys."""
    def verify_owner(self,message:bytes,signature:bytes)->bool: ...
    def verify_counter(self,message:bytes,signature:bytes)->bool: ...
    def isolated(self,plan:Plan)->bool: ...
    def reserve(self,message:bytes,signature:bytes)->tuple: ...
    def finish(self,event:bytes)->tuple: ...
    def today_and_acceptance(self)->tuple: ...

class PinnedAuthority:
    """Bootstrap pins two independent Ed25519 public keys outside run input.
    The accounting service must reserve idempotently and durably before signing.
    No signing keys, service discovery, journal implementation or credential loading here.
    """
    def __init__(self,owner_key,counter_key,accounting,policy):
        need(owner_key.public_bytes_raw()!=counter_key.public_bytes_raw())
        self._owner,self._counter=owner_key,counter_key
        self._accounting,self._policy=accounting,policy
    def verify_owner(self,message,signature):
        return self._owner.verify(signature,message) is None
    def verify_counter(self,message,signature):
        return self._counter.verify(signature,message) is None
    def isolated(self,plan):
        return self._policy.attest_isolated_namespace(plan)
    def reserve(self,message,signature):
        need(self.verify_owner(message,signature))
        return self._accounting.reserve_once(message,signature)
    def finish(self,event):
        return self._accounting.acknowledge(event)
    def today_and_acceptance(self):
        return self._policy.taipei_today_and_acceptance()

class Posix:
    """For a future attested namespace with non-writable ancestors. PC fixture replaces all storage syscalls."""
    def mkdir(self,p):
        os.mkdir(p,0o700)
    def exclusive(self,p,data,state):
        fd=os.open(p,os.O_WRONLY|os.O_EXCL|os.O_CREAT|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
        try:
            state['written']=os.write(fd,data)
            need(state['written']==len(data))
            state['write_complete']=True
            os.fsync(fd)
            state['file_sync']=True
        finally:
            os.close(fd)
            state['close_complete']=True
    def external(self,p,data):
        self.exclusive(p,data,{})

class Session:
    """Two independent signed tickets. A reservation left pending is never reusable."""
    def __init__(self,plan,trusted,signatures,storage):
        self.plan=plan
        self.auth=trusted
        self.signatures=tuple(signatures)
        self.storage=storage
        self.phase='new'
        self.ids=[]
        self.messages=()
    def preflight(self,purpose,root,order,release,*,caller_run):
        p=self.plan
        need(self.phase=='new')
        self.phase='blocked'
        need(type(caller_run) is str and caller_run==p.run)
        need((p.host,p.purpose,p.order,p.release)==('241',purpose,order,release))
        need(all(re.fullmatch('[0-9a-f]{64}',v) for v in (order,release,p.run)))
        need(p.receipt==str(path(root)/'WRITE_RECEIPT.json') and root in p.scopes)
        separate(p.leaf,(*p.scopes,p.receipt))
        need(self.auth.isolated(p) is True)
        today,accepted=self.auth.today_and_acceptance()
        self.expires=deadline(accepted)
        need(today<self.expires)
        self.messages=tuple(canonical(dict(domain='CL1230-Q6-v1',plan=asdict(p),
                count=1,op=op,target=target,expiry=self.expires.isoformat()))
                for op,target in [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')])
        need(len(self.signatures)==2)
        for msg,sig in zip(self.messages,self.signatures):
            need(self.auth.verify_owner(msg,sig) is True)
        self.phase='ready'
    def consume(self,i):
        msg,sig=self.messages[i],self.signatures[i]
        today,accepted=self.auth.today_and_acceptance()
        need(today<min(deadline(accepted),self.expires))
        need(self.auth.isolated(self.plan) is True and self.auth.verify_owner(msg,sig) is True)
        record,proof=self.auth.reserve(msg,sig)
        need(self.auth.verify_counter(canonical(record),proof) is True)
        seq=record['sequence']
        need(type(seq) is int and seq>0 and (not self.ids or seq>self.ids[-1]))
        need(record==dict(sequence=seq,reservation=digest(msg),status='counted-pending',count=1)
             and type(record['count']) is int)
        self.ids.append(seq)
    def acknowledge(self,event):
        raw=canonical(event)
        record,proof=self.auth.finish(raw)
        need(self.auth.verify_counter(canonical(record),proof) is True and
             record==dict(event=digest(raw),status='durable'))
    def write(self,data):
        need(self.phase=='ready' and type(data) is bytes and data)
        self.phase='unknown'
        p=self.plan
        state=dict(run=p.run,plan_sha256=digest(canonical(asdict(p))),write_sha256=digest(data),
                   bytes=len(data),bytes_supplied=len(data),written=None,write_complete=False,
                   file_sync=False,close_complete=False,directory_sync='not attempted',
                   readback=False,expiry=self.expires.isoformat(),counts=self.ids)
        try:
            self.consume(0)
            self.storage.mkdir(p.leaf)
            self.acknowledge(dict(run=p.run,sequence=self.ids[0],status='directory-created'))
            self.consume(1)
            self.storage.exclusive(p.leaf+'/WINDOW_ERRORS_MAIN.npz',data,state)
            need(state['written']==len(data) and state['write_complete'] is True and
                 state['file_sync'] is True and state['close_complete'] is True)
            receipt=dict(state,status='written')
            self.storage.external(p.receipt,canonical(receipt))
            self.acknowledge(dict(receipt,receipt_sha256=digest(canonical(receipt))))
        except BaseException:
            # Any unacknowledged reservation stays pending even if this notification fails.
            try:
                self.acknowledge(dict(state,status='unknown-stop'))
            except BaseException:
                pass
            raise Stop('uncertain retention outcome; preserve, no retry') from None
        self.phase='done'
        return receipt
