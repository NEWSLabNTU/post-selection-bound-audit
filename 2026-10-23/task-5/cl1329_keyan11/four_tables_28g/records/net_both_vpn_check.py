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

import datetime,json,re,sys
wrapper=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
read(wrapper,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
cmd="python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --cmd \"nvidia-smi --help >/dev/null\" --timeout 40"
print('scope: user requested one connectivity check after reconnecting both VPNs; no computation')
print('command',cmd)
target=R/'net_both_vpn_call.json'
now=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0)
if sys.argv[1:]==['before']:
    ck('observation slot occupied',target.exists(),False)
    print('startPC',now().isoformat())
elif sys.argv[1:]==['after']:
    data=json.loads(target.read_bytes())
    ck('command',data['cmd'],cmd)
    out=data['r']
    ck('outer exit',out['exit_code'],0)
    m=re.findall(r'\[ssh_log\] #([1-9][0-9]*) host=10\.4\.42\.241 rc=(-?[0-9]+)',out['output'])
    ck('one audit id',len(m),1)
    n,rc=map(int,m[0])
    ck('fresh id',n>12760,True)
    raw={}
    for k in ('request.txt','stdout.txt','stderr.txt','meta.json'):
        raw[k]=(wrapper.parent/'ssh_log'/(str(n)+'_10.4.42.241')/k).read_bytes()
        print(n,k,'lines',len(raw[k].splitlines()),'bytes',len(raw[k]),'SHA256',hashlib.sha256(raw[k]).hexdigest())
    meta=json.loads(raw['meta.json'])
    ck('host id ssh',(meta['host'],meta['n'],meta['rc']),('10.4.42.241',n,rc))
    for k in ['request','stdout','stderr']:
        ck(k+' binding',hashlib.sha256(raw[k+'.txt']).hexdigest(),meta[k+'_sha256'])
    ck('sole command',raw['request.txt'],b'nvidia-smi --help >/dev/null')
    s,e=[datetime.datetime.fromisoformat(meta[x]) for x in ('start','end')]
    before=datetime.datetime.fromisoformat(data['before'])
    print('start',s.isoformat(),'end',e.isoformat(),'expected after',before.isoformat())
    ck('time',before<=s<=e<=now(),True)
    ck('ssh rc',rc,0)
    ck('stdout bytes',len(raw['stdout.txt']),0)
    ck('stderr bytes',len(raw['stderr.txt']),0)
    print('SSH CONNECTED, command exited, no computation requested')
else:
    raise SystemExit(1)
print('RESULT: PASS')
