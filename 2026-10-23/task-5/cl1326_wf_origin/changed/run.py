"""CL1307 WF-O. One outer process, six serial execs. No polling or retry path."""
from pathlib import Path
import datetime as dt
import hashlib
import importlib.metadata as md
import json
import os
import re
import resource
import socket
import stat
import subprocess as sp
import sys

RUN = 'WF-O-CL1307-a01'
HOME = Path('/home/thsxw')
APP = HOME / (RUN + '.entry')
LOG = HOME / RUN
OUT = HOME / 'WF_O_CL1306'
GRANT = HOME / (RUN + '.grant.json')
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
GPU = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
NAME = 'NVIDIA GeForce RTX 5090'
OWNER = 'b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5'
REQUEST = 'ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec'
CLAIMS = '1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0'
SEEDS = (20261006, 20261007, 20261008)
PLAN = [(s,j) for s in SEEDS for j in ('ORDER','REREAD')]
VERSIONS = {'torch':'2.11.0+cu128','numpy':'2.2.6','omegaconf':'2.3.1','PyYAML':'6.0.3',
            'nvidia-cudnn-cu12':'9.19.0.56','nvidia-cuda-runtime-cu12':'12.8.90'}
def need(ok):
    if not ok:raise RuntimeError('HOLD')
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(v):return (json.dumps(v,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def sync(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,v):
    b=wire(v)
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    return sha(b)
def read(p,digest):
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(sha(b)==digest)
    return json.loads(b)
def record(i,kind):return LOG/('%02d_%s.json'%(i,kind))
def private(p):
    s=p.lstat()
    need(s.st_uid==os.getuid() and p.resolve(strict=True)==p)
    if stat.S_ISDIR(s.st_mode):need(stat.S_IMODE(s.st_mode)==0o700)
    else:need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600 and s.st_nlink==1)
def receipt(p):
    private(p)
    return json.loads(p.read_bytes())

RULE='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
RULE_CLAIMS='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e'
def verify_sequence(g,ok):
    q=g['sequence']
    ok(g['rule']==RULE and g['rule_claims']==RULE_CLAIMS)
    ok(q['run']==g['run']==RUN and q['gpu']==g['gpu'] and q['rule']==RULE)
    ok(q['site_receipt']==g['site_receipt'] and q['shared']==g['shared'])
    ok(q['priority']==g['priority']=='SHARED_O')
    ok(q['amendment']=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    ok(q['claims']=='60ef3d8e97a1d93d95f6a097e6976714b288f17bb2dab1859654fa62fe239660')
    ok(all(q[k] is True for k in ('sole_issuer','no_hp_delay','mtr_science_preserved','wf_o_ready')))
    ok(set(q['vram'])=={'wf_mib','growth_mib','reserve_mib'})
    ok(all(type(x) is int and x>0 for x in q['vram'].values()))
    ok(type(q['until_ns']) is int and q['until_ns']>q['from_ns']>0)
    ok(set(q['seconds'])=={'load','forward','io','readback','handover','gap'})
    ok(all(type(x) is int and x>0 for x in q['seconds'].values()))
    ok(sum(q['seconds'].values())<=2*q['seconds']['gap'])

def verify(mh,gh):
    need(socket.gethostname()=='newslab-server-241' and HOME.stat().st_uid==os.getuid())
    need(sys.executable==PY and sha(Path(PY).read_bytes())==EXE and sys.version_info[:3]==(3,10,22))
    need(sys.flags.no_user_site and sys.dont_write_bytecode and not sys.flags.optimize)
    need(not os.getenv('PYTHONPATH') and not os.getenv('LD_LIBRARY_PATH') and not os.getenv('LD_PRELOAD'))
    need(os.environ['CUBLAS_WORKSPACE_CONFIG']==':4096:8' and os.environ['CUDA_DEVICE_ORDER']=='PCI_BUS_ID')
    need(os.environ['PYTHONHASHSEED']=='0' and Path(__file__).resolve()==APP/'run.py')
    private(APP)
    files=read(APP/'FILES.json',mh)
    dirs={str(Path(n).parent) for n in files}-{'.'}
    need({str(p.relative_to(APP)) for p in APP.rglob('*')}==set(files)|dirs|{'FILES.json'})
    for n in set(files)|dirs|{'FILES.json'}:
        p=APP/n
        private(p)
        if n in files:need(sha(p.read_bytes())==files[n])
    need({k:md.version(k) for k in VERSIONS}==VERSIONS)
    private(GRANT)
    g=read(GRANT,gh)
    need(g['run']==RUN and g['manifest']==mh and g['owner']==OWNER and g['request']==REQUEST and g['claims']==CLAIMS)
    need(g['gpu']==GPU and g['operator']=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    need(g['state']=='ACTIVE_ONCE')
    verify_sequence(g,need)
    need(g["sequence"]["from_ns"]<=__import__("time").time_ns()<g["sequence"]["until_ns"])
    for key in ('review','site_receipt','shared','priority_confirmation','pc_prerecord'):
        need(re.fullmatch('[0-9a-f]{64}',g[key]) and len(set(g[key]))>1)
    return files

def gpu_room(gh,ended=()):
    def query(q):
        return sp.check_output(['/usr/bin/nvidia-smi','-i','0',q,'--format=csv,noheader,nounits'],
                               timeout=30,stderr=sp.DEVNULL).decode().strip()
    row=query('--query-gpu=index,uuid,name,driver_version,memory.free').split(', ')
    q=read(GRANT,gh)['sequence']
    need(row[:4]==['0',GPU,NAME,'610.57.04'] and int(row[4])>=sum(q['vram'].values()))
    active={int(v) for v in query('--query-compute-apps=pid').split()}
    need(not active.intersection(ended) and __import__('time').time_ns()<q['until_ns'])
    return row

def command(i,mh,gh):
    return [PY,'-B','-s',str(APP/'run.py'),mh,gh,str(i)]
def tally(t):
    need(t['windows']==5858 and t['actions']==148468 and t['nonempty']==t['references'])
    need(t['empty']>=0 and t['empty']+t['nonempty']==5858)
def previous(i):
    if i==0:return None
    last=receipt(record(i-1,'exit'))
    need(last['rc']==0 and last['step']==i-1 and (last['seed'],last['job'])==PLAN[i-1])
    return read(record(i-1,'commit'),last['commit'])

def outer(mh,gh):
    verify(mh,gh)
    need(os.environ['CUDA_VISIBLE_DEVICES']=='' and not os.path.lexists(OUT))
    gpu=gpu_room(gh)
    fs=os.statvfs(HOME)
    need(fs.f_bavail*fs.f_frsize>=10*2**30 and fs.f_favail>=18000)
    LOG.mkdir(mode=0o700)
    sync(HOME)
    intent=dict(run=RUN,pid=os.getpid(),started=now(),gpu=gpu,manifest=mh,grant=gh,
                argv_sha=sha(wire([PY,'-B','-s',*sys.argv])),interpreter=EXE)
    put(LOG/'intent.json',intent)
    OUT.mkdir(mode=0o700)
    sync(HOME)
    print('START',wire(intent).decode().strip(),flush=True)
    ended=set()
    for i,(seed,job) in enumerate(PLAN):
        prev=previous(i)
        device=gpu_room(gh,ended) if job=='ORDER' else None
        argv=command(i,mh,gh)
        env=dict(os.environ,CUDA_VISIBLE_DEVICES=GPU if job=='ORDER' else '')
        meta=dict(step=i,seed=seed,job=job,gpu=device,started=now(),outer=os.getpid(),
                  argv=argv,argv_sha=sha(wire(argv)),visible=env['CUDA_VISIBLE_DEVICES'])
        put(record(i,'start'),meta)
        with sp.Popen(argv,env=env,stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL) as p:
            put(record(i,'pid'),dict(pid=p.pid,at=now()))
            rc=p.wait()
        end=dict(step=i,seed=seed,job=job,pid=p.pid,rc=rc,finished=now())
        put(record(i,'raw'),end)
        print('RAW',wire(end).decode().strip(),flush=True)
        need(rc==0 and p.pid not in ended)
        ended.add(p.pid)
        if job=='ORDER':
            active=sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-compute-apps=pid',
                 '--format=csv,noheader,nounits'],timeout=30,stderr=sp.DEVNULL).split()
            need(not ended.intersection(map(int,active)))
        c=receipt(record(i,'commit'))
        need(c['pid']==p.pid and c['job']==job and c['seed']==seed and c['argv_sha']==meta['argv_sha'])
        tally(c['tally'])
        need(re.fullmatch('[0-9a-f]{64}',c['index']))
        if job=='REREAD':
            need(c['tally']==prev['tally'] and c['index']==prev['index'] and c['pid']!=prev['pid'])
        end['commit']=sha(wire(c))
        need(end['commit']==sha(record(i,'commit').read_bytes()))
        put(record(i,'exit'),end)
    previous(len(PLAN))
    put(LOG/'complete.json',dict(run=RUN,finished=now(),commits=[receipt(record(i,'exit')) for i in range(6)]))

def child(i,mh,gh):
    need(0<=i<len(PLAN))
    files=verify(mh,gh)
    seed,job=PLAN[i]
    private(LOG)
    private(OUT)
    intent=receipt(LOG/'intent.json')
    need(intent['manifest']==mh and intent['grant']==gh and os.getppid()==intent['pid'])
    meta=receipt(record(i,'start'))
    need(meta['outer']==os.getppid() and meta['step']==i and meta['argv']==command(i,mh,gh))
    need(os.environ['CUDA_VISIBLE_DEVICES']==meta['visible']==(GPU if job=='ORDER' else ''))
    need(not any(k.split('.')[0] in ('unitraj','wfledger','torch','wayformer') for k in sys.modules))
    prev=previous(i)
    put(record(i,'claim'),dict(pid=os.getpid(),utc=now(),step=i))
    from parent import execute
    c=execute(seed,job,meta,prev,read(APP/'F.json',files['F.json'])[str(seed)],files)
    put(record(i,'commit'),c)

if __name__=='__main__':
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    try:
        if len(sys.argv)==3:outer(*sys.argv[1:])
        elif len(sys.argv)==4:child(int(sys.argv[3]),*sys.argv[1:3])
        else:raise ValueError()
    except BaseException:
        print('HOLD',now(),flush=True)
        sys.exit(41)
