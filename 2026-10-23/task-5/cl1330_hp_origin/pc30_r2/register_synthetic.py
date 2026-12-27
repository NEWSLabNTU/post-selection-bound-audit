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
            U=extract('ho_common.py',('Refused','need','now','sha_bytes','plain','append_line','put','put_json'),
                dict(os=os,time=time,math=math,json=json,hashlib=__import__('hashlib'),np=NS(ndarray=(),generic=())))
            funcs=extract('ho_label.py',('registered_reader','prepared_log'),dict(U=U,os=os,json=json))
            f=t.run_fields
            root=Path(f['run_root'])
            run=NS(site=NS(identity=t.identity,binding=b),registration_attempted=False,accounting=account,session=session,
                a=NS(mode='real',release=f['release'],shared_line=f['shared_log_start_line_sha256'],config_sha=f['config_sha256']),
                server_log=f['run_dir']+'/ACCESS_LOG_HO7B_MULTI.jsonl',root=str(root),opened=False,reserved=False,
                at=lambda stage:U.append_line(root/'run/EVENTS.jsonl',dict(event='stage',stage=stage,time=U.now())))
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
            results={'WRITE_RECEIPT.json':H(C(receipt))}
            for label in ('RESULTS_MAIN.json','RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json'):
                dummy=C({'fixture':label})
                U.put(root/label,dummy)
                results[label]=H(dummy)
                if label=='RESULTS_MAIN.json':
                    U.put_json(root/'MAIN_SEAL.json',results)
                    results['MAIN_SEAL.json']=H((root/'MAIN_SEAL.json').read_bytes())
            run.at('finish')
            # Only invented administrative counters. Never a real scan or a scientific result.
            final=dict(label_openings=1,binding_sha256=b.fingerprint(),exit_code=0,outcome='complete',
                child_failures=0,timing=dict(forwards=3,seconds=1.0),seconds=3.0,windows_read=4817,
                time=U.now(),retention_write_sha256=receipt['write_sha256'],main_sealed=True,results=results)
            U.put_json(root/'run/DONE.json',final)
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
assert H((K/'pc_register30.py').read_bytes())=='0c4ee3fb91141a4b03de9aa71473663b4052a0f413c06195298e55fc3e235901'
import pc_register30 as register, exchange30 as X,ho_reader
endtool=D.parents[1]/'cl1005_multi_object_autobot_dev/heldout_port/code/launch/ho_access_log.py'
assert H(endtool.read_bytes())=='3d70a151270ed7031670d45c8c094c9d06b8b4d68839340826ab5df83b3fa57d'
os.umask(0o077)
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
    when='2026-01-01 01:01:01 +0800'
    d=H(b'invented')
    before=(ho_reader.AccessLog.HEAD+f'\n- 第 1 条前半 | PC 时刻 {when} | 241 时刻 {when} | 放行单 {d} | 读取器 {d} | 封存清单 {d} | 目的 {ho_reader.PURPOSE_FIRST}\n- 第 1 条后半 | 读取窗数 100000 | 退出码 0 | 241 时刻 {when}\n').encode()
    assert len(before)==497,len(before)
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
    log=tmp/'fixture.md'
    log.write_bytes(pc.after)
    db=sqlite3.connect(tmp/'fixture.sqlite',isolation_level='IMMEDIATE',check_same_thread=False)
    db.executescript(schema+register.SCHEMA)
    clock=lambda:(date(2026,12,20),None)
    class Supervisor:
        def verify_order_before_issue(self,raw):
            return raw==C(order) and log.read_bytes()==pc.after
        def owns_channel(self,rx,tx):
            return self.rx is rx and self.tx is tx and rx.fileno()==tx.fileno()==server.fileno()
        def attested(self,b):
            return b==origin.b and birth(b.pid)==b.birth and Path('/proc/%d/stat'%b.pid).read_text().rsplit(')',1)[1].split()[1]==str(proc.pid)
        def isolated(self,b):
            # Temporary fixture only. No live namespace attestation in this test.
            return self.attested(b) and b.fields()['run_root']==str(root) and t.plan.leaf==str(tmp/'toy')
        def verify_collection(self,b,status,x):
            return (b==origin.b and proc.returncode==origin.rc==0 and x==origin.result and
                    X.verify_collection(db,b,status,x))
    sup=Supervisor()
    reg=register.Register(db,pc,log=log,approved=C(order),approval_sha=H(C(order)),clock=clock,supervisor=sup)
    check_offer=dict(original_sha=A.ORIGINAL,bundle=A.BUNDLE,branch=case,config_sha=ident,release_sha=plan.release)
    assert X.verify_offer(check_offer,case)==ident
    pc.signatures=A.witness(pc,owner=owner,request=request,expected=order,registry=reg,key=reg.signing_handle(own),
                           public=k1,counter=k2,expiry='2027-06-30')
    assert db.execute('select state,sig0,sig1 from intent30').fetchall()==[(4,*pc.signatures)]
    assert db.execute('select count(*) from evaluation').fetchone()==(0,)
    sigs=t.signatures=list(pc.signatures)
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
            def exited(pid,tick,fp,st):
                return (pid,tick,fp,st)==(b.pid,b.birth,b.fingerprint(),status) and not Path('/proc/%d'%pid).exists()
            self.result=X.collect(t,b,status,NS(isolated=lambda p:p==plan),exited,R)
            return 0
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
                with server,server.makefile('rb') as rx,server.makefile('wb') as tx:
                    sup.rx,sup.tx=rx,tx
                    outcome.append(reg.receive(rx,tx,keys=(k1,k2,ctr.sign),expiry='2027-06-30',pins=pins,config_sha=ident))
                    assert isinstance(reg.g,A.Grant)
                    outcome.append(X.receipt(reg,rx,tx))
            worker=threading.Thread(target=desktop,daemon=True)
            worker.start()
            with client,client.makefile('rb') as rx,client.makefile('wb') as tx:
                pipe=relay30.Pipe(rx,tx)
                result=desk_link._transport(a,(proc.pid,os.getuid()),args,t,origin,pipe)
                assert result==0 and proc.wait(timeout=10)==0
                for bad in (dict(origin.result,extra=0),dict(origin.result,final='0'*64),dict(origin.result,main_seal='0'*64)):
                    try:X.log_inputs(origin.b,bad)
                    except RuntimeError:pass
                    else:raise AssertionError('bad projection accepted')
                summary=X.submit(pipe,origin.b,origin.result)
            worker.join(12)
            assert outcome[0]==(0,0) and len(outcome)==2 and outcome[1][0]==summary
            assert db.execute('select count(*) from events30').fetchone()==(8,)
            assert db.execute('select count(*) from external30').fetchone()==(4,)
            assert db.execute('select sequence from counted order by sequence').fetchall()==[(1,),(2,)]
            post,final=outcome[1][1:]
            p=tmp/'fixture.post'
            f=tmp/'fixture.done'
            p.write_bytes(post)
            f.write_bytes(final)
            assert post==(Path(t.ev)/'POST_EXIT.json').read_bytes() and final==(root/'run/DONE.json').read_bytes()
            call=subprocess.run([sys.executable,'-IB',str(endtool),'end',str(R/'ho_reader.py'),str(log),
                H(start.encode()),str(tmp/'fixture.record'),str(p),str(f)],capture_output=True,timeout=8)
            assert call.returncode==0,call.stdout+call.stderr
            assert ho_reader.AccessLog(log)._entries()==([1,2],[1,2]) and log.read_bytes().startswith(pc.after)
    finally:
        pkg.chmod(0o700)
        db.close()
    print('PASS synthetic',case,'Register: witness state 4 before evaluation, 8 frames, 6 events, 4 external, counts 1/2, ordinary post/check, corrupt close x3 rejected, byte-exact reconstructed administrative inputs and original fixture log end',flush=True)
for case in 'AC':trial(case)
