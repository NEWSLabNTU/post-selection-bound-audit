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
S=R/'synthetic'/'out'
for k in ('done','admin','first','intent','consume','room','terminal','child'):
    p=S/('wf20261006_a01'+('.json' if k=='terminal' else '.'+k+'.json'))
    try:raw=entry.read(p)
    except FileNotFoundError:print(k,'absent');continue
    r=json.loads(raw)
    print(k,sha(raw),{k:v for k,v in r.items() if k in ('status','state','archive_declaration','wait_status','exit_code','pid','event')})
WFCODE
