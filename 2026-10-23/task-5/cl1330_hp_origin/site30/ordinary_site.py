"""Separate post-wait collector. No PC stream, signing handle, config, original inputs or retained mount."""
import os,sys,json,contextlib,subprocess
from pathlib import Path
from dataclasses import asdict
from types import SimpleNamespace as NS
SITE=Path('/home/thsxw/cl131/cl1005_multiobj/heldout/q6_cl1330_a01')
AC=SITE/'ac2'
OUT=SITE/'outer'
if __name__=='__main__':
    sys.path[:0]=[str(OUT),str(OUT/'site'),str(AC)]
from custody30.channel import C,H,need,decode
import exchange30 as X
import authority30 as A
from q6 import Plan
from site_entry import Binding

def after(t,b,status):
    # Supervisor already reaped the actual reader via its authenticated direct launcher.
    r=b.verify(t.identity,t.plan,t.independent_run)
    need(r['run_dir']==A.FORMAL and b.ev==t.ev)
    arg=dict(pid=b.pid,birth=b.birth,identity=t.identity,run=t.independent_run,ev=t.ev,plan=asdict(t.plan),
             fields=r,branch=t.branch,status=status,fp=b.fingerprint())
    cmd=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv','--cap-drop','ALL',
         '--proc','/proc','--dev','/dev','--tmpfs','/tmp','--chdir','/tmp','--setenv','LANG','C.UTF-8']
    for p in ('/usr','/etc/ld.so.cache','/etc/localtime',str(OUT),str(AC),str(SITE/'ac2.tsv'),A.FORMAL):
        cmd+=['--ro-bind',p,p]
    for k in ('bin','lib','lib64','sbin'):cmd+=['--symlink','usr/'+k,'/'+k]
    cmd+=['--bind',t.ev,t.ev,'--','/usr/bin/python3','-IBS',str(OUT/'ordinary_site.py')]
    with open(Path(t.ev)/'check.log','xb') as log:
        proc=subprocess.run(cmd,input=C(arg),stdout=subprocess.PIPE,stderr=log,close_fds=True,cwd='/',
                            env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'})
    need(proc.returncode==0 and 0<len(proc.stdout)<8192)
    x=decode(proc.stdout)
    X.log_inputs(b,x)
    return x

def ordinary():
    os.umask(0o077)
    a=decode(sys.stdin.buffer.read(32769))
    plan=Plan(**dict(a['plan'],scopes=tuple(a['plan']['scopes'])))
    t=NS(plan=plan,identity=a['identity'],independent_run=a['run'],ev=a['ev'],manifest=(SITE/'ac2.tsv').read_bytes(),bundle=A.BUNDLE)
    need(H(t.manifest)==t.bundle and plan.leaf==A.LEAF and a['fields']['run_dir']==A.FORMAL)
    b=Binding(t.identity,t.independent_run,a['pid'],a['birth'],t.ev,C(a['fields']),t.bundle,a['branch'],H(C(asdict(plan))))
    need(b.fingerprint()==a['fp'])
    def isolated(p):
        need(p==plan)
        mounts={row.split()[4]:row.split()[5].split(',') for row in Path('/proc/self/mountinfo').read_text().splitlines()}
        allowed={str(OUT),str(AC),str(SITE/'ac2.tsv'),A.FORMAL,t.ev}
        need({k for k in mounts if k.startswith(('/home/','/mnt/'))}==allowed)
        return all('ro' in mounts[k] for k in allowed-{t.ev}) and 'rw' in mounts[t.ev]
    def exited(pid,tick,fp,st):
        return (pid,tick,fp,st)==(a['pid'],a['birth'],a['fp'],a['status'])
    with contextlib.redirect_stdout(sys.stderr):
        result=X.collect(t,b,a['status'],NS(isolated=isolated),exited,AC)
    sys.stdout.buffer.write(C(result))

if __name__=='__main__':ordinary()
