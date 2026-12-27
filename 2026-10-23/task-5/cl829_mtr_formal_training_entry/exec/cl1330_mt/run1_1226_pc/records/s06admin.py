from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,stat,ast,time
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
def logdata(n,p,pin):
    q=folder/(str(n)+'_10.4.42.241')
    m=json.loads((q/'meta.json').read_bytes())
    say(q,m)
    ck('identity',(m['host'],m['n'],m['rc'],m['request_sha256']),('10.4.42.241',n,0,pin))
    ck('source',sha(p.read_bytes()),pin)
    for k in ('request','stdout','stderr'):
        b=(q/(k+'.txt')).read_bytes()
        say(k,'lines',len(b.splitlines()),'raw',sha(b),'CRLF',b.count(b'\r\n'))
        if k=='request':
            b=b.replace(b'\r\n',b'\n')
            ck('lf',b==p.read_bytes(),True)
        ck(k,sha(b),m[k+'_sha256'])
        if k=='stdout':s=b.decode()
        if k=='stderr':ck('stderr empty',len(b),0)
    return s
r=home/'RELEASE.json'
rp='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
ck('release',sha(r.read_bytes()),rp)
v=json.loads(r.read_bytes())

s=logdata(12705,mt/'pc_prep_1226_b/admin241.sh','b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99')
say(s)
for item in ['hostname observed newslab-server-241 expected newslab-server-241','login observed thsxw expected thsxw','uid observed 1000090 expected 1000090','root exists drwx------ 1000090','parent.txt exists -rw------- 1000090','same_uid_run_count 0 expected 0','RELEASE.json exists -rw------- 1000090','signed exists drwx------ 1000090','watch exists drwx------ 1000090']:
    ck(item,item in s.splitlines(),True)
for key,limit in [('available_bytes ',20000000000),("MemAvailable:': ",24000000000)]:
    a=list(map(int,re.findall(key+r'(\d+)',s)))
    ck(key+'count',len(a),2)
    ck(str(a)+' >= '+str(limit),min(a)>=limit,True)
say('CPU samples', [i for i in s.splitlines() if i.startswith('cpu')],'expected not saturated')
say('I/O samples', [i for i in s.splitlines() if 'read_Bps' in i],'expected no heavy read/write')
ck('swap',"swap_delta_pages {'pswpin': 0, 'pswpout': 0}" in s,True)
for k in ('run','counts','host','access_log','owner_ruling','code','conditions','attempt','status','uid'):
    say(k,str(v.get(k))[:460])
ck('after',sha(src.read_bytes()),sys.argv[1])
