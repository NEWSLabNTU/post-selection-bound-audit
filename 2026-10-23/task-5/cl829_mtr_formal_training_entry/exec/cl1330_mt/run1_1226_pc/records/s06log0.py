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

ck('registered log',v['access_log']['path'],r'T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md')
lp=root/v['access_log']['path'][3:]
st=lp.lstat()
ck('file and no redirection',(stat.S_ISREG(st.st_mode),lp.resolve()==lp,st.st_nlink),(True,True,1))
def idf(j):
    return j.st_dev,j.st_ino,j.st_size,j.st_mtime_ns
def snapshot():
    a=lp.lstat()
    with lp.open('rb') as fp:
        ck('open',os.path.samestat(a,os.fstat(fp.fileno())),True)
        d=fp.read()
    ck('stable',idf(lp.lstat()),idf(a))
    say('log',lp,sha(d),len(d),'lines',len(d.splitlines()),'endsLF',d.endswith(b'\n'))
    return d
def encode(a):
    return json.dumps(a,ensure_ascii=True,separators=(',',':'),sort_keys=True,allow_nan=False).encode()
def textlines(d):
    return d.decode('utf-8-sig').splitlines()

d=snapshot()
rows=textlines(d)
ck('release or run or root in log',[i for i,x in enumerate(rows,1) if any(y in x for y in [rp,v['run'],v['root']])],[])
say('code count',len(v['code']),'sha256 compact sorted code map',sha(encode(v['code'])))
say('owner',v['owner_ruling'],'access',v['access_log'])
for no in [77,78]:
    t=rows[no-1]
    say('manual section 6 format',no,'CL1005-WOMD-multi-object-single-read' in t, 'keys',re.findall(r'"([\w-]+)"\s*:',t),'prefix',t[:30])
say('other MTR references line numbers only', [i for i,x in enumerate(rows,1) if 'mtr' in x.lower()])
say('last nonblank log row kind(s) only')
for i,entry in list(enumerate(rows,1))[-5:]:
    if not entry.strip():continue
    say(i,'keys',re.findall(r'"([\w-]+)"\s*:',entry)[:8], 'event',re.findall(r'"(?:event|action|phase|state|status)"\s*:\s*"([a-zA-Z_ -]+)"',entry))
ck('after',sha(src.read_bytes()),sys.argv[1])
