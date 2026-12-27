"""Install on the independent site side only. Its fixed current() factory must
be supplied by the original authenticated issuer. No candidate-controlled import roots.
No signing key, database or collection privilege in this process or child.
"""
import os,sys,hashlib
from pathlib import Path
from dataclasses import asdict
def require(ok):
    if not ok:raise RuntimeError('unverified external custody')
def sha(raw):return hashlib.sha256(raw).hexdigest()

class Client:
    def __init__(self,order,registrar,local):
        self.t,self.reg,self.local=order,registrar,local
        self.state='new'
    def authorized_order(self):
        require(self.state=='new')
        self.state='held'
        require(self.reg.authenticate_order(self.t) is True)
        self.state='authorized'
        return self.t
    def claim_unused_once(self,quota,t):
        from site_entry import QUOTA
        require(t is self.t and self.state=='authorized' and quota==QUOTA)
        self.state='held'
        # The external custodian holds the same exclusive desktop slot through closure.
        # This is an admission check of that existing slot, not another evaluation.
        proof=self.reg.admit_original_slot(quota,t.identity,t.plan.run,t.bundle,
              sha(t.before),sha(t.after),sha(t.start.encode()))
        require(proof.quota==quota and proof.identity==t.identity and proof.run==t.plan.run)
        require(proof.first_closed is True and proof.only_this_start is True
            and proof.slot_exclusive is True and proof.line==sha(t.start.encode()))
        for n in ('evaluations','operations','unknown','other_issuances'):
            value=getattr(proof,n)
            require(type(value) is int and value==0)
        self.state='park'
        return True
    def observe_and_bind(self,b,cmd):
        require(self.state=='park')
        self.state='held'
        self.b=b
        require(self.reg.observe_parked(b,cmd)==b.fingerprint())
        self.state='waiting'
        return True
    def reader_for(self,b):
        require(self.state=='park' and b.pid==os.getpid())
        self.state='held'
        return Reader(self.t,b,self.reg.attach_reader(b),self.local)
    def record_exit(self,pid,status,rc):
        previous=self.state
        self.state='held'
        require(self.reg.exit_observed(pid,status,rc) is True)
        require(previous=='waiting' and pid==self.b.pid and os.waitstatus_to_exitcode(status)==rc)
        self.status=status
        self.state='exit'
    def collect_separately(self,b,status):
        require(self.state=='exit' and b==self.b and self.status==status)
        self.state='held'
        return self.reg.post_check_in_ordinary_domain(b,status)

class Reader:
    def __init__(self,t,b,peer,local):
        self.t,self.binding,self.peer=t,b,peer
        self.caller_run=t.independent_run
        self.owner_key,self.counter_key=peer.owner_key,peer.counter_key
        self.policy,self.exchange=peer.policy,peer.exchange
        self.root=Path(sys.modules['site_entry'].__file__).resolve().parent
        self.index_rows,self.stats,self.tokens=local.verified_inputs(b)
    def verify_process(self,pid,birth,fp):
        return (pid==os.getpid()==self.binding.pid and birth==self.binding.birth
                and fp==self.binding.fingerprint()==self.peer.observed_fingerprint)
    def verify_permissions(self,quota,b,signatures):
        from site_entry import QUOTA
        from q6 import canonical,deadline
        require(quota==QUOTA and b==self.binding and len(signatures)==2)
        today,accepted=self.policy.taipei_today_and_acceptance()
        expiry=deadline(accepted)
        require(today<expiry)
        p=self.t.plan
        for sig,op,dest in zip(signatures,('mkdir','exclusive'),(p.leaf,p.leaf+'/WINDOW_ERRORS_MAIN.npz')):
            raw=canonical(dict(domain='CL1230-Q6-v1',plan=asdict(p),count=1,op=op,target=dest,expiry=expiry.isoformat()))
            require(self.owner_key.verify(sig,raw) is None)
        return self.peer.authorized_binding==b.fingerprint()
    def verify_immutable_bundle(self,pin,r):
        require(pin==self.t.bundle==sha(self.t.manifest) and self.t.run_fields==r)
        require(self.peer.approved_bundle==pin)
        for row in self.t.manifest.decode().splitlines():
            h,n=row.split('\t')
            require(self.approved_source(n,h))
        return True
    def approved_source(self,n,h):
        p=self.root/n
        return (p.name==n and not p.is_symlink() and sha(p.read_bytes())==h
                and (h+'\t'+n) in self.t.manifest.decode().splitlines())
    def import_matches(self,module,h):
        return (module.__name__=='ho_label' and Path(module.__file__).resolve()==self.root/'ho_label.py'
                and self.approved_source('ho_label.py',h))

def collect(runtime,b,raw_exit):
    """Only called by independent collector. No retained leaf access."""
    from site_entry import collect as run
    require(runtime.binding==b)
    rc=run(runtime,['post',b.ev,b.fields()['run_dir'],str(raw_exit)])
    if rc:return rc
    return run(runtime,['check',b.ev])
