"""AM28 only. Strictly one original help call if the released and unused conditions still apply."""
from pathlib import Path
from datetime import datetime
import sys,os,json,subprocess,re,hashlib
t=Path.cwd()
d=Path(__file__).resolve().parent
a=t/'cl_mainline_coord_resume_20261226/takeover'
name='WF241_RECOVERY_PREREQUISITE_AM28'
host='10.4.42.241'
cmd='nvidia-smi --help >/dev/null'
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,x,y):
    print(k,'expected',x,'observed',y,file=f,flush=True)
    if type(x)!=type(y) or x!=y:
        print('HOLD',k)
        raise SystemExit(2)
def bound(p,h):
    b=p.read_bytes()
    check(p.name+' exact pin',True,sha(b)==h and p==p.resolve(strict=True))
    return b
def time():return datetime.now().astimezone().isoformat(timespec='seconds')
with (d/'records/once.txt').open('x',encoding='utf8',newline='\n') as f:
    order='0d72bfb3a83f1b5e41aa2ae27930c138a8cea5e500e948e0d8d158ebf4fc9db4'
    md=bound(a/(name+'.md'),order).decode()
    rec=bound(a/('CLAIMS_'+name+'.txt'),'ee11cff4f8ec1b7f2392d18515e8582fac2a341189b913700c31d3884d09bc75').decode().splitlines()
    check('gate','RESULT: PASS',rec[-1])
    check('draft','draft sha256 after fill: '+order,rec[1])
    rows=re.findall(r'^(C\d+) \| (sha|exec) \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',md,re.M)
    check('claim count',18,len(rows))
    check('receipt lines only',18,sum(rec.count(f'{k} {m} {t/p} expected {h} | observed {h} | MATCH')==1 for k,m,p,h in rows))
    refs={k:(t/p,h) for k,m,p,h in rows}
    check('root',Path('D:/Codex/2026-10-23/task-5'),t)
    check('original operator',True,os.getenv('CODEX_THREAD_ID')=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    check('only wrapper',['C1925'],[k for k,m,p,h in rows if m=='exec'])
    owner=json.loads(bound(*refs['C12']))
    check('scope',True,owner['message']=='01a2ba5a-e388-7d91-9144-3c9f5d453bd7' and owner['answers'][0]['answer']=='同意，恢复后只接续一次并代转')
    check('transport instructions',True,host+' --cmd "'+cmd+'" --timeout 40' in md and '统筹未给同编号源其他笔' in md)
    prior=bound(*refs['C3354']).decode()
    check('prior two attempts ended',True,all(x in prior for x in ('12753 连接超时','12754 纯通信核对','已交还时段')))
    old=t/'cl1328_wf_origin/evidence_link_pc_1228/once28/records'
    recent=sorted(x.name for x in old.iterdir() if x.is_file() and re.search('transport|recovery|identity_live|am28',x.name,re.I))
    check('original operator receipt names without a new success',['identity_live.txt','identity_live_r3.txt','transport36.txt'],recent)
    print('Original operator same thread. No new receipt in current shift; no pending call or revocation in session. Exclusive shift assigned by current order. No old streams opened.',file=f)
    wr=refs['C1925'][0]
    sw=bound(*refs['C1925'])
    check('account, host, count',True,b"'thsxw@' + a.host" in sw and host.encode() in sw and b'n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1' in sw)
    log=wr.parent/'ssh_log'
    nums=[int(p.name.partition('_')[0]) for p in log.iterdir() if p.is_dir()]
    n=len(nums)+1
    target=log/('%04d_%s'%(n,host))
    check('free number and new path',True,n not in nums and n not in (12753,12754) and not os.path.lexists(target))
    argv=['python','-IB','-X','utf8',str(wr),host,'--cmd',cmd,'--timeout','40']
    stamp=time()
    print('one transport',stamp,'directory count',len(nums),'number',n,'argv',argv,file=f,flush=True)
    os.fsync(f.fileno())
    print('single new transport',n,stamp,flush=True)
    p=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True)
    end=time()
    print('wrapper exit',p.returncode,end,flush=True)
    check('wrapper rc',0,p.returncode)
    meta=json.loads((target/'meta.json').read_bytes())
    req=(target/'request.txt').read_bytes()
    so=(target/'stdout.txt').read_bytes()
    se=(target/'stderr.txt').read_bytes()
    print(n,meta['start'],meta['end'],'SSH',meta['rc'],'sizes',len(so),len(se),file=f,flush=True)
    print(n,meta['start'],meta['end'],'SSH',meta['rc'],'sizes',len(so),len(se),flush=True)
    check('host and n',True,meta['host']==host and meta['n']==n and type(meta['n']) is int)
    check('time window',True,datetime.fromisoformat(stamp)<=datetime.fromisoformat(meta['start'])<=datetime.fromisoformat(meta['end'])<=datetime.fromisoformat(end))
    check('request and hash',True,req==cmd.encode() and meta['request_sha256']==sha(req))
    check('both original hashes',True,sha(so)==meta['stdout_sha256'] and sha(se)==meta['stderr_sha256'])
    print('rc and stream lengths expected 0 0 0 observed',meta['rc'],len(so),len(se),'connect-timeout',b'Connection timed out' in se,file=f,flush=True)
    check('true return, empty streams',True,type(meta['rc']) is int and meta['rc']==0 and not so and not se)
    print('TRANSPORT ONLY PASS',time(),file=f)
    print('TRANSPORT ONLY PASS',time())
