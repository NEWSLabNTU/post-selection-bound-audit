"""Offline stand-ins, ephemeral keys, one empty synthetic database per case."""
import sys,sqlite3,tempfile,json,hashlib
from pathlib import Path
from datetime import date
from dataclasses import asdict
from types import SimpleNamespace as NS
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
D=Path(__file__).resolve().parent
R=D.parents[1]/'cl1330_hp_origin/ac2'
print('desk',hashlib.sha256((D/'receiver30_r2.py').read_bytes()).hexdigest())
tsv=R.with_suffix('.tsv').read_bytes()
assert hashlib.sha256(tsv).hexdigest()=='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
for line in tsv.decode().splitlines():
 h,n=line.split('\t')
 assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h
sys.path[:0]=[str(D),str(R)]
import receiver30_r2 as r,site_entry as s,q6,accounting_service as service
C,H=s.canonical,s.digest
P=Ed25519PrivateKey.generate;owner,counter=P(),P()
def pub(k):
 x=k.public_key()
 return NS(verify=x.verify,public_bytes_raw=lambda:x.public_bytes(Encoding.Raw,PublicFormat.Raw))
def trial(error,offset=0):
 with tempfile.TemporaryDirectory() as t:
    db=sqlite3.connect(t+'/fake.sqlite',isolation_level='IMMEDIATE')
    db.executescript('''PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;
    CREATE TABLE evaluation(quota PRIMARY KEY,identity,run UNIQUE,binding,plan,start_line,mkdir_ticket,file_ticket,state,reader_link,receipt);
    CREATE TABLE journal(run,tag,body,acknowledgment,proof,UNIQUE(run,tag));
    CREATE TABLE counted(sequence INTEGER PRIMARY KEY,run,operation,ticket UNIQUE);
    CREATE TABLE external30(run,kind,body,proof,UNIQUE(run,kind));''')
    if offset:db.execute('INSERT INTO counted VALUES(?,?,?,?)',(offset,'other','unrelated','dummy'));db.commit()
    d=H(b'fiction')
    fields=dict(mode='real',run_dir='/mock',run_root='/mock/root',parent_sha256=d,evidence_program_sha256=d,config_sha256=d,release_sha256=d,shared_log_start_line_sha256=d)
    plan=q6.Plan(d,d,d,'/fake','/mock/root/WRITE_RECEIPT.json',('/mock/root',),s.EXTENDED)
    b=s.Binding(d,d,333,'fixture','/mock_launch/20260101T010101',C(fields),d,'A',H(C(asdict(plan))))
    yes=lambda *a:True
    keep={}
    msg=tuple(C(dict(domain='CL1230-Q6-v1',plan=asdict(plan),count=1,op=op,target=target,expiry='2027-06-30')) for op,target in [('mkdir','/fake'),('exclusive','/fake/WINDOW_ERRORS_MAIN.npz')])
    sigs=tuple(owner.sign(m) for m in msg)
    g=NS(identity=d,binding=b,independent_run=d,plan=plan,signatures=sigs,expiry='2027-06-30',owner_key=pub(owner),counter_key=pub(counter),sign_counter=counter.sign,
      attest_peer=lambda a,b:a=='synthetic',verify_authority_and_clock=yes,verify_isolation_and_expiry=yes,
      check_closed_first_and_exclusive_second=lambda *a:error!='deny',confirm_original_log_and_access_marker=yes,
      exterior_receipt_sha256=lambda p:H(keep[p]))
    desk=r.Desk(db,g,'synthetic')
    class Channel:
        def __getattr__(self,k):
            def send(*a):
                z=desk.invoke(k,*a)
                if error=='lost' and k=='start':raise ConnectionError()
                return z
            return send
    cli=service.Accounting(b,g.counter_key,Channel())
    p=NS(attest_isolated_namespace=yes,taipei_today_and_acceptance=lambda:(date(2026,12,20),None))
    auth=q6.PinnedAuthority(g.owner_key,g.counter_key,cli,p)
    def mkdir(path):
        if error=='dir':raise OSError()
        keep[path]=True
    def write(path,buf,state):
        if error=='file':raise OSError()
        assert keep['/fake'] and path not in keep
        keep[path]=buf
        state.update(written=len(buf),write_complete=True,file_sync=True,close_complete=True)
    store=NS(mkdir=mkdir,exclusive=write,external=lambda path,val:keep.update({path:val}))
    sess=q6.Session(plan,auth,sigs,store)
    sess.preflight(s.EXTENDED,'/mock/root',d,d,caller_run=d)
    ctor=0
    try:
        cli.start(d,plan,sess.messages)
        ctor+=1
        cli.link_reader({'example':True})
        sess.write(b'synthetic bytes')
    except (OSError,RuntimeError,q6.Stop):
        if error is None:raise
    assert ctor==int(error not in ('lost','deny'))
    count=db.execute('select count(*) from counted').fetchone()[0]-int(offset>0)
    assert count=={'dir':1,'file':2,None:2,'lost':0,'deny':0}[error]
    print('case',error,'constructed',ctor,'reservations',count,'phase',sess.phase)
    if error is None:
        args=dict(pid=333,birth='fixture',verified_outer=True,first_half_sha=d,receipt_sha=H(keep[plan.receipt]),main_seal_sha=d,verified_check=True)
        assert len(r.reconcile(db,g,**args))==64
        args['receipt_sha']=H(b'other')
        try:r.reconcile(db,g,**args)
        except RuntimeError:pass
        else:raise AssertionError()
        try:r.Desk(db,g,'synthetic').invoke('start',msg)
        except sqlite3.IntegrityError:pass
        else:raise AssertionError()
    db.close()
for err in ('deny','lost','dir','file',None):trial(err)
for offset in (1,19):trial(None,offset)
print('PASS counter and receiver only; altered receipt, replay refused')
