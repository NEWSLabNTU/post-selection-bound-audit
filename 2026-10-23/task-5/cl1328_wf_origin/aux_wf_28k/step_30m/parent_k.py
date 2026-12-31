"""Single 241 batch process. No polling, restart, SSH, outbound payload or autonomous orders."""
import os,stat,sys,subprocess,time,threading,select
from pathlib import Path
import holder_k as h
from holder_k import HOME,ONCE,BATCH,PIPE,ROLES,need,encode,sha
from admission_k import registered,pipe_token
from limits_k import Batch
from fixed_k import take_fixed

def record(leaf,**fields):
    h._dir(BATCH)
    h._put(BATCH,leaf,encode(dict(fields,at=time.time_ns(),downstream_release=False)))

def run_one(role,pin,deadline,data,results):
    status='HOLD'
    try:
        h.available(role)
        h.software()
        env={k:v for k,v in os.environ.items() if k not in ('BASH_ENV','ENV','SHELLOPTS','BASHOPTS')
             and not k.startswith('BASH_FUNC_')}
        env['PATH']='/usr/bin:/bin'
        need(time.time_ns()<deadline)
        with subprocess.Popen(['/bin/bash',str(HOME/'seed_h.sh'),role,pin],stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True,env=env,cwd=HOME) as p:
            p.communicate(data)
            rc=p.returncode
            child=p.pid
        state=h.once_after_submission(role,pin)
        if rc==0 and state=='EXIT_CHAIN_OK':status=state
        record('wait-'+role+'.json',role=role,pid=child,rc=rc,state=status,order=pin)
    except BaseException:
        status='HOLD'
        try:record('hold-'+role+'.json',role=role,state=status)
        except BaseException:pass
    results[role]=status

def main():
    h.host()
    need(len(sys.argv)==1 and Path(sys.argv[0])==HOME/'batch_k.pyz')
    need(os.environ.get('TMUX') and os.environ.get('TMUX_PANE'))
    roots=h.roots()
    entry=h._admin(HOME/'orders'/'leader')
    need(set(entry)=={'role','approval','software'})
    h._binary(HOME/'batch_k.pyz',entry['software'])
    first=entry['role']
    approval,src,until=registered(first)
    need(first==src['leader'] and approval==entry['approval'] and h.roots()==roots)
    # Absolute hard stop on any preexisting batch, even if there is no worker output.
    os.mkdir(BATCH,0o700)
    token=h._dir(BATCH)
    fd=os.open(ONCE,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    buf=Batch()
    jobs=[];results={}
    fd=None
    def start(role,pin,end):
        need(h.roots()==roots and h._dir(BATCH)==token and time.time_ns()<end)
        data=buf.claim(role)
        record('accepted-'+role+'.json',role=role,order=pin)
        t=threading.Thread(target=run_one,args=(role,pin,end,data,results),daemon=False)
        t.start()
        jobs.append(t)
    try:
        os.mkfifo(PIPE,0o600)
        fd=os.open(PIPE,os.O_RDWR|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK)
        pipe=pipe_token(os.fstat(fd))
        need(pipe==pipe_token(PIPE.lstat()))
        record('claimed.json',role=first,order=approval,pid=os.getpid(),
               born=Path('/proc/self/stat').read_text().rsplit(')',1)[1].split()[19],
               binding=sha(encode(src)))
        need(h.roots()==roots and token==h._dir(BATCH) and time.time_ns()<until)
        buf.start(take_fixed)
        start(first,approval,until)
        record('ready.json',binding=sha(encode(src)),software=entry['software'],pipe=pipe,reads=1)
        # No user PC, log query, file poll or additional release read. Only a later, separate
        # local order can notify this already authorized parent during the batch lifetime.
        while len(buf.sent)<len(ROLES):
            remaining=src['deadline']-time.time_ns()
            if remaining<=0 or not select.select([fd],[],[],remaining/1e9)[0]:break
            role='0'+os.read(fd,1).decode('ascii')
            need(role in ROLES and role not in buf.sent)
            pin,same,end=registered(role)
            need(src==same and pipe==pipe_token(PIPE.lstat()))
            start(role,pin,end)
        complete=buf.sent==set(ROLES)
    except BaseException:
        complete=False
        try:record('HOLD.json',state='HOLD')
        except BaseException:pass
    finally:
        buf.close()
        if fd is not None:os.close(fd)
        for t in jobs:t.join()
    ok=complete and set(results)==set(ROLES) and all(s=='EXIT_CHAIN_OK' for s in results.values())
    record('terminal.json',status='EXIT_CHAIN_OK' if ok else 'HOLD',workers=results)
    return 0 if ok else 73
