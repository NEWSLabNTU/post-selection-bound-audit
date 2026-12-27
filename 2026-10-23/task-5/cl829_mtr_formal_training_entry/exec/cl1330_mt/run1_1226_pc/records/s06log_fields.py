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
ck('access log unchanged',sha(d),'e0d0c542a26dfaadee94794af5528a325abee64edeb5d71804ebaa972ddfda70')
rows=textlines(d)
for i in [28,35,36,111,156,158,159]:
    t=rows[i-1]
    say('prior',i,'date',re.findall(r'20\d\d[-/]\d\d[-/]\d\d',t)[:1],'purpose',re.findall(r'"purpose"\s*:\s*"(.{0,100}?)"',t)[:1],'type',re.findall(r'\b(?:CL\d+\w*|[a-z]{1,6}read|start|end|MTR|WOMD|prelabel|STOP|PASS|open|closed|label-free|training|probe)\b',t,re.I)[:15],'ctx',re.findall(r'(?i).{0,28}mtr.{0,32}',t)[:1])
for i in [77,78]:
    fields=json.loads(rows[i-1])
    say('format',i,{k:type(q).__name__ for k,q in fields.items()})
say('previous JSON kinds',[(i, re.findall(r'"kind"\s*:\s*"([^"]+)"',t)[:1]) for i,t in enumerate(rows,1) if 'kind' in t][-15:])
say('code field directly located in release',b'"code":'+encode(v['code']) in r.read_bytes())
say('owner hash or approval stem occurrences',[i for i,t in enumerate(rows,1) if v['owner_ruling']['sha256'] in t or 'mtr_womd_first_read' in t.lower()])
say('wire line ending','CRLF' if d.endswith(b'\r\n') else 'LF')
ck('after',sha(src.read_bytes()),sys.argv[1])
