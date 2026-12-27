"""241 only. custody30 is the independently provisioned local client, never a CLI argument.
The client contains no signer, journal connection, collection credentials or retention reader.
"""
import os,sys,json,hashlib,re,socket
from pathlib import Path
from dataclasses import asdict
from types import SimpleNamespace

D=Path(__file__).resolve().parent
RUN='/home/thsxw/cl131/cl1005_multiobj/heldout/formal'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ORDER='9fd7d17678a48398ce02ac1a0e49df69750b2e44afe9da3e0d4733f9db2d5c6d'
def need(x):
    if not x:raise RuntimeError('Q6 admission held')
def sha(b):return hashlib.sha256(b).hexdigest()
def manifest(raw,pin):
    need(sha(raw)==pin)
    pairs=[line.split('\t') for line in raw.decode().splitlines()]
    pins={n:h for h,n in pairs}
    need(len(pairs)==len(pins) and 'site_bootstrap.py' in pins)
    for n,h in pins.items():
        p=D/n
        need(n==p.name and not p.is_symlink() and sha(p.read_bytes())==h)
    need({p.name for p in D.iterdir() if p.suffix in ('.py','.sh','.json')}==set(pins))
    return pins

def desktop(before,after,start,r,pins):
    from ho_reader import AccessLog as L,PURPOSE_FIRST,PURPOSE_HELDOUT
    from config30 import PRE
    rows=before.decode('utf-8-sig').splitlines()
    need(before.endswith(b"\n") and after.endswith(b"\n"))
    need(len(rows)==3 and rows[0]==L.HEAD and rows[1].endswith('目的 '+PURPOSE_FIRST))
    a,b=L.FIRST.fullmatch(rows[1]),L.SECOND.fullmatch(rows[2])
    need(a and b and a[1]==b[1]=='1' )
    need(after.startswith(before) and after.decode('utf-8-sig').splitlines()==rows+[start])
    m=L.FIRST.fullmatch(start)
    need(m and m[1]=='2' and start.endswith('目的 '+PURPOSE_HELDOUT))
    need(m.groups()[3:6]==(r['release_sha256'],pins['ho_reader.py'],PRE))
    need(sha(start.encode())==r['shared_log_start_line_sha256'])

def birth(pid):
    return Path('/proc/sys/kernel/random/boot_id').read_text().strip()+':'+Path('/proc/%d/stat'%pid).read_text().rsplit(')',1)[1].split()[19]

def process(pid,cmd):
    p=Path('/proc/%d'%pid)
    need((p/'exe').samefile(PY) and (p/'cmdline').read_bytes()==b'\0'.join(map(os.fsencode,cmd))+b'\0')
    need(p.stat().st_uid==1000090 and (p/'cwd').samefile(D))
    return birth(pid)

def binding(t,pid,tick):
    import site_entry as S
    b=S.Binding(t.identity,t.plan.run,pid,tick,t.ev,S.canonical(t.run_fields),
        t.bundle,t.branch,sha(S.canonical(asdict(t.plan))))
    b.verify(t.identity,t.plan,t.independent_run)
    need(t.plan.order==ORDER and t.run_fields['run_dir']==RUN)
    return b

def launch(client,argv):
    # authenticate the original external order, not data supplied by the process being checked
    t=client.authorized_order()
    pins=manifest(t.manifest,t.bundle)
    sys.path.insert(0,str(D))
    import site_entry as S,config30
    r=t.run_fields
    cmd=['python','-I','-B','site_bootstrap.py','reader']+S.argv_for(r)
    need(argv==cmd[4:] and t.branch in ('A','C') and r['mode']=='real')
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    process(os.getpid(),cmd)
    need(r['parent_sha256']==pins['ho_label.py'] and r['evidence_program_sha256']==pins['ho_evidence.py'])
    need(r['run_dir']==RUN and r['run_root']==RUN+'/root')
    cfg=Path(r['config']).read_bytes()
    need(sha(cfg)==r['config_sha256'] and sha(t.original_config)==config30.ORIGINAL)
    need(sha(Path(r['release']).read_bytes())==r['release_sha256'])
    desktop(t.before,t.after,t.start,r,pins)
    need(Path(r['release']+'.start_line').read_bytes().rstrip(b'\n')==t.start.encode())
    need(not any(os.path.lexists(RUN+'/'+n) for n in ('root','ACCESS_LOG_HO7B_MULTI.jsonl')))
    need(len(os.listdir('/proc/self/task'))==1)
    need(client.claim_unused_once(S.QUOTA,t) is True)
    need(len(os.listdir('/proc/self/task'))==1)
    left,right=socket.socketpair()
    pid=os.fork()
    if not pid:
        left.close()
        rc=80
        try:
            b=binding(t,os.getpid(),birth(os.getpid()))
            need(right.makefile('rb').readline(66)==b.fingerprint().encode()+b'\n')
            right.close()
            need(cfg==S.canonical(config30.rebind(t.original_config,pins,t.branch)))
            from wire30 import Remote
            from accounting_service import Accounting
            from q6 import Posix
            runtime=client.reader_for(b)
            need(runtime.binding==b and runtime.caller_run==t.independent_run)
            runtime.site=SimpleNamespace(binding=b,identity=t.identity,plan=t.plan,disclosure=t.branch,
                owner_key=runtime.owner_key,counter_key=runtime.counter_key,policy=runtime.policy,
                signatures=t.signatures,storage=Posix(),index_rows=runtime.index_rows,
                tokens=runtime.tokens,stats=runtime.stats,
                accounting=Accounting(b,runtime.counter_key,Remote(b,runtime.exchange)))
            rc=S.enter_reader(runtime,argv[1:])
            sys.stdout.flush()
        finally:os._exit(rc if type(rc) is int and 0<=rc<=255 else 80)
    right.close()
    try:
        b=binding(t,pid,process(pid,cmd))
        need(client.observe_and_bind(b,cmd) is True and process(pid,cmd)==b.birth)
        left.sendall(b.fingerprint().encode()+b'\n')
    finally:
        left.close()
        _,status=os.waitpid(pid,0)
        client.record_exit(pid,status,os.waitstatus_to_exitcode(status))
    result=client.collect_separately(b,status)
    need(type(result) is int)
    return result

if __name__=='__main__':
    need(sys.flags.isolated and sys.dont_write_bytecode)
    import custody30  # independent installed site client in the pinned isolated interpreter
    sys.exit(launch(custody30.current(),sys.argv[1:]))
