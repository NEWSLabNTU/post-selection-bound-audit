"""Only the new communication order. Terminal on any failure. No admin or aggregate request."""
from pathlib import Path
from datetime import datetime
import json,re,hashlib,sys,os,subprocess
here=Path.cwd()
d=Path(__file__).resolve().parent
base=here/'cl_mainline_coord_resume_20261226/takeover'
name='VERIFY_241_TRANSPORT_ONLY_20261228'
host='10.4.42.241'
cmd='nvidia-smi --help >/dev/null'
def sha(x):return hashlib.sha256(x).hexdigest()
def check(k,a,b):
    print(k,'expected',a,'observed',b,file=f,flush=True)
    if type(a)!=type(b) or a!=b:
        print('HOLD',k)
        raise SystemExit(2)
def read(p,h):
    b=p.read_bytes()
    check(p.name,True,sha(b)==h)
    return b
with (d/'records/transport36.txt').open('x',encoding='utf8',newline='\n') as f:
    h='f7d8e39288a6b455694c775909bdac09328a63952b8827577c95b094128af15d'
    text=read(base/(name+'.md'),h).decode()
    rec=read(base/('CLAIMS_'+name+'.txt'),'392b6dcec43ca80de03baf919c18e51267822256865c4e0c83df1cea0e0aa556').decode().splitlines()
    check('draft','draft sha256 after fill: '+h,rec[1])
    check('receipt','RESULT: PASS',rec[-1])
    rows=re.findall(r'^(C\d+) \| (sha|exec) \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',text,re.M)
    check('order count',12,len(rows))
    check('all receipt entries',12,sum(rec.count(f'{k} {mode} {here/path} expected {pin} | observed {pin} | MATCH')==1 for k,mode,path,pin in rows))
    claims={k:(here/path,pin) for k,mode,path,pin in rows}
    check('cwd',True,here==Path('D:/Codex/2026-10-23/task-5'))
    check('original operator',True,os.environ.get('CODEX_THREAD_ID')=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    wr=claims['C1925'][0]
    sw=read(*claims['C1925'])
    check('original account and host',True,b"'thsxw@' + a.host" in sw and host.encode() in sw)
    check('exact approved message',True,host+' --cmd "'+cmd+'" --timeout 40' in text)
    check('original failure retained',True,b'effective receipt expected IDENTITY_STATUS_ONLY observed HOLD' in read(*claims['C3254']))
    prior=json.loads(read(*claims['C3256']))
    prior_err=read(*claims['C3255'])
    check('original connect timeout',True,prior['n']==12753 and prior['host']==host and prior['rc']==255 and prior['stderr_sha256']==sha(prior_err) and b'Connection timed out' in prior_err)
    check('original wrapper rule',True,b'n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1' in sw)
    log=wr.parent/'ssh_log'
    nums=[int(x.name.partition('_')[0]) for x in log.iterdir() if x.is_dir()]
    n=len(nums)+1
    target=log/('%04d_'%n+host)
    check('new number vacant',True,n not in nums and n!=12753 and not os.path.lexists(target))
    argv=['python','-IB','-X','utf8',str(wr),host,'--cmd',cmd,'--timeout','40']
    print(datetime.now().astimezone().isoformat(),n,argv,file=f,flush=True)
    os.fsync(f.fileno())
    print('single transport',n,flush=True)
    z=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True)
    check('wrapper exit',0,z.returncode)
    meta=json.loads((target/'meta.json').read_bytes())
    out=(target/'stdout.txt').read_bytes()
    err=(target/'stderr.txt').read_bytes()
    req=(target/'request.txt').read_bytes()
    print(n,meta['start'],meta['end'],'ssh',meta['rc'],file=f,flush=True)
    print(n,meta['start'],meta['end'],'ssh',meta['rc'],flush=True)
    check('new number and host',True,meta['host']==host and meta['n']==n)
    check('exact request',True,cmd.encode()==req and meta['request_sha256']==sha(req))
    check('stream digests',True,sha(out)==meta['stdout_sha256'] and sha(err)==meta['stderr_sha256'])
    print('failure category',('connection timeout' if b'Connection timed out' in err else 'other' if err else 'none'),file=f,flush=True)
    print('expected empty lengths',0,0,'observed',len(out),len(err),file=f,flush=True)
    check('actual rc',0,meta['rc'])
    check('empty',True,not out and not err)
    print('TRANSPORT ONLY PASS',file=f)
    print('TRANSPORT ONLY PASS')
