"""Audit only the named, finished, failed administrative connections. No remote calls."""
from pathlib import Path
import datetime, json, hashlib, sys
T=Path(__file__).resolve().parents[2]
def ck(k,o,e):
    print(k, 'observed', o, 'expected', e, flush=True)
    if o!=e: raise SystemExit(2)
def pin(p,h):
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b
sha='b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99'
request=pin(T/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh',sha)
pin(T/r'cl_mainline_coord_resume_20261226\takeover\ORDER_MTR_WOMD_241_CONNECT01_20261226.md','4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d')
pin(T/r'cl131_post_seed2_tools\phase_b\ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
t=datetime.datetime.fromisoformat('2026-12-26T14:54:00+08:00')
for arg in sys.argv[1:]:
    n,meta=arg.split(':')
    ck('integer',n.isdecimal(),True)
    d=T/r'cl131_post_seed2_tools\phase_b\ssh_log'/(n+'_10.4.42.241')
    row=json.loads(pin(d/'meta.json',meta))
    ck(n+' number/host/rc',[row['n'],row['host'],row['rc']],[int(n),'10.4.42.241',255])
    ck('request',row['request_sha256'],sha)
    ck('logged request byte match',(d/'request.txt').read_bytes().replace(b'\r\n',b'\n')==request,True)
    ck('empty',len(pin(d/'stdout.txt',row['stdout_sha256'])),0)
    ck('connection',pin(d/'stderr.txt',row['stderr_sha256']).decode('ascii').splitlines(),['ssh: connect to host 10.4.42.241 port 22: Connection timed out'])
    u,v=map(datetime.datetime.fromisoformat,(row['start'],row['end']))
    print('Times',n,u,v,'interval_s',(u-t).total_seconds())
    ck('at least five minutes / chronology',u>=t+datetime.timedelta(minutes=5) and v>=u,True)
    t=v
print('Failed before remote access',len(sys.argv)-1,'next earliest',t+datetime.timedelta(minutes=5))
