"""PC operator only. POSIX, original administrative ledger and external DB.
No launch, keys, log append, site access or credential generation on import.
The caller must control the one unshared database and authenticate the original
operator order and observer transport independently of received job frames.
"""
from pathlib import Path
import os, stat, json
from contextlib import contextmanager
import authority30 as a
from authority30 import C,H,need
import relay30 as wire
import receiver30_r2 as receiver

SCHEMA="""
CREATE TABLE intent30(quota TEXT PRIMARY KEY, admin BLOB NOT NULL, first BLOB NOT NULL,
  second BLOB NOT NULL, state INTEGER NOT NULL, sig0 BLOB, sig1 BLOB, bound TEXT UNIQUE);
CREATE TABLE events30(quota TEXT NOT NULL REFERENCES intent30, seq INTEGER NOT NULL,
  event_sha TEXT NOT NULL, PRIMARY KEY(quota,seq));
"""
def filebytes(p):
    p=Path(p)
    need(p.is_absolute() and p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        z=os.fstat(f.fileno())
        need(stat.S_ISREG(z.st_mode) and z.st_nlink==1 and 0<z.st_size<=8192)
        b=f.read(8193)
        l=p.stat()
        need(len(b)==l.st_size==z.st_size and os.path.samestat(z,l) and
             (l.st_ctime_ns,l.st_mtime_ns)==(z.st_ctime_ns,z.st_mtime_ns))
        return b

class Register:
    def __init__(self,db,t,*,log,approved,approval_sha,clock,supervisor):
        need(os.name=='posix' and db.isolation_level=='IMMEDIATE' and not db.in_transaction)
        need(db.execute('PRAGMA synchronous').fetchone()[0]>=2)
        need(db.execute('PRAGMA foreign_keys').fetchone()[0]==1)
        need(db.execute('PRAGMA journal_mode').fetchone()[0].lower() in ('persist','delete','wal'))
        need(H(approved)==approval_sha and C(json.loads(approved))==approved)
        self.db,self.t,self.log,self.admin=db,t,log,approved
        self.today_and_acceptance,self.supervisor=clock,supervisor
        self.bound=None
        self.frame=None
        self.claimed=False
        self.closed=False
        self.live=False
    def prefix(self):
        need(H(self.t.before)==a.FIRST and filebytes(self.log)==self.t.after)
        return True
    def one(self,sql,*args):
        need(self.db.execute(sql,args).rowcount==1)
    @contextmanager
    def change(self):
        need(not self.db.in_transaction and not self.closed)
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            self.prefix()
            yield
    def verify_external_order(self,order):
        need(not self.claimed and self.admin==C(order))
        need(self.supervisor.verify_order_before_issue(self.admin) is True)
        t=self.t
        messages=a.intents(t.plan,a.deadline(self.today_and_acceptance()[1]).isoformat())
        need(order['signed_intents']==list(map(H,messages)))
        with self.change():
            for table in ('evaluation','journal','counted','external30','intent30','events30'):
                need(self.db.execute('SELECT 1 FROM '+table+' LIMIT 1').fetchone() is None)
            self.one('INSERT INTO intent30(quota,admin,first,second,state) VALUES(?,?,?,?,0)',
                     a.QUOTA,self.admin,*messages)
        self.claimed=True
        return True
    def signing_handle(self,key):
        custodian=self
        class Once:
            def sign(self,msg):
                reg=custodian
                with reg.change():
                    need(reg.claimed)
                    state,first,second=reg.db.execute('SELECT state,first,second FROM intent30 WHERE quota=? AND admin=?',
                                                     (a.QUOTA,reg.admin)).fetchone()
                    need(state in (0,2) and msg==(first,second)[state//2])
                    need(reg.supervisor.verify_order_before_issue(reg.admin) is True)
                    reg.one('UPDATE intent30 SET state=? WHERE quota=? AND state=?',state+1,a.QUOTA,state)
                # Both the order and the individual operation are now consumed for signing.
                # Interruption or signer failure cannot create a fresh reservation.
                return key.sign(msg)
        return Once()
    def seal_intent(self,order,i,m,proof):
        need(C(order)==self.admin and i in (0,1) and len(proof)==64)
        need(H(m)==order['signed_intents'][i])
        with self.change():
            self.one('UPDATE intent30 SET sig'+str(i)+'=?, state=? WHERE quota=? AND admin=? AND state=?',
                     proof,2*i+2,a.QUOTA,self.admin,2*i+1)
        return True
    def peer_live(self,b):
        return self.live and not self.closed and b==self.bound and self.supervisor.attested(b) is True
    def isolation(self,b):
        return self.peer_live(b) and self.supervisor.isolated(b) is True
    def order_current(self,owner,request,b,sigs):
        need((owner,request)==(a.OWNER,a.REQUEST) and self.isolation(b) and self.prefix())
        row=self.db.execute('SELECT admin,state,sig0,sig1,bound FROM intent30 WHERE quota=?',(a.QUOTA,)).fetchone()
        return row==(self.admin,5,*sigs,b.fingerprint())
    def exclusive_prefix(self,prior,line,b):
        return (self.peer_live(b) and self.prefix() and prior==a.FIRST and line==H(self.t.start.encode()))
    def marker(self,b,r,r1):
        need(self.peer_live(b))
        x=self.frame
        need(x[1]=='account' and x[2][:3]==[b.fingerprint(),2,'link_reader'])
        # Origin.marker has verified the two different serializations before forwarding.
        rec=x[2][3]
        return H(C(rec))==r and H(C(dict(rec,attempt=1)))==r1
    def ordinary_receipt_digest(self,b,p):
        need(self.peer_live(b) and p==self.t.plan.receipt)
        x=self.frame
        need(x[1]=='account' and x[2][:3]==[b.fingerprint(),6,'acknowledge'])
        e=dict(x[2][3])
        digest=e.pop('receipt_sha256')
        need(e['status']=='written' and digest==H(C(e)))
        return digest
    def receive(self,rx,tx,*,keys,expiry,pins,config_sha):
        need(self.claimed and not self.live and not self.closed and self.bound is None)
        t=self.t
        need(self.supervisor.owns_channel(rx,tx) is True)
        link=a.connector(t,proof=self,keys=keys,db=self.db,expiry=expiry,pins=pins,config_sha=config_sha)
        self.live=True
        try:
            for i in range(8):
                x=wire.receive(rx)
                self.frame=x
                if i==0:
                    need(x[1]=='bind' and len(x[2])==10)
                    _,_,fp,ph,pid,tick,*_=x[2]
                    b=a.Binding(t.identity,t.independent_run,pid,tick,t.ev,C(t.run_fields),a.BUNDLE,t.branch,ph)
                    need(b.fingerprint()==fp and wire.binding_fields(b)==x[2])
                    self.bound=b
                    need(self.isolation(b))
                    with self.change():
                        self.one('UPDATE intent30 SET bound=?,state=5 WHERE quota=? AND admin=? AND state=4 AND bound IS NULL',
                                 fp,a.QUOTA,self.admin)
                    desk=wire.Desktop(*link(x[2]))
                    self.g=desk.g
                need(x[1]=='exit' or self.isolation(self.bound))
                with self.change():
                    self.one('INSERT INTO events30 VALUES(?,?,?)',a.QUOTA,i,H(C(x)))
                answer=desk.handle(x)
                wire.write(tx,answer)
                if x[1]=='exit':
                    self.status=desk.exit_status
                    return self.status
            raise RuntimeError('no verified exit')
        finally:
            self.live=False
            self.closed=True
            self.frame=None
    def reconcile(self,proof):
        need(self.closed and self.status==(0,0) and self.prefix())
        need(self.supervisor.verify_collection(self.bound,self.status,proof) is True)
        need(self.db.execute('SELECT count(*) FROM events30 WHERE quota=?',(a.QUOTA,)).fetchone()==(8,))
        return receiver.reconcile(self.db,self.g,pid=self.bound.pid,birth=self.bound.birth,
            verified_outer=True,first_half_sha=H(self.t.start.encode()),receipt_sha=proof['receipt'],
            main_seal_sha=proof['main_seal'],verified_check=True)
