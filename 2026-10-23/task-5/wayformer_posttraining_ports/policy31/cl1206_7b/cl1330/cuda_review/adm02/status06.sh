set -eu
umask 077
/usr/bin/python3 -IBS - 20261006 <<'WFCODE'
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
ticket=entry.read(R/(entry.stem(a)+'.ticket.json'))
t=entry.decode(ticket)
r=entry.decode(entry.read(O/(entry.stem(a)+'.armed.json')))
need(t['attempt']==r['attempt']==a and r['ticket_sha']==sha(ticket) and t['seed']==r['seed']==seed)
p=entry.view(a,'child')
if entry.absent(p):
    need(entry.absent(O/(entry.stem(a)+'.done.json')) and time.time()<t['expires_s'])
    print('WF241 WAIT')
else:
    c=entry.decode(entry.read(p))
    need(c['state']=='SPAWNED' and c['attempt']==a and c['ticket_sha']==sha(ticket) and c['parent']==r['parent'])
    print('WF241 SPAWNED',a,c['utc_s'],c['parent'],c['pid'],c['ticket_sha'])
WFCODE
