"""CL1312 DenseTNT only. No self-issued approval, CLI, signer, service or retries."""
from profile13 import FOLLOW
import os, stat, time, json, pwd
from pathlib import Path
from bridge.controller import ROOT, KEYS, ident, root_identity
from bridge.transfer import need, pinned, sha, SEEDS, SIZE, names
from bridge.admission import ROLE

OWNER='5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b'
DECISION='c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a'
REQUEST='64a76db4e64728e691f2e531276b641ecedfd84682e4634b2693efd72cbc9ece'
SCOPE='0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d'
A='B3-source'
I='B3-intake'
B='B4'
ACTIONS={
 A:('open','producer-evidence-and-source-lease','export','sent-footer','acknowledged'),
 I:('open','intake','independent-readback','intake-verified','ack-sent'),
 B:('full-scan','rebound')}
def steps(role):
    seq=[(a,s) for s in SEEDS for a in ACTIONS[role]]
    if role==B:return [('three-unlabelled-scans',0),*seq,('B4-close',0)]
    return [*seq,('role-closed',0)]

def folder(fd):
    a=os.fstat(fd)
    need(stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o700)
    return [a.st_dev,a.st_ino]

def write_once(fd,name,obj):
    data=json.dumps(obj,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
    f=os.open(name,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o600,dir_fd=fd)
    with os.fdopen(f,'wb') as out:
        need(out.write(data)==len(data))
        out.flush()
        os.fsync(out.fileno())
    os.fsync(fd)

def prior(fd,name):
    with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd),'rb') as f:
        a=os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and a.st_nlink==1)
        need(stat.S_IMODE(a.st_mode)==0o600)
        data=f.read()
        need(len(data)==a.st_size)
    x=json.loads(data)
    need(ident(x)==sha(data))
    return x

import hashlib
class Registry:
    """A capability of the authenticated original operator supplies the release pin and
    parent FD. Keep it separate from the received plan and from the data directories."""
    def __init__(self,parent,role,plan,observed):
        need(role in ACTIONS and plan['stage']==role and plan['host']==ROLE[role])
        need(plan['root']==ROOT and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
        self.p,self.pin,self.role,self.parent=plan,ident(plan),role,parent
        self.obs=observed
        self.base=parent.journal_fd
        e=parent.approved_admin_record(role)
        need(ident(e)==parent.authenticated_admin_pin(role))
        need(e['binding']==[OWNER,DECISION,REQUEST,SCOPE,FOLLOW] and e['plan']==self.pin)
        need(e['journal']==folder(self.base) and e['host']==ROLE[role])
        need(e['attempt']==plan['attempt'] and e['review']==plan['review'] and plan['attempt'])
        need(e['authority']==plan['authority'] and e['release_scope']==('B' if role==B else 'A'))
        need(e['prior']=='unspent' and e['chain']==plan['chain'])
        need(e['issue_by']>=time.time() and e['no_retry'] is True)
        for k in ('B1_closes','B2_close_admin','same_build','original_retained','route'):
            pinned(plan[k]);need(e[k]==plan[k])
        need(set(e['closes'])==set(KEYS))
        for k in KEYS:
            c=e['closes'][k]
            need(c['family']==plan['B1_closes'] and c['outer_rc']==int(k=='20261006'))
            need(c['outer_exit']==hashlib.sha256((str(c['outer_rc'])+'\n').encode()).hexdigest())
            need(c['B1_rc']==c['B2_rc']==0 and c['B1_readback'] is True and c['B2_independent'] is True)
            need(c['B1_build']==c['B2_build'] and c['anchor']==plan['anchors'][k])
            for field in ('B1_receipt','B2_admin','B1_build','anchor'):
                pinned(c[field])
            if role!=B:need(plan['builds'][k]==c['B1_build'])
        need(e['CL1205_retained'] is True and e['originals_retained'] is True)
        self.e=e
        self.seq=steps(role)
        self.fd=None
        self.prefix='DenseTNT-CL1312-'+role
        self.acks={}
        self.records={}

    def verify_original_release(self,pin,role,attempt):
        return (pin,role,attempt)==(self.pin,self.role,self.p['attempt']) and ident(self.e)==self.parent.authenticated_admin_pin(role)

    def confirm_unspent_and_no_prior_output(self,p,o):
        need(p is self.p and o is self.obs and self.fd is None)
        try:os.stat(self.prefix,dir_fd=self.base,follow_symlinks=False)
        except FileNotFoundError:return self.parent.original_unspent(self.role,self.pin) is True
        return False

    def reconcile_runtime_and_imports(self,p,o):
        need(p is self.p and o is self.obs and self.e['runtime']==o['runtime'])
        return self.parent.check_loaded_members(self.role,p['code'],p['entry'],o['runtime']) is True

    def verify_bound_evidence(self,k,h,p):
        need(self.p is p and ident(p)==self.pin)
        if k=='anchor':return h==self.e['closes'][str(self.seed)]['anchor']
        if k=='origin':return h==self.e['closes'][str(self.seed)]['origin']
        return k in ('B1_closes','B2_close_admin','same_build','original_retained','route') and h==self.e[k]

    def verify_channel_and_both_roles(self,p,o):
        need(self.role in (A,I) and self.e['pair']==p['pair'])
        need(self.e['paired_plans'][self.role]==self.pin)
        for r in (A,I):pinned(self.e['paired_plans'][r])
        return self.parent.confirm_peer_release(self.e['paired_plans'],p['route'],p['pair']) is True

    def remaining_quota(self,pin,root):
        need(pin==self.pin and root==ROOT and self.role==I)
        return self.parent.effective_remaining_quota(ROOT,self.e['quota_receipt'])

    def advance(self,action,s,body):
        need(self.fd is not None and ident(self.p)==self.pin)
        if action!='hold':
            need(self.seq and self.seq[0]==(action,s))
            self.seq.pop(0)
        else:self.seq.clear()
        self.seed=s
        write_once(self.fd,f'{s}-{action}',dict(plan=self.pin,stage=self.role,step=action,seed=s,
                                                 time_ns=time.time_ns(),hash=ident(body),body=body))
        return True

    def consume_once(self,pin,role,attempt,action,s):
        need(self.verify_original_release(pin,role,attempt))
        if self.fd is None:
            need(time.time()<=self.e['issue_by'] and self.seq[0]==(action,s))
            need(self.e['journal']==folder(self.base))
            # Stage identity is fixed across differing ticket digests or invocation names.
            os.mkdir(self.prefix,0o700,dir_fd=self.base)
            os.fsync(self.base)
            self.fd=os.open(self.prefix,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW,dir_fd=self.base)
            folder(self.fd)
            write_once(self.fd,'begin',dict(plan=self.pin,release=ident(self.e),stage=self.role,
                                            attempt=attempt,pid=os.getpid(),when=time.time_ns()))
        return self.advance(action,s,dict(attempt=attempt))

    def append_private_once(self,pin,action,s,h,body):
        need(pin==self.pin and ident(body)==h)
        return self.advance(action,s,body)

    def verify_three_intake_receipts(self,p):
        need(self.role==B and p is self.p)
        a=self.e['A_close']
        need(a['source_exit']==a['intake_exit']==0 and a['no_hold'] is True)
        need(set(a['acks'])==set(KEYS) and self.parent.verify_paired_exits(a) is True)
        fd=os.open('DenseTNT-CL1312-B3-intake',os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=self.base)
        try:
            need(folder(fd)==a['intake_journal'])
            expected={'begin',*(f'{s}-{op}' for op,s in steps(I))}
            need(set(os.listdir(fd))==expected)
            need(prior(fd,'begin')['plan']==a['intake_plan'])
            for op,s in steps(I):
                rec=prior(fd,f'{s}-{op}')
                need((rec['plan'],rec['stage'],rec['step'],rec['seed'])==(a['intake_plan'],I,op,s))
                need(rec['hash']==ident(rec['body']))
                if op=='intake-verified':
                    need(rec['hash']==p['intakes'][str(s)])
                    self.records[rec['hash']]=rec['body']
                elif op=='ack-sent':
                    ack=rec['body']
                    need(ack['seed']==s and ack['intake']==p['intakes'][str(s)])
                    need(ident(ack)==a['acks'][str(s)])
                    self.acks[s]=ack
                elif op=='role-closed':
                    need(rec['hash']==a['intake_close'] and rec['body']['seeds']==list(SEEDS))
        finally:os.close(fd)
        return len(self.records)==len(self.acks)==3

    def verify_reader_and_independent_reference(self,p,o):
        return (self.role==B and self.e['basis']==p['basis'] and self.e['independent_code']==p['independent_code']
                and self.parent.no_provider_attached() is True and self.e['A_close']['root']==root_identity(Path(ROOT)))

    def private_record(self,pin):
        need(self.role==B and pin in self.records and ident(self.records[pin])==pin)
        return self.records[pin]

    def accepted_pair(self,p,s):
        need(self.role==B and p is self.p)
        return self.acks[s]

    def close(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd=None
