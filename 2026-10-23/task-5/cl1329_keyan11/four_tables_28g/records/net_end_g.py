from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import json,datetime
obs=json.loads((R/'net01_command.json').read_bytes())
ck('outer exit',obs['r']['exit_code'],0)
base=T/'cl131_post_seed2_tools/phase_b/ssh_log/12759_10.4.42.241'
raw={}
for k in ('request.txt','stdout.txt','stderr.txt','meta.json'):
    raw[k]=(base/k).read_bytes()
    print(k,'lines',len(raw[k].splitlines()),'bytes',len(raw[k]),'sha256',hashlib.sha256(raw[k]).hexdigest())
meta=json.loads(raw['meta.json'])
ck('host ID and ssh result',(meta['host'],meta['n'],meta['rc']),('10.4.42.241',12759,255))
for k in ['request','stdout','stderr']:ck(k+' binding',hashlib.sha256(raw[k+'.txt']).hexdigest(),meta[k+'_sha256'])
ck('sole request',raw['request.txt'],b'nvidia-smi --help >/dev/null')
ck('output',raw['stdout.txt'],b'')
ck('connection category',raw['stderr.txt'].splitlines(),[b'ssh: connect to host 10.4.42.241 port 22: Connection timed out'])
s,e=[datetime.datetime.fromisoformat(meta[x]) for x in ('start','end')]
print('observed',s.isoformat(),e.isoformat(),'expected intake Taipei 15:36 to 16:06 and end >= start')
t=datetime.datetime(2026,12,28,15,36,tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
ck('window',t<=s<t+datetime.timedelta(minutes=30) and e>=s,True)
print('TRANSPORT: TIMEOUT / returned')
print('RESULT: PASS')
