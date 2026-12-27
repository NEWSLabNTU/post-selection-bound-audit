"""Synthetic desktop projection only. No real reader, signing authority, grant or ledger."""
from pathlib import Path
import sys,sqlite3,hashlib,json,runpy
from types import SimpleNamespace as NS
from dataclasses import asdict
from datetime import date
D=Path(__file__).resolve().parent
T=D.parents[3]
A=T/'cl1330_hp_origin/ac2'
K=T/'cl1330_keyan10/q6'
def pin(p,h):
    data=p.read_bytes()
    if hashlib.sha256(data).hexdigest()!=h:raise ValueError(p.name)
    return data
pin(K/'receiver30.py','6034160f22019d55e7eb3fc219e7f9b105c10a0c43e5b3861276941ef2dc7308')
old=T/'cl1306_keyan10/auto/desktop.py'
pin(old,'a497891f92c269c7b1377807379c072929c4e0f24e7fbd0d891d4a7dbe7fc1ec')
pins={n:h for h,n in (x.split() for x in pin(A.with_suffix('.tsv'),'29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416').decode().splitlines())}
for n in ('accounting_service.py','q6.py','site_entry.py','wire30.py'):pin(A/n,pins[n])
sys.path[:0]=[str(A),str(K)]
import site_entry as S,receiver30 as R,q6 as Q,wire30 as W,accounting_service as AC
old_check=runpy.run_path(str(old))['reconcile']
import posixpath,os
if os.name=='nt':S.os=NS(path=posixpath,getpid=os.getpid)
C,H=S.canonical,S.digest
class Toy:
    def __init__(self,label):self.label=label
    def public_bytes_raw(self):return self.label
    def tag(self,x):return hashlib.sha512(self.label+x).digest()
    def verify(self,value,msg):
        if self.tag(msg)!=value:raise ValueError('fixture mismatch')
def trial(offset):
    db=sqlite3.connect('',isolation_level='IMMEDIATE')
    try:
        db.executescript('PRAGMA foreign_keys=ON;PRAGMA synchronous=FULL;'+(T/'cl1294_autobot_service/service_schema.sql').read_text()+
            'CREATE TABLE external30(run,kind,body,proof,UNIQUE(run,kind));')
        if offset:
            # An unrelated synthetic history. Preserve its rows throughout.
            db.execute('INSERT INTO evaluation VALUES (?,?,?,?,?,?,?,?,?,?,?)',('prior','prior','prior','prior','prior','prior','a','b','written','p','q'))
            db.execute("INSERT INTO counted(run,operation,ticket) VALUES ('prior','mkdir','a')")
            db.commit()
        d=H(b'invented'),H(b'first-half')
        run,line=d
        r=dict(mode='real',run_dir='/toy',run_root='/toy/root',parent_sha256=run,evidence_program_sha256=run,config_sha256=run,release_sha256=run,shared_log_start_line_sha256=line)
        p=Q.Plan(run,run,run,'/toy-only','/toy/root/WRITE_RECEIPT.json',('/toy/root',),S.EXTENDED)
        b=S.Binding(run,run,333,'toy','/toy_launch/20260101T000000',C(r),run,'A',H(C(asdict(p))))
        owner,counter=Toy(b'fixture-owner'),Toy(b'fixture-counter')
        yes=lambda *x:True
        payload=b'synthetic only'
        store={}
        sig=tuple(owner.tag(C(dict(domain='CL1230-Q6-v1',plan=asdict(p),op=k,count=1,target=v,expiry='2027-06-30'))) for k,v in [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')])
        g=NS(binding=b,identity=run,independent_run=run,plan=p,owner_key=owner,counter_key=counter,sign_counter=counter.tag,signatures=sig,expiry='2027-06-30',attest_peer=yes,verify_authority_and_clock=yes,verify_isolation_and_expiry=yes,check_closed_first_and_exclusive_second=yes,confirm_original_log_and_access_marker=yes,exterior_receipt_sha256=lambda a:H(store[a]))
        desk=R.Desk(db,g,'invented')
        ep=W.Endpoint(desk)
        cli=AC.Accounting(b,counter,W.Remote(b,ep.invoke))
        policy=NS(attest_isolated_namespace=yes,taipei_today_and_acceptance=lambda:(date(2026,12,20),None))
        def check(n):
            raw=db.execute('SELECT body,proof FROM external30 WHERE run=? ORDER BY rowid',(run,)).fetchall()
            assert len(raw)==n
            for data,tag in raw:counter.verify(tag,data)
            wire=[json.loads(x[0]) for x in raw]
            tickets=[m['ticket'] for m in wire if m['ticket'] is not None]
            records=[m['event'] for m in wire]
            reader=dict(bound_plan=b.plan_hash,run=run,prelog=line,access_count=1,parents=1,lifetimes=1,systems=[20261006,20261007,20261008],previous_access_closed=True,serialized_sha256=H(payload),serialized_length=len(payload))
            status=old_check(asdict(p),tickets,records,reader)
            assert status==dict(evaluation=1,confirmed_reservations=(n+1)//2,unclosed=n%2,complete=n==4,allow_retry=False,allow_open=False)
            if n>=3:assert tickets[1]['after']==H(C(records[1]))
            return [e['sequence'] for e in records]
        def exchange(data):
            result=ep.invoke(data)
            if ep.serial>=2:check(ep.serial-2)
            return result
        cli.channel=W.Remote(b,exchange)
        def write(path,data,state):
            assert data==payload
            state.update(written=len(data),write_complete=True,file_sync=True,close_complete=True)
        storage=NS(mkdir=lambda path:None,exclusive=write,external=lambda path,value:store.update({path:value}))
        session=Q.Session(p,Q.PinnedAuthority(owner,counter,cli,policy),sig,storage)
        session.preflight(p.purpose,r['run_root'],run,run,caller_run=run)
        cli.start(run,p,session.messages)
        cli.link_reader(dict(invented=True))
        receipt=session.write(payload)
        rows=check(4)
        args=dict(pid=b.pid,birth=b.birth,verified_outer=True,first_half_sha=line,receipt_sha=H(store[p.receipt]),main_seal_sha=run,verified_check=True)
        try:result=R.reconcile(db,g,**args)
        except RuntimeError:
            if not offset:raise
            result=None
        print('5 prefixes PASS, file.after matched directory confirmation, actual',receipt['counts'],'desktop',rows,'receiver closed',result is not None)
        if not offset:assert len(result)==64 and rows==[1,1,2,2]
    finally:db.close()
trial(False)
trial(True)
print('Only synthetic temporary SQL and in-memory operations. Toy tags carry no authority.')

