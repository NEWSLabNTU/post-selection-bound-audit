set -eu
umask 077
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -  <<'WFCODE'
import os,sys,socket,hashlib,stat,json,time
from pathlib import Path as P
from types import SimpleNamespace as NS
def need(v):
    if not v:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
B=P('/home/thsxw/cl788/wf1302b')
R=B/'review'
O=B.with_name('wf1302b_exit')
def source(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
os.umask(0o077)
entry=NS(__name__='wf_entry')
exec(compile(source(R/'entry.py','05ca658abaf111871e068fe0c15ed366bebc6269fdd7da8e06bf54ebb2397377'),'entry.py','exec'),vars(entry))
# Administrative loopback. No real launch, data or live ticket. Only isolated files.
S=R/'synthetic_trace'
S.mkdir(mode=0o700)
(S/'out').mkdir()
(S/'cases').mkdir()
def local(p):
    if p.is_relative_to(O):return S/'out'/p.relative_to(O)
    if p.is_relative_to(B/'runs'):return S/'cases'/p.relative_to(B/'runs')
    return p
read,directory,absent,module=entry.read,entry.directory,entry.absent,entry.module
def fixture_read(p,digest=None,limit=16777216):
    if p in virtual:
        raw=virtual[p]
        need(digest is None or sha(raw)==digest)
        return raw
    return read(p,digest,limit)
def fixture_dir(p):return directory(local(p))
entry.absent=lambda p:absent(local(p))
entry.directory=fixture_dir
entry.read=fixture_read
entry.resource30=lambda:dict(available=110*2**30,credit=0,net=16*2**30,required=16*2**30)
entry.subprocess=NS(run=lambda *a,**k:NS(stdout=b'0,NVIDIA GeForce RTX 5090,7449\n'))
virtual={R/'approval.txt':b'LOOPBACK NOT AN APPROVAL\n'}
stub="""
from pathlib import Path as P
import sys,time,os,socket
root=P(sys.argv[1])
a=sys.argv[2]
root.mkdir()
private=root/'private'
private.mkdir(mode=0o300)
with (private/('ACCESS_'+a)).open('xb') as f:
    f.write((sys.argv[3]+' DEV_READ_RESERVED '+sys.argv[4]+' '+str(time.time_ns())+'\\n').encode())
pub=root/'public'/a
pub.mkdir(parents=True)
src=root/'sample'
src.write_bytes(sys.argv[5].encode())
src.chmod(0o444)
src.rename(pub/'RECEIPT.json')
for i in range(240):
    if P(sys.argv[6]).is_file():break
    time.sleep(.05)
else:sys.exit(9)
with socket.socket(fileno=61) as s:s.sendall(b'ARCHIVE_COMPLETE')
"""
class SyntheticOS:
    def __getattr__(self,k):return getattr(os,k)
    def open(self,p,*args,**kwargs):
        if isinstance(p,P) and p==O:p=local(p)
        return os.open(p,*args,**kwargs)
    def posix_spawn(self,path,argv,env,**kwargs):
        need(path=='/bin/bash' and argv==[path,str(B/'code/launch/blindfit_launch.sh'),str(seed),sha(sign),sha(read(B/'authority'/('%d.owner.json'%seed)))])
        b=json.loads(read(B/('%d.json'%seed)))
        receipt=site.mods.receipt
        raw=receipt.build(a,seed,'SUCCESS',entry.MAN,t['binding'],
            tuple(b['inputs'][k+'_sha256'] for k in receipt.INPUT_KEYS),b['labels']['h5_sha256'],
            tuple(map(tuple,b['expected_fold_counts'])),0,0,1,sha(b'SYNTHETIC'),int(time.time()))
        cmd=['/usr/bin/python3','-IBS','-c',stub,str(S/'cases'/str(seed)),a,t['binding'],str(seed),
             raw.decode(),str(S/'out'/(a+'.first.json'))]
        return os.posix_spawn(cmd[0],cmd,env,**kwargs)
entry.os=SyntheticOS()
def module_for_test(n,raw):
    m=module(n,raw)
    if n=='outer':m.os=entry.os
    return m
entry.module=module_for_test
sign=read(B/'sign.json',entry.SIGN)
prior=[]
for seed in entry.SEEDS:
    a=entry.attempt(seed)
    t=dict(seed=seed,attempt=a,pc_session='SYNTHETIC_PC',executor='SYNTHETIC_EXECUTOR',
           prelog_sha=sha(a.encode()),order_sha=sha(read(R/'decision.txt')),approval_sha=sha(virtual[R/'approval.txt']),
           args_sha=sha(read(R/'arguments.tsv')),outer_sha=sha(read(R/'outer.py')),manifest=entry.MAN,
           binding=sha(read(B/('%d.json'%seed))),issued_s=int(time.time()),expires_s=int(time.time())+120,
           watcher_armed=True,exclusive_access_verified=True,clear=True,prior=prior[:])
    v=entry.enc(t)
    virtual[R/(a+'.ticket.json')]=v
    site=entry.Site(seed,sha(v))
    import traceback
    trusted=site.mods.caller241.call_one
    def traced(*args):
        try:return trusted(*args)
        except Exception as exc:
            print('SYNTH_TRACE',type(exc).__name__,[(P(w.filename).name,w.lineno,w.name) for w in traceback.extract_tb(exc.__traceback__)],flush=True)
            raise
    site.mods.caller241.call_one=traced
    status=site.run()
    done=entry.decode(read(O/(a+'.done.json')))
    print('SYNTH',seed,'observed',status,'expected PENDING',flush=True)
    need(status==done['status']=='PENDING')
    admin=entry.decode(read(entry.view(a,'admin')))
    first=entry.decode(read(entry.view(a,'first')))
    term=entry.decode(read(entry.view(a,'terminal')))
    need(admin['status']=='MATCHED' and first['public_sha']==done['public_sha'] and term['archive_declaration']=='DECLARED')
    need(not site.no_unresolved_or_prior_attempt(dict(attempt=a)))
    prior.append(dict(seed=seed,digest=sha(entry.enc(done)),previous=prior[-1]['digest'] if prior else None,
                 **{k:done[k] for k in ('public_sha','terminal_sha','admin_sha')}))
    print('SYNTH_CHAIN',seed,'admin=MATCHED first-before-fd61=YES duplicate-clear=FALSE',flush=True)
print('SYNTHETIC_ONLY PASS')
WFCODE
