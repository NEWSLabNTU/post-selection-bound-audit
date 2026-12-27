set -eu
umask 077
/usr/bin/python3 -IBS - 20261008 first <<'WFCODE'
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
phase=sys.argv[2]
need(phase in ('first','close'))
done=O/(entry.stem(a)+'.done.json')
target=entry.view(a,'first') if phase=='first' else done
if entry.absent(target):
    need(entry.absent(done))
    print('WF241 WAIT')
    sys.exit(0)
keys=('first','public') if phase=='first' else ('intent','child','terminal','consume','admin','done','room')
raw={k:entry.read(done if k=='done' else entry.view(a,k),limit=65536) for k in keys}
r=entry.decode(raw['first' if phase=='first' else 'done'])
need(r['attempt']==a and r['seed']==seed)
for k,b in raw.items():
    if k not in ('first','room','done'):need(r[k+'_sha']==sha(b))
for k,b in raw.items():
    sys.stdout.buffer.write(('WF241 %s %d %s\n'%(k,len(b),sha(b))).encode()+b)
sys.stdout.buffer.write(b'WF241 END\n')
WFCODE
