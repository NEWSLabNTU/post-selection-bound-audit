"""Local administrative receipt, only the completed CARD27 call, no replay."""
from pathlib import Path
import re, json, hashlib, datetime
o=Path(__file__).resolve().parent
root=o.parents[3]
d=root/'cl131_post_seed2_tools/phase_b/ssh_log/12752_10.4.42.243'
r=o/'records'
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def sha(b):return hashlib.sha256(b).hexdigest()
m=json.loads((d/'meta.json').read_bytes())
check('number',m['n'],12752)
check('host',m['host'],'10.4.42.243')
check('remote exit',m['rc'],0)
check('wrapper exit',(r/'wrapper27.txt').read_text().split()[:3],['wrapper','exit','0'])
start,end=[datetime.datetime.fromisoformat(m[k]) for k in ['start','end']]
print('start',start.isoformat(),'end',end.isoformat())
check('bounded foreground',0<=(end-start).total_seconds()<=60,True)
req=(o/'CARD27_243.request.txt').read_bytes()
saved=(d/'request.txt').read_bytes()
print('script bytes',len(req),'saved request bytes',len(saved),'saved request raw SHA',sha(saved))
check('input sha',sha(req),'e65a6b410b1440cb96a8c3ccf15588754633a4ea12c707e405e96b036e30419a')
check('wrapper request sha',m['request_sha256'],sha(req))
check('Windows write_text only',saved==req.replace(b'\n',b'\r\n'),True)
out=(d/'stdout.txt').read_bytes()
err=(d/'stderr.txt').read_bytes()
check('stderr length',len(err),0)
check('stdout sha',sha(out),m['stdout_sha256'])
check('stderr sha',sha(err),m['stderr_sha256'])
lines=out.decode('utf8').splitlines()
check('stdout count',len(lines),7)
check('console capture',(r/'foreground27.txt').read_text('utf-8-sig').splitlines()==lines+['','[ssh_log] #12752 host=10.4.42.243 rc=0'],True)
def valid(x):
    if len(x)!=7:return False
    gpu=x[0].split(', ')
    if len(gpu)!=5 or not gpu[1] or not all(gpu[k].isdigit() for k in (0,2,3,4)):return False
    if not (0<=int(gpu[2])<=int(gpu[3]) and 0<=int(gpu[4])<=100):return False
    for i,tag in [(1,'06+08 disk1'),(4,'07 home')]:
        if x[i]!=tag+': available bytes, available inodes':return False
        if x[i+1].split()!=['Avail','IFree'] or len(x[i+2].split())!=2 or not all(t.isdigit() for t in x[i+2].split()):return False
    return True
check('GPU and both volume records',valid(lines),True)
check('missing inode field in memory',valid(lines[:-1]+[lines[-1].split()[0]]),False)
for i,l in enumerate(lines,1):print('stdout',i,l)
print('RESULT: PASS')

