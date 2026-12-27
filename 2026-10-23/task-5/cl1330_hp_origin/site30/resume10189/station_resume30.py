"""241 authenticated parent only. No service, key loading, issuer, shell or automatic retry."""
import os,sys,stat,socket,json,subprocess
from pathlib import Path
from types import SimpleNamespace as NS
from custody30.channel import H,C,birth,need,pair
from custody30 import BUNDLE,RECEIVER,public
from site_entry import QUOTA,argv_for
from q6 import deadline
from relay30 import messages,Pipe
import desk_link

W=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
SITE=W/'q6_cl1330_a01'
AC=SITE/'ac2'
ENV=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
PY=ENV/'bin/python'
VENV=SITE/'reader_resume30'
PKG=VENV/'lib/python3.10/site-packages/custody30'
AUTHORITY='ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55'
ORIGINAL='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010'
def protected(path):
    need(not path.is_symlink() and not os.access(path,os.W_OK))
def project(raw,manifest,branch):
    # Pass the already approved local configuration bytes. The raw input stays on 241.
    import config30
    need(H(manifest)==BUNDLE and H(raw)==ORIGINAL)
    pins={n:h for h,n in (row.split('\t') for row in manifest.decode().splitlines())}
    return C(config30.rebind(raw,pins,branch))
def anchor(owner,counter):
    a,b=owner.public_bytes_raw(),counter.public_bytes_raw()
    need(a!=b and len(a)==len(b)==32)
    return C(dict(receiver=RECEIVER,bundle=BUNDLE,pid=os.getpid(),birth=birth(os.getpid()),
                  uid=os.getuid(),owner=a.hex(),counter=b.hex()))
def inspect_site(t,pins,owner,counter):
    import authority30 as A
    need(H(Path(A.__file__).read_bytes())==AUTHORITY)
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241')
    need(t.original_sha==H(t.original_config)==ORIGINAL)
    m=A.approval((SITE/'OWNER.txt').read_bytes(),(SITE/'REQUEST.txt').read_bytes(),t.before,t.manifest)
    cfg=project(t.original_config,t.manifest,t.branch)
    A.opening(t,m,H(cfg))
    need(t.run_fields['config']==str(SITE/'label_ac.json'))
    for name,raw in (('label_ac.json',cfg),('RELEASE',A.release_bytes(H(cfg))),('RELEASE.start_line',t.start.encode())):
        p=SITE/name
        protected(p)
        need(p.read_bytes()==raw)
    for p in (SITE,AC,VENV,VENV/'bin',VENV/'lib',VENV/'lib/python3.10',PKG.parent,PKG,PKG/'peer.json',VENV/'pyvenv.cfg'):
        protected(p)
    need((PKG/'peer.json').read_bytes()==anchor(owner,counter))
    need((VENV/'bin/python').samefile(PY))
    need((VENV/'pyvenv.cfg').read_text().splitlines()==['home = '+str(ENV/'bin'),'include-system-site-packages = true'])
    need(set(pins)=={'__init__.py','base.py','channel.py','verify.py','local30.py'})
    for folder,items in ((PKG,pins),(AC,m)):
        allowed=set(items)|({'peer.json'} if folder==PKG else set())
        need({p.name for p in folder.iterdir()}==allowed)
        for name,h in items.items():
            p=folder/name
            protected(p)
            need(H(p.read_bytes())==h)
    need({p.name for p in PKG.parent.iterdir()}=={'custody30'})
    return H(cfg)

class Authority:
    def __init__(self,t,proof):
        self.t,self.p=t,proof
        self.owner,self.counter=proof.public_keys()
        self.used=False
    def authenticate_order(self,t):
        need(t is self.t and not self.used)
        self.used=True
        return self.p.current_order(t)
    def admit_original_slot(self,*request):
        return self.p.desktop_admission(*request)
    def observe_parked(self,b,cmd):
        t=self.t
        need(b.verify(t.identity,t.plan,t.independent_run)==t.run_fields)
        need(birth(b.pid)==b.birth and b.pid>1 and b.bundle==BUNDLE)
        p=Path('/proc')/str(b.pid)
        need((p/'exe').samefile(PY) and (p/'cwd').samefile(AC))
        need((p/'cmdline').read_bytes()==b'\0'.join(map(os.fsencode,cmd))+b'\0')
        need(self.p.observe_before_release(b,cmd) is True)
        self.b=b
        policy=self.p.bound_policy(b)
        need(policy.attest_isolated_namespace(t.plan) is True)
        today,accepted=policy.taipei_today_and_acceptance()
        expiry=deadline(accepted)
        need(today<expiry)
        def confirmed(quota,binding):
            now,accepted=policy.taipei_today_and_acceptance()
            return (binding==b and quota==QUOTA and now<deadline(accepted)==expiry and self.p.current_order(t) is True)
        g=NS(binding=b,plan=t.plan,signatures=t.signatures,expiry=expiry.isoformat(),owner_key=self.owner,
            counter_key=self.counter,verify_authority_and_clock=confirmed,
            attest_peer=lambda peer,x:x==b and peer==(b.pid,1000090) and birth(b.pid)==b.birth)
        need(len(t.signatures)==2)
        for sig,m in zip(t.signatures,messages(g)):need(self.owner.verify(sig,m) is None)
        return g,policy
    def exit_observed(self,pid,status,rc):
        need(pid==self.b.pid and os.waitstatus_to_exitcode(status)==rc)
        try:need(birth(pid)!=self.b.birth)
        except FileNotFoundError:pass
        self.status=status
        return self.p.record_original_exit(self.b,status,rc)
    def post_check_in_ordinary_domain(self,b,status):
        need(b==self.b and status==self.status)
        return self.p.separate_collection(b,status)

def once(t,proof,pins,rx,tx):
    # Private site and peer projection must already be staged for this independent parent.
    auth=Authority(t,proof)
    projected=inspect_site(t,pins,auth.owner,auth.counter)
    need(proof.authorize_single_launch(t,projected) is True)
    argv=['python','-I','-B','site_bootstrap.py','reader']+argv_for(t.run_fields)
    env=proof.original_environment()
    need(all(env[k]=='4' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')))
    need(not any(k in env for k in ('LD_PRELOAD','PYTHONPATH','PYTHONHOME','LD_AUDIT')))
    need(proof.check_capacity_and_exclusion(t) is True)
    a,z=pair()
    with a,z,proof.private_console(t) as log:
        with subprocess.Popen(argv,executable=str(VENV/'bin/python'),cwd=AC,env=env,close_fds=True,
                              stdin=z,stdout=log,stderr=log) as proc:
            z.close()
            try:
                rc=desk_link.serve(a,proc.pid,t,auth,Pipe(rx,tx))
            finally:
                a.close()
            exitcode=proc.wait()
            need(type(rc) is int and rc==exitcode)
            return rc
