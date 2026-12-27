set -eu
umask 077
/usr/bin/python3 -IBS - 20261008 <<'WFCODE'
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
exec(compile(source(R/'entry_adm02.py','effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),'entry.py','exec'),vars(entry))
seed=int(sys.argv[1])
a=entry.attempt(seed)
entry.check_original()
os.close(entry.directory(B/'runs'))
os.close(entry.directory(O))
for s in entry.SEEDS[entry.SEEDS.index(seed):]:
    name=entry.attempt(s)
    need(entry.absent(O/(entry.stem(name)+'.armed.json')) and entry.absent(R/(entry.stem(name)+'.sock')))
    need(entry.absent(B/'runs'/str(s)) and entry.absent(O/(entry.stem(name)+'.done.json')))
    need(entry.absent(R/(entry.stem(name)+'.ticket.json')))
    need(all(entry.absent(entry.view(name,k)) for k in (*entry.PARTS,'room')))
r=entry.resource30()
row=entry.subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=index,name,memory.free','--format=csv,noheader,nounits'],timeout=15)
idx,model,free=[v.strip() for v in row.decode('ascii').split(',')]
need(idx=='0' and model=='NVIDIA GeForce RTX 5090' and free.isdecimal())
print('WF241','ADMIT',a,time.time_ns(),r['available'],r['credit'],r['net'],r['required'],int(free),'UNUSED')
WFCODE
