"""One isolated test of the new desktop layer only, reusing the upstream simulation.
No login, remote calls, device, live log, decision file or production database.
"""
from pathlib import Path
import os,sys,hashlib,json
K=Path(__file__).resolve().parent
Q=K.parents[1]/'cl1330_hp_origin'
D=Q/'pc30_r2'
fixture=D/'register_synthetic.py'
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(fixture.read_bytes())=='0c07ac35852229bd9e7daaf6e2a444e11f99dbb0f9df9b04c43b01929309c1a3'
assert H((K/'supervisor30.py').read_bytes())=='2253d843b0a72cba0a1590e64ddff99afbb32e889668d2d95503d238c569d47b'
assert H((K/'dispatch_pc30.py').read_bytes())=='fa9eea4d3e76fdf16f5e19f476f7481702e833d867dd1d81c6c547cf7fc6dcd5'
sys.path[:0]=[str(K),str(Q/'site30')]
import dispatch_pc30 as pcwire
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location('policy',pcwire.LEG/'ssh_log.py')
policy=module_from_spec(spec);spec.loader.exec_module(policy)
cmd=pcwire.fixed_command()
assert not policy.DENY.search(cmd) and not policy.RM.search(cmd)
print('fixed policy',H(cmd.encode()),'no connection')
src=fixture.read_text()
def between(a,b):
    return src[src.index(a):src.index(b,src.index(a))]
program=src[:src.index('    plan=q6.Plan(ident,')]+r"""
    import supervisor30 as op,dispatch30 as srv,station30 as station
    from datetime import timedelta
    from types import SimpleNamespace
    raw=b'not real'
    manifest=R.with_suffix('.tsv').read_bytes()
    offer=dict(original_sha=A.ORIGINAL,bundle=A.BUNDLE,branch=case,config_sha=ident,release_sha=H(A.release_bytes(ident)))
    log=tmp/'fixture.md'
    log.write_bytes(before)
    f=log.open('rb')
    import fcntl
    fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
    db=sqlite3.connect(tmp/'fixture.sqlite',isolation_level='IMMEDIATE',check_same_thread=False)
    db.executescript(schema+register.SCHEMA)
    ctx=NS(manifest=manifest,before=before,log=log,owner=(K/'OWNER.txt').read_bytes(),request=(K/'REQUEST.txt').read_bytes(),
           reader=R/'ho_reader.py',tool=endtool,work=tmp/'out')
    ctx.work.mkdir()
    for n in ('OWNER.txt','REQUEST.txt'):(Path(A.SITE)/n).write_bytes((K/n).read_bytes())
    p=dict(branch=case,review_sha=H(b'synthetic review'),mount_sha=H(b'mock mount'),valid_until=(op.now()+timedelta(minutes=2)).isoformat(),
       ram_bytes=24*2**30,evo_bytes=70000000000,effective_evo=70000000001,home_bytes=1,effective_home=2,gpu_mib=8192,cpu_min=1)
    cfg=dict(schedule=p,clock_tolerance_s=10,accepted=None,boot_id=birth(os.getpid()).split(':')[0],config_sha=ident,
        release_sha=offer['release_sha'],run=H(b'disposable run'),identity=ident)
    ev=A.FORMAL+'_launch/20260101T010101'
    peer=NS(returncode=None)
    peer.poll=lambda:peer.returncode
    sup=op.Station(ctx,db,cfg,peer,NS(tool_ok=lambda:None,authorized=lambda:True))
    srv.SITE=Path(A.SITE)
    srv.A,srv.station,srv.C,srv.X,srv.q6=A,station,C,X,q6
    server,client=socket.socketpair()
    server.settimeout(18);client.settimeout(18)
    outcome=[]
    def desktop():
        with server,server.makefile('rb') as rx,server.makefile('wb') as tx:
            outcome.append(sup.serve(rx,tx))
    worker=threading.Thread(target=desktop,daemon=True)
    worker.start()
    rx,tx=client.makefile('rb'),client.makefile('wb')
    pipe=relay30.Pipe(rx,tx)
    nonce,kind,schedule=relay30.receive(rx)
    assert not any(db.execute('select * from intent30')) and log.read_bytes()==before
    assert kind=='schedule'
    relay30.write(tx,[nonce,kind,[H(C(schedule))]])
    reply=pipe.ask('ready',dict(offer=offer,ev=ev,server_time=op.now().strftime('%Y-%m-%d %H:%M:%S %z')))
    t,(k1,k2),accepted=srv.make_order(reply,offer,ev,raw,manifest,schedule)
    assert db.execute('SELECT state FROM intent30').fetchall()==[(4,)]
    assert db.execute('SELECT count(*) FROM evaluation').fetchone()==(0,)
    fields,plan,sigs,start=t.run_fields,t.plan,t.signatures,t.start
    clock=sup.clock
    (tmp/'site/RELEASE.start_line').write_text(start,encoding='utf8')
    anchor=dict(receiver=custody30.RECEIVER,bundle=custody30.BUNDLE,pid=os.getpid(),uid=os.getuid(),
        birth=birth(os.getpid()),owner=schedule['role_key'],counter=schedule['counter_key'])
    pk=pkg/'peer.json'
    pk.write_bytes(C(anchor));pk.chmod(0o400);pkg.chmod(0o500)
"""+between('    class Synth:','            server,client=socket.socketpair()').replace("run=ident,line=", "run=plan.run,line=").replace("self.b=b\n            ev", """self.b=b
            signed=dict(fields=relay30.binding_fields(b),supervisor=[os.getpid(),birth(os.getpid())],
                launcher=[proc.pid,birth(proc.pid)],mount_sha=schedule['mount_sha'],order_sha=H(C(reply['order'])))
            assert pipe.ask('parked',signed)==[b.fingerprint()]
            ev""")+r"""
            result=desk_link._transport(a,(proc.pid,os.getuid()),args,t,origin,pipe)
            assert result==0 and proc.wait(timeout=10)==0
            summary=X.submit(pipe,origin.b,origin.result)
            worker.join(18)
            assert outcome[0][0]==summary
            peer.returncode=0
            sup.finish(outcome[0])
            assert ho_reader.AccessLog(log)._entries()==([1,2],[1,2])
            print('PASS synthetic schedule/ready/parked, make_order, original start, Register receive, independent exit and original end',summary)
    finally:
        pkg.chmod(0o700)
        db.close()
        f.close()
trial('A')
"""
# The fixture used a constant PC stamp until the real PC start became part of the simulation.
runner_text=src.replace("log.begin('2026-12-20 00:00:00 +0800',","log.begin(ho_reader.AccessLog.FIRST.fullmatch(t.start).group(2),")
program=program.replace('    runner.write_text("import runpy', '    runner.write_text("import runpy') 
code=next(x for x in program.splitlines() if x.strip().startswith('runner.write_text('))
shim="__file__="+repr(str(fixture))+"\n"+runner_text
program=program.replace(code,'    runner.write_text('+repr(shim)+')')
exec(compile(program,'synthetic station','exec'),dict(__name__='__main__',__file__=str(fixture)))
