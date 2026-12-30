"""PC verification only. Never sends a request or opens a station."""
from pathlib import Path
import hashlib, sys, json, re, datetime
D=Path(__file__).resolve().parent
T=Path.cwd()
R=T/'cl_mainline_coord_resume_20261226/takeover'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log'
ORDER='b2fc160cb4394100362bda59666978829ec181b0c6b5f8ba46c15d1a76f68252'
CLAIM='8ea18951bf3a307c0796a8c10957e3a5ee51422bef7e7498f78d78db16113669'
def sha(v):
    return hashlib.sha256(v).hexdigest()
def same(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y: raise AssertionError(label)
def inputs():
    a=(R/'P09_HOST06_30F_r3.md').read_bytes()
    b=(R/'CLAIMS_P09_HOST06_30F_r3.txt').read_bytes()
    same('claims',sha(b),CLAIM)
    same('order',sha(a),ORDER)
    same('filled',b.decode().splitlines()[1],'draft sha256 after fill: '+ORDER)
    same('pass',b.decode().splitlines()[-1],'RESULT: PASS')
    docs={}
    for line in a.decode().split('```claims')[1].splitlines():
        row=line.split(' | ')
        if len(row)==4 and row[1] in ('sha','exec'):
            key,kind,name,pin=row
            data=(T/name[3:]).read_bytes()
            same(key+' '+kind,sha(data),pin)
            docs[key]=data
    same('file bindings',len(docs),24)
    same('plan','C7750 | plan | P09F.P1-P3' in a.decode(),True)
    for k,v in [('C7234','C7235'),('C8444','C8445'),('C8334','C8335'),('C8411','C8412')]:
        r=docs[v].decode().splitlines()
        same(v+' linked',[r[1],r[-1]],['draft sha256 after fill: '+sha(docs[k]),'RESULT: PASS'])
    same('order line',a.decode().splitlines()[6],docs['C8443'].decode().splitlines()[3])
    same('request bytes',len(docs['C8442']),37825)
    prior=json.loads(docs['C8450'])
    meta=json.loads(docs['C8451'])
    same('installed base',[prior[k] for k in ('root','code','uid','status','manifest')],
          [[2065,36447877],[2065,36447878],1000090,'SOFTWARE_ONLY',sha(docs['C7632'])])
    same('prior return',[meta['n'],meta['rc'],meta['host'],meta['stdout_sha256'],meta['stderr_sha256'],len(docs['C8452'])],
         [12863,0,'10.4.42.241',sha(docs['C8450']),sha(b''),0])
    same('installed bootstrap',json.loads(docs['C7632'])['modules'][0],['host_q2.py',12102,sha(docs['C7631'])])
    return docs
def pre(docs):
    names=[p.name for p in LOG.iterdir() if p.is_dir()]
    same('shared numbering count',len(names),12884)
    same('latest number',max(int(n.split('_')[0]) for n in names),12884)
    same('unused next name',any(n.startswith('12885_') for n in names),False)
    now=datetime.datetime.now().astimezone()
    print('PC clock',now.isoformat())
    same('admission hour',datetime.datetime.fromisoformat('2026-12-30T11:45:00+08:00')<=now<datetime.datetime.fromisoformat('2026-12-30T12:45:00+08:00'),True)
    same('exclusive target',b"TARGET = 'host06_30f'" in docs['C8442'] and b'h._at(root,TARGET,True)' in docs['C8442'],True)
    print('PASS PC preflight only, actual directory admission is exclusive mkdir')
if __name__=='__main__':
    same('program',sha(Path(__file__).read_bytes()),sys.argv[1])
    same('plan',sha((D/'PLAN.tsv').read_bytes()),sys.argv[2])
    pre(inputs())
    same('program after',sha(Path(__file__).read_bytes()),sys.argv[1])
