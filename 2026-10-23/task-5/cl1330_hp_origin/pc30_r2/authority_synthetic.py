"""PC-only synthetic. No production launcher, signing service, research object or real registration."""
from pathlib import Path
import tempfile,sys,os,subprocess,shutil,sqlite3
from types import SimpleNamespace as NS
from datetime import date
from dataclasses import asdict
from hashlib import sha256
D=Path(__file__).resolve().parent
R=D.parent/'ac2'
B=D/'site'
import ast,time,json,math,socket,threading,copy
K=D.parents[1]/'cl1330_keyan10/q6'
if len(sys.argv)>1:
    os.chdir(R)
    import custody30
    os.umask(0o077)
    client=custody30.current()
    t=client.authorized_order()
    import site_entry as s,q6,wire30,accounting_service as service
    from custody30.channel import C,H,birth
    assert sys.argv[1:]==['reader']+s.argv_for(t.run_fields)
    assert client.claim_unused_once(s.QUOTA,t)
    def bind(pid):
        return s.Binding(t.identity,t.plan.run,pid,birth(pid),t.ev,C(t.run_fields),t.bundle,t.branch,H(C(asdict(t.plan))))
    r,w=os.pipe()
    pid=os.fork()
    if not pid:
        os.close(w)
        b=bind(os.getpid())
        assert os.read(r,65)==b.fingerprint().encode()
        os.close(r)
        try:
            runtime=client.reader_for(b)
            assert runtime.verify_immutable_bundle(b.bundle,t.run_fields)
            assert runtime.verify_process(b.pid,b.birth,b.fingerprint())
            assert runtime.verify_permissions(s.QUOTA,b,t.signatures)
            account=service.Accounting(b,runtime.counter_key,wire30.Remote(b,runtime.exchange))
            auth=q6.PinnedAuthority(runtime.owner_key,runtime.counter_key,account,runtime.policy)
            session=q6.Session(t.plan,auth,t.signatures,q6.Posix())
            session.preflight(s.EXTENDED,t.run_fields['run_root'],t.plan.order,t.plan.release,caller_run=b.run)
            import ho_reader
            # Exact ac2 functions. No numpy objects are used in the administrative record.
            def extract(name,names,ns):
                tree=ast.parse((R/name).read_bytes())
                nodes=[n for n in tree.body if getattr(n,'name',None) in names]
                assert len(nodes)==len(names)
                exec(compile(ast.Module(body=nodes,type_ignores=[]),name,'exec'),ns)
                return NS(**ns)
            U=extract('ho_common.py',('Refused','need','now','sha_bytes','plain','append_line','put'),
                dict(os=os,time=time,math=math,json=json,hashlib=__import__('hashlib'),np=NS(ndarray=(),generic=())))
            funcs=extract('ho_label.py',('registered_reader','prepared_log'),dict(U=U,os=os,json=json))
            f=t.run_fields
            root=Path(f['run_root'])
            run=NS(site=NS(identity=t.identity,binding=b),registration_attempted=False,accounting=account,session=session,
                a=NS(mode='real',release=f['release'],shared_line=f['shared_log_start_line_sha256'],config_sha=f['config_sha256']),
                server_log=f['run_dir']+'/ACCESS_LOG_HO7B_MULTI.jsonl',root=str(root),opened=False,reserved=False,
                at=lambda stage:U.append_line(root/'run/EVENTS.jsonl',dict(event='stage',stage=stage)))
            def ctor():
                assert account.phase=='registered' and not run.opened
                return funcs.prepared_log(run,ho_reader)
            if os.environ['SYNTHETIC_CASE']=='bad-order':
                old=U.put
                def wrong(path,data):
                    old(path,(json.dumps(json.loads(data),ensure_ascii=False,sort_keys=True)+'\n').encode())
                U.put=wrong
            run.at('environment')
            log=funcs.registered_reader(run,ctor)
            assert log.begin('2026-12-20 00:00:00 +0800',t.plan.release,ho_reader.own_sha256(),ho_reader.REAL.a1_manifest_sha256)==2
            assert run.opened and account.phase=='reader-linked'
            receipt=session.write(b'wholly synthetic no samples')
            assert receipt['readback'] is False and session.phase=='done'
            run.at('labels_closed')
            U.put(root/'RESULTS_MAIN.json',C({'synthetic':True}))
            U.put(root/'MAIN_SEAL.json',C({'WRITE_RECEIPT.json':H(C(receipt)),'RESULTS_MAIN.json':H(C({'synthetic':True}))}))
            final=dict(label_openings=1,binding_sha256=b.fingerprint(),exit_code=0,outcome='synthetic',stage='finish')
            U.put(root/'run/DONE.json',C(final))
            U.append_line(run.server_log,dict(final,event='closed',run_root=str(root)))
            os._exit(0)
        except RuntimeError:
            if os.environ['SYNTHETIC_CASE'] in ('bad-signature','isolation','bad-order','deny'):os._exit(31)
            raise
    os.close(r)
    b=bind(pid)
    argv=[x.decode() for x in Path('/proc/self/cmdline').read_bytes().split(b'\0')[:-1]]
    assert client.observe_and_bind(b,argv)
    os.write(w,b.fingerprint().encode())
    os.close(w)
    _,status=os.waitpid(pid,0)
    client.record_exit(pid,status,os.waitstatus_to_exitcode(status))
    assert client.collect_separately(b,status)==0
    assert 'ho_label' not in sys.modules and 'site_bootstrap' not in sys.modules
    sys.exit(0)

sys.path[:0]=[str(D),str(B),str(R),str(K)]
import relay30
import site_entry as s,q6,desk_link,receiver30_r2 as receiver,custody30
from custody30.channel import pair,H,C,birth
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey as Key
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
def pub(k):return k.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw).hex()
assert H((K/'receiver30_r2.py').read_bytes())==custody30.RECEIVER
assert H((K/'test30_r2.py').read_bytes())=='568e8c8a6492584f32fc593ce3bd2e24c0460a466faa5fe95cacce17d9bfdea2'
schema=(K/'test30_r2.py').read_text('utf8').split("db.executescript('''")[1].split("'''")[0]
assert H((K/'authority30.py').read_bytes())=='ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55'
import authority30 as A
def trial(case):
 with tempfile.TemporaryDirectory() as td:
    tmp=Path(td)
    root=tmp/'ordinary'/'root'
    (root/'run').mkdir(parents=True)
    v=tmp/'env'
    sp=v/('lib/python%d.%d/site-packages'%sys.version_info[:2])
    pkg=sp/'custody30'
    shutil.copytree(B/'custody30',pkg)
    (v/'bin').mkdir()
    exe=v/'bin/python'
    exe.symlink_to(sys.executable)
    (v/'pyvenv.cfg').write_text('home = '+str(Path(sys.executable).parent)+'\ninclude-system-site-packages = true\n')
    keys=['invented-%05d'%i for i in range(4817)]
    ident=H(os.urandom(24))
    # Test process only: relocate roots and substitute the fictitious desktop prefix
    # and raw input digest. No original PC log, credentials or config are accessed.
    before=b'synthetic PC prefix only'.ljust(496,b' ')+b'\n'
    A.FIRST=H(before)
    A.ORIGINAL=H(b'not real')
    A.FORMAL,A.ROOT,A.LEAF,A.SITE,A.CACHE=map(str,(root.parent,root,tmp/'toy',tmp/'site',tmp/'cache'))
    Path(A.SITE).mkdir()
    plan=q6.Plan(ident,H(A.release_bytes(ident)),A.ORDER,A.LEAF,str(root/'WRITE_RECEIPT.json'),
        (A.ROOT,A.FORMAL,A.FORMAL+'_launch',A.SITE,A.CACHE),s.EXTENDED)
    tm='2026-12-20 00:00:00 +0800'
    start=f'- 第 2 条前半 | PC 时刻 {tm} | 241 时刻 {tm} | 放行单 {plan.release} | 读取器 {relay30.READER} | 封存清单 {relay30.SEAL} | 目的 {s.EXTENDED}'
    (tmp/'site/RELEASE.start_line').write_text(start,encoding='utf8')
    own=Key.generate()
    ctr=Key.generate()
    anchor=dict(receiver=custody30.RECEIVER,bundle=custody30.BUNDLE,pid=os.getpid(),uid=os.getuid(),
        birth=birth(os.getpid()),owner=pub(own),counter=pub(ctr))
    p=pkg/'peer.json'
    p.write_bytes(C(anchor));p.chmod(0o400);pkg.chmod(0o500)
    fields=dict(mode='real',run_dir=str(root.parent),run_root=str(root),parent_sha256=H((R/'ho_label.py').read_bytes()),config=A.SITE+'/label_ac.json',
        evidence_program_sha256=H((R/'ho_evidence.py').read_bytes()),release=A.SITE+'/RELEASE',config_sha256=ident,release_sha256=plan.release,shared_log_start_line_sha256=H(start.encode()))
    msg=[C(dict(domain='CL1230-Q6-v1',plan=asdict(plan),count=1,op=op,target=target,expiry='2027-06-30'))
         for op,target in (('mkdir',plan.leaf),('exclusive',plan.leaf+'/WINDOW_ERRORS_MAIN.npz'))]
    t=NS(identity=ident,independent_run=ident,ev=fields['run_dir']+'_launch/20260101T010101',plan=plan,
         branch=case if case in ('A','C') else 'C',run_fields=fields,before=before,after=before+start.encode()+b'\n',
         original_config=b'not real',original_sha=A.ORIGINAL,start=start,manifest=R.with_suffix('.tsv').read_bytes(),bundle=custody30.BUNDLE)
    pc=NS(**{k:v for k,v in vars(t).items() if k!='original_config'})
    assert not hasattr(pc,'original_config')
    owner,request=(K/'OWNER.txt').read_bytes(),(K/'REQUEST.txt').read_bytes()
    pins=A.approval(owner,request,before,t.manifest)
    k1,k2=custody30.public(pub(own)),custody30.public(pub(ctr))
    order=dict(quota=s.QUOTA,issuer='Research10-PC operation witness',owner=H(owner),request=H(request),
      bundle=t.bundle,prior=H(before),start=H(start.encode()),identity=ident,run=ident,plan=H(C(asdict(plan))),
      branch=t.branch,ev=t.ev,role_key=pub(own),counter_key=pub(ctr),config_sha=ident,
      signed_intents=list(map(H,msg)),run_fields=H(C(fields)))
    seals=[]
    def seal_order(o,i,m,sig):
        assert o==order and i==len(seals) and m==msg[i]
        k1.verify(sig,m)
        seals.append(sig)
        return True
    clock=lambda:(date(2026,12,20),None)
    registry=NS(today_and_acceptance=clock,verify_external_order=lambda o:o==order,seal_intent=seal_order)
    pc.signatures=A.witness(pc,owner=owner,request=request,expected=order,registry=registry,key=own,
                           public=k1,counter=k2,expiry='2027-06-30')
    assert tuple(seals)==pc.signatures and len(seals)==2
    sigs=list(pc.signatures)
    if case=='bad-signature':sigs[1]=own.sign(b'not the ticket')
    t.signatures=sigs
    db=sqlite3.connect(':memory:',isolation_level='IMMEDIATE')
    db.execute("PRAGMA foreign_keys=ON")
    # Original Counter requires delete/persist/wal. Use a temporary disk database.
    db.close()
    db=sqlite3.connect(tmp/'fixture.sqlite',isolation_level='IMMEDIATE',check_same_thread=False)
    db.executescript(schema)
    db.execute("insert into counted values(19,'prior','unrelated','invented')")
    db.commit()
    class Synth:
        def authenticate_order(self,o):return o is t and o.identity==ident
        def admit_original_slot(self,*args):
            return NS(quota=s.QUOTA,identity=ident,run=ident,line=H(start.encode()),first_closed=True,
                only_this_start=True,slot_exclusive=True,evaluations=0,operations=0,unknown=0,other_issuances=0)
        def observe_parked(self,b,cmd):
            self.b=b
            ev=Path(t.ev)
            ev.mkdir(parents=True)
            (ev/'RUN.json').write_bytes(C(fields))
            (ev/'CALL.txt').write_text('caller synthetic\n')
            (ev/'GATE.txt').write_text('gates passed synthetic\n')
            (ev/'PID').write_text(str(b.pid))
            exe=os.readlink('/proc/%d/exe'%b.pid)
            (ev/'PROCESS.txt').write_text(f"pid={b.pid} ppid={proc.pid} comm=python exe={exe} cmd={' '.join(cmd)}\n")
            self.sample='gpu0 free_mib=0 used_mib=0\nprocesses: none, reading ok\ndisk /synthetic 0\ndisk /fixture 0\nram_available_kb 0\n'
            (ev/'BEFORE.txt').write_text(self.sample)
            (ev/'DURING.txt').write_text('sample 2026-01-01T01:01:01+08:00\nlast_event synthetic\n')
            g=NS(identity=ident,binding=b,independent_run=ident,plan=plan,signatures=sigs,expiry='2027-06-30',
                owner_key=k1,counter_key=k2,attest_peer=lambda peer,x:peer==(b.pid,os.getuid()) and x==b,
                verify_authority_and_clock=lambda quota,x:x==b and quota==s.QUOTA)
            return g,NS(attest_isolated_namespace=lambda p:p==plan and case!='isolation',taipei_today_and_acceptance=clock)
        def exit_observed(self,pid,status,rc):
            self.rc=rc
            (Path(t.ev)/'EXIT').write_text(f'rc={rc} signal=none ended=2026-01-01T01:01:02+08:00\n')
            (Path(t.ev)/'AFTER.txt').write_text('sample 2026-01-01T01:01:03+08:00\n'+self.sample)
            return not Path('/proc/%d'%pid).exists() and pid==self.b.pid and rc==(0 if case in ('A','C') else 31)
        def post_check_in_ordinary_domain(self,b,status):
            if self.rc==31:
                assert db.execute('select count(*) from evaluation').fetchone()==(int(case=='bad-order'),)
                assert not Path(plan.leaf).exists()
                return 0
            # Synthetic exterior receipt only. No read of the retained path.
            from isolation import Ordinary
            ns=Ordinary(plan,NS(isolated=lambda p:p==plan))
            ns.allow(plan.receipt,str(root/'MAIN_SEAL.json'))
            receipt=relay30.ordinary(plan.receipt)
            seal=relay30.ordinary(str(root/'MAIN_SEAL.json'))
            assert json.loads(seal)['WRITE_RECEIPT.json']==H(receipt)
            from ordinary30 import Collector
            def exited(pid,tick,fp,st):
                return (pid,tick,fp,st)==(b.pid,b.birth,b.fingerprint(),status) and not Path('/proc/%d'%pid).exists()
            def finish(ob,st,rr,ss,pp):
                return ob==b and st==status and rr==H(receipt) and ss==H(seal) and pp==H((Path(t.ev)/'POST_EXIT.json').read_bytes())
            collector=Collector(t,b,ns.authority,status,exited,finish)
            assert collector.once(R)==0 and collector.seen
            assert len(receiver.reconcile(db,self.g,pid=b.pid,birth=b.birth,verified_outer=(self.rc==0),
              first_half_sha=H(start.encode()),receipt_sha=H(receipt),main_seal_sha=H(seal),
              verified_check=(decode_ok(receipt))))==64
            assert [row[0] for row in db.execute('select sequence from counted where run=? order by sequence',(ident,))]==[20,21]
            return 0
    def decode_ok(raw):
        import json
        x=json.loads(raw)
        return x['status']=='written' and x['readback'] is False and x['counts']==[20,21]
    a,b=pair()
    a.settimeout(12)
    # Disposable synthetic program, never the heldout executable. Same argv schema for ho_evidence.
    runner=tmp/'site_bootstrap.py'
    runner.write_text("import runpy\nrunpy.run_path("+repr(str(Path(__file__).resolve()))+",run_name='__main__')\n")
    args=['python','-I','-B','site_bootstrap.py','reader']+s.argv_for(fields)
    try:
        with subprocess.Popen(args,executable=str(exe),env={'PATH':str(exe.parent)+':/usr/bin:/bin', 'SYNTHETIC_CASE':case},cwd=tmp,stdin=b) as proc:
            b.close()
            # Transport has the actual fixture UID and kernel command line, never the 241 launcher.
            origin=Synth()
            outcome=[]
            server,client=socket.socketpair()
            server.settimeout(12);client.settimeout(12)
            def desktop():
                def check(fields):
                    assert fields==relay30.binding_fields(origin.b)
                    def live(b):
                        return b==origin.b and birth(b.pid)==b.birth
                    def marker(b,one,two):
                        # Synthetic independent observer compares ordinary proof digests only.
                        raw1=relay30.ordinary(str(root.parent/'ACCESS_LOG_HO7B_MULTI.jsonl'))
                        raw2=relay30.ordinary(str(root/'run/ACCESS_HO7B.jsonl'))
                        return live(b) and (H(C(json.loads(raw1))),H(C(json.loads(raw2))))==(one,two)
                    def receipt(b,p):
                        assert live(b) and p==plan.receipt
                        return H(relay30.ordinary(plan.receipt))
                    proof=NS(today_and_acceptance=clock,peer_live=live,isolation=live,
                        order_current=lambda o,r,b,z:(o,r,b,tuple(z))==(H(owner),H(request),origin.b,pc.signatures),
                        exclusive_prefix=lambda prior,line,b:live(b) and prior==H(before) and line==H(start.encode()),
                        marker=marker,ordinary_receipt_digest=receipt)
                    cb=A.connector(pc,proof=proof,keys=(k1,k2,ctr.sign),db=db,expiry='2027-06-30',pins=pins,config_sha=ident)
                    result=cb(fields)
                    origin.g=result[1]
                    assert isinstance(origin.g,A.Grant)
                    return result
                try:
                    with server,server.makefile('rb') as rx,server.makefile('wb') as tx:
                        outcome.append(relay30.accept(rx,tx,check))
                except RuntimeError:
                    assert case=='deny'
                    outcome.append('refused')
            worker=threading.Thread(target=desktop,daemon=True)
            worker.start()
            with client,client.makefile('rb') as rx,client.makefile('wb') as tx:
                result=desk_link._transport(a,(proc.pid,os.getuid()),args,t,origin,relay30.Pipe(rx,tx))
            worker.join(12)
            assert outcome==[(origin.rc<<8,origin.rc)] or (case=='deny' and outcome==['refused'])
            assert result==0 and proc.wait(timeout=10)==0
    finally:
        pkg.chmod(0o700)
        db.close()
    print('PASS synthetic authority30.witness/connector/Grant + fork + isolated interpreter + current + parked PID + Ed25519 + r2 + exit:',case,flush=True)
for case in ('A','C','bad-signature','isolation','bad-order'):trial(case)
