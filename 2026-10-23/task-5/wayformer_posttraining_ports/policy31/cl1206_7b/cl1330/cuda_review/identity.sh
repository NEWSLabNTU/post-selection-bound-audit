set -eu
umask 077
/usr/bin/python3 -IBS -  <<'WFCODE'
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
exec(compile(source(R/'entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'),'entry.py','exec'),vars(entry))
need(sys.executable=='/usr/bin/python3' and P(sys.executable).resolve(strict=True)==P('/usr/bin/python3.10'))
parent=sha(P(sys.executable).resolve().read_bytes())
need(parent=='badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9')
sign=source(B/'sign.json',entry.SIGN)
s=json.loads(sign)
exe,ver,h=s['python']
need(P(exe).resolve(strict=True)==P(exe+'3.10') and sha(P(exe).resolve().read_bytes())==h)
probe="""import sys,hashlib,json,importlib.metadata as md
from pathlib import Path as P
pkgs=[]
for d in sorted(md.distributions(path=[str(P(sys.executable).parent.parent/'lib/python3.10/site-packages')]),key=lambda x:str(x._path)):
    if not d._path.resolve().is_relative_to(P(sys.executable).parent.parent):raise ValueError('location')
    r=d._path/'RECORD'
    pkgs.append([d.metadata['Name'],d.version,hashlib.sha256(r.read_bytes()).hexdigest() if r.is_file() else None])
print(json.dumps([sys.executable,sys.version,pkgs]))"""
v=entry.subprocess.check_output([exe,'-IBS','-c',probe],timeout=30,env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','CUDA_VISIBLE_DEVICES':''})
need(json.loads(v)==[exe,ver,s['packages']] and len(s['packages'])==166)
src=source(B/'launch241.py',s['launcher'])
sh=source(B/'code/launch/blindfit_launch.sh',s['shell'])
print('WF241 PARENT',sys.executable,os.getpid(),parent,'NUMERIC',exe,h,'PACKAGES',len(s['packages']),'LAUNCHER',sha(src),'SHELL',sha(sh))
WFCODE
