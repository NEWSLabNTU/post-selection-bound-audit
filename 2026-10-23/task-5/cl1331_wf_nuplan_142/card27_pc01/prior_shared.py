"""Administrative identity verification on PC. No transport calls."""
import sys,os,json,hashlib,traceback,csv
from collections import Counter
from datetime import datetime
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
HERE=Path(__file__).resolve().parent
T5=HERE.parents[1]
TK=T5/'cl_mainline_coord_resume_20261226/takeover'
REMOTE=T5/'cl471_wayformer_training/remote'
LOG=REMOTE/'ssh142_log'
HOST='10.2.15.142'
ID='01a26fb5-7104-7da0-8102-6bb476b7b4fa'
ORDER=TK/'ORDER_CARD27_142_20261227.md'
ENTRY=REMOTE/'ssh142.py'
REQUEST=HERE/'card27_142.sh'
REQ_SHA='df59daa9969319b4edcd2362a6a84790dbbe01b65e9dead2a14e0ad8c6780f96'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',repr(x),'expected',repr(y),flush=True)
    if x!=y:raise ValueError(k)
def read(p,h):
    raw=p.read_bytes()
    eq(str(p.relative_to(T5)),sha(raw),h)
    return raw
def prior():
    proof=read(TK/('CLAIMS_'+ORDER.stem+'.txt'),'d72d83a54f9b95148511da83fce50cc1c8bb13587c660a5a2cb5be88914393a9')
    body=read(ORDER,'5cd0f92e06a49a6699295db2a042f448b7d5730d657f9b008d36b378df6114c9')
    def receipt(c,b):
        lines=c.decode().splitlines()
        eq('after fill',lines[1],'draft sha256 after fill: '+sha(b))
        eq('last',lines[-1],'RESULT: PASS')
    receipt(proof,body)
    count=Counter();b={};execs={}
    for line in body.decode().splitlines():
        if ' | sha | ' in line or ' | exec | ' in line:
            k,t,p,h=line.split(' | ')
            path=T5/p[3:]
            count[t]+=1
            b[k]=read(path,h)
            if t=='exec':execs[k]=path
    eq('current claims',dict(count),{'sha':11,'exec':2})
    eq('two exact locations',execs,{'C2016':ENTRY,'C2020':REQUEST})
    receipt(b['C2012'],b['C2011'])
    n=json.loads(b['C2021'])
    eq('return by original role',n['thread'],ID)
    eq('same dispatch turn',all(x in b['C2013'].decode() for x in (ID,n['turn'])),True)
    eq('returned digest',sha(b['C2020']) in n['text'],True)
    eq('approved request',sha(b['C2020']),REQ_SHA)
    eq('prior independent review',b['C2023'].decode().splitlines()[-1],'RESULT: PASS')
    eq('local CARD27 original validation',(HERE/'records/scan_shared.txt').read_text(encoding='utf8').splitlines()[-1],'PASS PC SCOPE ONLY')
    src=b['C2016'].decode().splitlines()
    eq('host L9',src[8],"HOSTS = {'"+HOST+"'}")
    eq('input L33','pathlib.Path(a.script).read_bytes()' in src[32],True)
    eq('identity L44',all(v in src[43] for v in ('StrictHostKeyChecking=yes','known_hosts_142','BatchMode=yes')),True)
    eq('meta L52','rc=rc' in src[51],True)
    read(REMOTE/'known_hosts_142','c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e')
    # Only names for wrapper numbering. Never inspect another request or the shared index.
    names=[p.name for p in LOG.iterdir() if p.is_dir()]
    proposed=f'{len(names)+1:04d}_{HOST}'
    eq('next audit name not occupied',proposed not in names,True)
    print('predicted wrapper folder from names only',proposed,'no reservation')
    eq('no local receipt for this order',(HERE/'records/after.txt').exists(),False)
    print('PASS LOCAL ONLY. No remote observation.')
def after(n):
    d=LOG/f'{n:04d}_{HOST}'
    meta_raw=(d/'meta.json').read_bytes()
    m=json.loads(meta_raw)
    eq('number and host',(m['n'],m['host']),(n,HOST))
    eq('request digest',m['request_sha256'],REQ_SHA)
    eq('actual return',m['rc'],0)
    eq('clock order',datetime.fromisoformat(m['end'])>=datetime.fromisoformat(m['start']),True)
    print('admin',d,m['start'],m['end'],'meta SHA',sha(meta_raw))
    req=read(REQUEST,REQ_SHA)
    reqcopy=(d/'request.txt').read_bytes()
    eq('wire versus native PC text serialization',reqcopy,req.replace(b'\n',os.linesep.encode()))
    print('PC request.txt SHA',sha(reqcopy))
    out=read(d/'stdout.txt',m['stdout_sha256'])
    err=read(d/'stderr.txt',m['stderr_sha256'])
    eq('stderr bytes',len(err),0)
    lines=out.decode('utf8').strip().splitlines()
    eq('two headers plus two rows',len(lines),4)
    head,row=list(csv.reader(lines[:2],skipinitialspace=True))
    eq('GPU fields',len(head),4)
    for token,key in zip(head,('index','name','memory.used','utilization.gpu')):
        eq('gpu header',token.strip().split()[0],key)
    eq('GPU0 only',(len(row),row[0].strip(),bool(row[1].strip())),(4,'0',True))
    for val,suffix in zip(row[2:],('MiB','%')):
        value=val.strip().strip('[]')
        eq('numeric or not reported '+suffix,value=='N/A' or (value.endswith(suffix) and value[:-len(suffix)].strip().isdigit()),True)
    eq('disk columns',len(lines[2].split()),2)
    vals=lines[3].split()
    eq('available bytes and inodes',len(vals)==2 and all(x.isdigit() or x in ('-','N/A') for x in vals),True)
    print('Original device and volume output follows')
    print(out.decode('utf8'),end='')
    print('PASS administrative return only. No MIG inference.')
if __name__=='__main__':
    mode=sys.argv[1]
    if mode not in ('prior','after'):raise ValueError('mode')
    with (HERE/'records'/(mode+'.txt')).open('x',encoding='utf8') as log,redirect_stdout(log),redirect_stderr(log):
        try:
            print('PC time',datetime.now().astimezone().isoformat(),'self SHA',sha(Path(__file__).read_bytes()))
            if mode=='prior':prior()
            else:after(int(sys.argv[2]))
        except Exception:
            traceback.print_exc()
            raise
