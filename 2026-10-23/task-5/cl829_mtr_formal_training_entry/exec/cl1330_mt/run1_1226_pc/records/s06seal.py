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

from datetime import datetime
assertion='fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76'
dis=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md'
ck('dispatch',sha(dis.read_bytes()),assertion)
pins={}
for row in dis.read_text('utf-8-sig').splitlines():
    a=row.split(' | ')
    if len(a)==4 and a[1]=='exec':pins[a[0]]=(root/a[2][3:],a[3])
last=None
def take(n,k,tag):
    global last
    p,hash_=pins[k]
    s=logdata(n,p,hash_)
    d=folder/(str(n)+'_10.4.42.241')
    m=json.loads((d/'meta.json').read_bytes())
    t,u=[datetime.fromisoformat(m[name]) for name in ['start','end']]
    if last is not None:
        say(n,'operator handoff, seconds at PC clock resolution',(t-last).total_seconds())
        ck('non-overlap',t>=last,True)
    ck('clock order',u>=t,True)
    last=u
    if tag:
        q=rec/('wire_'+p.name+'_'+tag+'.txt')
        say('carrier receipt',q,sha(q.read_bytes()))
        ck('same request',str(d) in q.read_text(encoding='utf-8'),True)
    return s

s=take(12707,'C68','once')
ck('request',s.splitlines()[-1],'tmux submitted only; require parent.txt evidence 20261006 '+rp)
s=take(12708,'C75','0001')
line=s.splitlines()[-1]
say(line)
cpu='[9, 10, 12, 13, 14, 19, 20, 23]'
ck('parent+seed pinned',line.count(cpu),2)
ck('single seed',line.startswith('20261006 ') and ' parent ' in line and ' child ' in line,True)
for i in range(1,6):
    n=12708+i
    s=take(n,'C14','%04d'%i)
    ck('step','step 20261006_01 started '+line.split()[1]+', no EXIT; its process: there' in s.splitlines(),True)
    ck('parent','the parent: there' in s.splitlines(),True)
    line_open=next(x for x in s.splitlines() if x.startswith('seed 20261006: label opened '))
    t,arms=line_open.split('; sealed: ')
    stamp=datetime.fromisoformat(t.split()[-1][:-5]+'+08:00') if t.endswith('+0800') else datetime.strptime(t.split()[-1],'%Y-%m-%dT%H:%M:%S%z')
    say('time of opening',t,'first observed sealed',arms.split('   <-')[0])
    ck('within ruling',v['valid_from_ns']<=stamp.timestamp()*1.e9<v['expires_ns'],True)
    ck('F_product seen #12713', 'F_product' in arms.split('   <-')[0].split(', '),n==12713)
    ck('receipt',s.splitlines()[-1],'nothing to do')
ck('after',sha(src.read_bytes()),sys.argv[1])
