"""PC fixture service. Invented plans only. No discovery, reset, resume or repair."""
import json
from pathlib import Path
import sqlite3
from q6 import need, digest, canonical, Stop

DB=Path(__file__).resolve().with_name('invented.sqlite')

class Counter:
    def __init__(self,owner,proof,*,create=False):
        self.owner,self.proof=owner,proof
        self.active=None
        if create:
            with DB.open('xb'):
                pass
        self.db=sqlite3.connect(DB.as_uri()+'?mode=rw',uri=True,isolation_level='IMMEDIATE')
        need(self.db.execute('PRAGMA journal_mode=PERSIST').fetchone()[0]=='persist')
        self.db.execute('PRAGMA synchronous=FULL')
        if create:
            self.db.executescript("""
            CREATE TABLE evaluation(id TEXT PRIMARY KEY, run TEXT UNIQUE, plan TEXT UNIQUE, leaf TEXT UNIQUE);
            CREATE TABLE issued(seq INTEGER PRIMARY KEY AUTOINCREMENT, run TEXT, op TEXT,
                ticket TEXT UNIQUE, UNIQUE(run,op));
            CREATE TABLE receipts(run TEXT PRIMARY KEY, body BLOB);
            CREATE TABLE acks(run TEXT, kind TEXT, body BLOB, proof BLOB, PRIMARY KEY(run,kind));
            """)
    def start(self,identity,plan,messages):
        need(self.active is None and identity.startswith('invented-') and plan.leaf.startswith('/invented/'))
        need(len(messages)==2)
        for msg,op in zip(messages,('mkdir','exclusive')):
            obj=json.loads(msg)
            target=plan.leaf if op=='mkdir' else plan.leaf+'/WINDOW_ERRORS_MAIN.npz'
            need(obj['op']==op and obj['target']==target and obj['count']==1 and
                 canonical(obj['plan'])==canonical(vars(plan)) and obj['domain']=='CL1230-Q6-v1')
        try:
            with self.db:
                self.db.execute('INSERT INTO evaluation VALUES (?,?,?,?)',
                    (identity,plan.run,digest(canonical(vars(plan))),plan.leaf))
        except sqlite3.IntegrityError:
            raise Stop('evaluation already issued; no resume') from None
        self.active=(plan,tuple(messages))
        self.next='mkdir'
        self.sequences=[]
    def signed(self,record):
        return record,self.proof(canonical(record))
    def reserve_once(self,msg,signature):
        need(self.active is not None)
        plan,messages=self.active
        op=self.next
        self.next='blocked'
        need(op in ('mkdir','exclusive') and msg==messages[int(op=='exclusive')])
        self.owner.verify(signature,msg)
        with self.db:
            cur=self.db.execute('INSERT INTO issued(run,op,ticket) VALUES (?,?,?)',(plan.run,op,digest(msg)))
            seq=cur.lastrowid
        self.sequences.append(seq)
        self.next='pending-'+op
        return self.signed(dict(sequence=seq,reservation=digest(msg),count=1,status='counted-pending'))
    def external(self,path,body):
        plan,_=self.active
        need(self.next=='pending-exclusive' and path==plan.receipt)
        r=json.loads(body)
        need(r['run']==plan.run and r['counts']==self.sequences and r['status']=='written')
        need(r['plan_sha256']==digest(canonical(vars(plan))) and r['readback'] is False)
        need(r['written']==r['bytes_supplied']==r['bytes'] and r['bytes']>0 and
             all(r[k] is True for k in ('write_complete','file_sync','close_complete')))
        with self.db:
            self.db.execute('INSERT INTO receipts VALUES (?,?)',(plan.run,body))
        self.next='external'
    def acknowledge(self,body):
        need(self.active is not None)
        plan,_=self.active
        event=json.loads(body)
        kind=event['status']
        step=self.next
        self.next='blocked'
        need(event['run']==plan.run)
        after='blocked'
        if kind=='directory-created':
            need(step=='pending-mkdir' and self.sequences==[event['sequence']])
            after='exclusive'
        elif kind=='written':
            need(step=='external')
            # Consult the exterior receipt, never the retained object.
            raw,=self.db.execute('SELECT body FROM receipts WHERE run=?',(plan.run,)).fetchone()
            need(event.pop('receipt_sha256')==digest(raw) and canonical(event)==raw)
            after='done'
        else:
            need(kind=='unknown-stop')
        ack,proof=self.signed(dict(event=digest(body),status='durable'))
        with self.db:
            self.db.execute('INSERT INTO acks VALUES (?,?,?,?)',(plan.run,kind,body,proof))
        self.next=after
        return ack,proof
    def trace(self):
        for identity,run in self.db.execute('SELECT id,run FROM evaluation ORDER BY rowid'):
            events=self.db.execute('SELECT seq,op FROM issued WHERE run=? ORDER BY seq',(run,)).fetchall()
            closed={}
            for kind,body,proof in self.db.execute('SELECT kind,body,proof FROM acks WHERE run=? ORDER BY rowid',(run,)):
                ack=dict(event=digest(body),status='durable')
                need(proof==self.proof(canonical(ack)))
                closed[kind]=json.loads(body)
            yield identity,events,closed
