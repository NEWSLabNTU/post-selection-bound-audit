"""One public C verification. Only after the coordinator's exact independent PASS.
No table, formal mode, saved stream, remote file or alternative destination."""
import sys,os,subprocess,shlex,hashlib,json,time,threading,secrets
from pathlib import Path

D=Path(__file__).resolve().parent
T=D.parents[2]
def require(x):
    if not x:raise ValueError('HOLD')
def sha(x):return hashlib.sha256(x).hexdigest()
def valid(x):return len(x)==64 and bytes.fromhex(x).hex()==x
def setup():
    _,release,review,report=sys.argv
    require(valid(release) and valid(review))
    report_path=Path(report).resolve(strict=True)
    require(report_path.is_relative_to(T) and sha(report_path.read_bytes())==review)
    manifest=(D/'pins.txt').read_bytes()
    require(sha(manifest)==release)
    for line in manifest.decode().splitlines():
        digest,path=line.split('  ',1)
        require(valid(digest) and sha((T/path).read_bytes())==digest)
    H=D.parent.parent/'cl1313_dense'
    W=T/'cl1313_wf_a_pc_r2_final'
    sys.path[:0]=[str(W),str(H),str(T/'cl820_labdrive_loader/exec'),str(T/'cl131_post_seed2_tools/phase_b')]
    import pipes_pc as wf,transport,ssh_log,relay
    for mod,location in ((wf,W),(transport,T/'cl820_labdrive_loader/exec'),
                         (ssh_log,T/'cl131_post_seed2_tools/phase_b'),(relay,H)):
        require(Path(mod.__file__).resolve()==location/(mod.__name__+'.py'))
    require(wf.SSH==transport.SYSTEM_SSH and sha(wf.SSH.read_bytes())==wf.EXE)
    require(wf.IPS[1]=='10.4.42.241' and wf.IPS[1] in ssh_log.HOSTS)
    code=b'\n'.join(p.read_bytes() for p in (H/'sealed.py',H/'relay.py',D/'endpoint.py'))
    compile(code,'C18','exec')
    pair=secrets.token_hex(32)
    loader=('import sys,hashlib;b=sys.stdin.buffer.read(%d);'
            'assert hashlib.sha256(b).hexdigest()==%r;exec(compile(b,"C18","exec"))')%(len(code),sha(code))
    def args(host):return ['/usr/bin/python3','-IB','-c',loader,host,pair]
    cmds=[transport.ssh('118',args('118')),
          wf.cmd('receive',shlex.join(transport.SAFE_ENV+args('241')))]
    for c,ip in zip(cmds,('10.2.15.118','10.4.42.241')):
        require(c[-2]=='thsxw@'+ip)
        for t in (code.decode(),c[-1]):
            require(not ssh_log.DENY.search(t) and not ssh_log.RM.findall(t))
    return relay,code,pair,cmds,release,review

def main():
    path=D/'public_once.jsonl'
    require(not path.exists())
    relay,code,pair,cmds,release,review=setup()
    spec=dict(profile='DenseTNT-C18-public-pc-memory',pair=pair,seed=0,limits=[4096,4096],seconds=60)
    hosts=['newslab-118-server','newslab-server-241']
    roles=['B2-private-link','table-consumer']
    with path.open('xb',buffering=0) as log:
        def note(event,**fields):
            raw=relay.canon(dict(event=event,at_ns=time.time_ns(),**fields))+b'\n'
            require(log.write(raw)==len(raw))
            os.fsync(log.fileno())
        note('spent',pair=pair,release=release,review=review,program=sha(code),
             commands=[sha(relay.canon(c)) for c in cmds],direct=False)
        jobs=[]
        pipes=[]
        expired=threading.Event()
        def limit():
            expired.set()
            for job in list(jobs):
                if job.poll() is None:
                    try:job.terminate() # Only our own transient Windows SSH children.
                    except OSError:pass
        timer=threading.Timer(90,limit)
        timer.daemon=True
        timer.start()
        end=time.time()+85
        ok=False
        try:
            for i,cmd in enumerate(cmds):
                require(not expired.is_set() and time.time()<end)
                job=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE,close_fds=True)
                jobs.append(job)
                note('start',host=hosts[i],pid=job.pid)
                io=relay.Stream(job.stdout,job.stdin,end)
                pipes.append(io)
                io.put(code)
            public=[]
            identities=[]
            for i,io in enumerate(pipes):
                m=io.receive(8192,end)
                who,pub=m['identity'],m['public']
                pid=who['pid']
                require(type(pid) is int and pid>0)
                expect=dict(host=hosts[i],role=roles[i],uid=1000090,user='thsxw',direct=False,pid=pid)
                require(relay.canon(who)==relay.canon(expect))
                keys=pub['keys']
                require(len(keys)==128 and bytes.fromhex(keys).hex()==keys)
                require(relay.canon(pub)==relay.canon(dict(keys=keys,spec=spec,source=i==0)))
                public.append(pub)
                identities.append(who)
                note('public',identity=who,offer=pub)
            channel=sha(relay.canon(public))
            for io,pub in zip(pipes,reversed(public)):io.send(pub,8192,end)
            digests=relay.relay(*pipes,spec['limits'],end)
            for job in jobs:job.stdin.close()
            msg=b'DenseTNT CL1318 C public check only\n'
            for i,io in enumerate(pipes):
                got=io.receive(8192,end)
                expect=dict(identity=identities[i],channel=channel,ciphertext=digests,size=len(msg),
                    payload=sha(msg),ack=sha(b'ack '+sha(msg).encode()),authenticated_eof=True,stdin_eof=True)
                note('close_digest',host=hosts[i],actual=sha(relay.canon(got)),expected=sha(relay.canon(expect)))
                require(relay.canon(got)==relay.canon(expect) and jobs[i].stdout.read(1)==b'')
                note('closed',receipt=expect,stdout_eof=True)
            ok=True
        finally:
            clean=len(jobs)==2
            for job in jobs:
                try:job.stdin.close()
                except OSError:clean=False
            for i,job in enumerate(jobs):
                try:
                    rc=job.wait(timeout=max(1,end-time.time()+10))
                    err=job.stderr.read()
                    note('exit',host=hosts[i],rc=rc,stderr_bytes=len(err),stderr_sha=sha(err))
                    clean=clean and rc==0 and not err
                except subprocess.TimeoutExpired:
                    clean=False
                    note('exit_unknown',host=hosts[i])
            timer.cancel()
            ok=ok and clean and not expired.is_set() and time.time()<end
            if not ok:note('HOLD',deadline=expired.is_set())
        require(ok)
        note('PUBLIC_ONLY_MATCH',channel=channel)
if __name__=='__main__':main()
