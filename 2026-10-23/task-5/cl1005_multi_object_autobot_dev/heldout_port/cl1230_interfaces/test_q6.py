"""Invented authorities and storage. No external service or filesystem operations."""
import hmac,hashlib,os
from dataclasses import replace
from unittest.mock import patch
from datetime import date
import q6 as q

def sign(domain,msg):
    return hmac.digest(domain,msg,'sha256')
def reject(f):
    try:f()
    except q.Stop:return
    raise AssertionError('not refused')

class Mock:
    def __init__(self,fail=None):
        self.fail=fail
        self.events=[]
        self.seen=set()
        self.receipt=None
    def verify_owner(self,m,s):return hmac.compare_digest(sign(b'toy-owner',m),s)
    def verify_counter(self,m,s):return hmac.compare_digest(sign(b'toy-counter',m),s)
    def today_and_acceptance(self):return date(2026,12,14),None
    def isolated(self,p):return self.fail!='alias'
    def reserve(self,m,s):
        q.need(self.verify_owner(m,s) and m not in self.seen)
        self.seen.add(m)
        n=len(self.seen)
        self.events.append('reserve'+str(n))
        rec=dict(sequence=n,reservation=q.digest(m),count=1,status='counted-pending')
        proof=sign(b'toy-counter',q.canonical(rec))
        if self.fail=='proof'+str(n):proof=b''
        return rec,proof
    def finish(self,m):
        self.events.append('finish')
        if self.fail=='ack':raise OSError
        rec=dict(event=q.digest(m),status='durable')
        return rec,sign(b'toy-counter',q.canonical(rec))
    def mkdir(self,p):
        self.events.append('mkdir')
        if self.fail=='mkdir': raise OSError
    def exclusive(self,p,data,state):
        self.events.append('exclusive')
        state.update(written=len(data)-int(self.fail=='short'),file_sync=self.fail!='sync')
    def external(self,p,data):
        self.events.append('external')
        if self.fail=='receipt':raise OSError
        self.receipt=data

plan=q.Plan('a'*64,'b'*64,'c'*64,'/sealed/fake','/run/fake/WRITE_RECEIPT.json',
            ('/run/fake','/logs','/backups','/collector'),'test')
def make(a,p=plan,invalid=False):
    sig=[]
    for op,target in [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')]:
        msg=q.canonical(dict(domain='CL1230-Q6-v1',plan=q.asdict(p),op=op,target=target,count=1,expiry='2027-06-30'))
        sig.append(sign(b'toy-owner',msg))
    if invalid:sig.reverse()
    s=q.Session(p,a,sig,a)
    s.preflight('test','/run/fake','c'*64,'b'*64)
    return s
if __name__=='__main__':
    data=b'invented-bytes'
    a=Mock()
    s=make(a)
    r=s.write(data)
    assert a.events==['reserve1','mkdir','finish','reserve2','exclusive','external','finish']
    assert a.receipt==q.canonical(r) and r['counts']==[1,2] and r['write_sha256']==hashlib.sha256(data).hexdigest()
    assert r['file_sync'] and not r['readback'] and r['bytes']==r['written']==len(data)
    reject(lambda:s.write(data))
    reject(lambda:make(a).write(data))
    assert a.events.count('exclusive')==1
    print('PASS distinct signed counts before creation, receipt, replay refusal')
    reject(lambda:make(Mock(),invalid=True))
    reject(lambda:make(Mock('alias')))
    for leaf in ('/logs/hidden','/collector','/backups/copy','/sealed/../logs'):
        reject(lambda:make(Mock(),replace(plan,leaf=leaf)))
    for fail in ('proof1','proof2','mkdir','short','sync','ack','receipt'):
        a=Mock(fail)
        s=make(a)
        reject(lambda:s.write(data))
        assert s.phase=='unknown' and a.receipt is None
        reject(lambda:s.write(data))
        if fail in ('proof1','proof2','mkdir','ack'):assert 'exclusive' not in a.events
    print('PASS wrong signatures, invalid counts, overlap, alias, mkdir, short write, sync, ack and receipt failure')
    ops=[]
    with patch('os.open',side_effect=lambda p,f,m:ops.append((f,m)) or 50),patch('os.O_NOFOLLOW',1<<28,create=True),patch('os.O_CLOEXEC',1<<29,create=True),patch('os.write',return_value=len(data)),patch('os.close'),patch('os.fsync'),patch('builtins.open',side_effect=AssertionError):
        q.Posix().exclusive('/invented',data,{})
    assert len(ops)==1 and ops[0][1]==0o600 and ops[0][0]&os.O_EXCL
    assert q.deadline(date(2027,1,1))==date(2027,1,31) and q.deadline(date(2027,6,20))==date(2027,6,30)
    assert 'quarantine' in q.disposition(date(2027,6,30),None,plan.leaf,'241','/other')
    assert 'spoken' in q.disposition(date(2027,6,30),None,plan.leaf,'241',plan.leaf)
    print('PASS POSIX syscall mock, no reopen, earlier expiry, quarantine and named disposition only')
    class ToyKey:
        def __init__(self,domain):self.domain=domain
        def public_bytes_raw(self):return self.domain
        def verify(self,sig,msg):q.need(hmac.compare_digest(sig,sign(self.domain,msg)))
    owner,counter=ToyKey(b'toy-owner'),ToyKey(b'toy-counter')
    a=Mock()
    reject(lambda:q.PinnedAuthority(owner,owner,a,a))
    a.reserve_once=a.reserve
    a.acknowledge=a.finish
    a.attest_isolated_namespace=a.isolated
    a.taipei_today_and_acceptance=a.today_and_acceptance
    trusted=q.PinnedAuthority(owner,counter,a,a)
    s=make(trusted)
    s.storage=a
    assert s.write(data)['counts']==[1,2]
    reject(lambda:make(trusted,invalid=True))
    print('PASS pinned-key interface with toy verification objects and accounting service')
