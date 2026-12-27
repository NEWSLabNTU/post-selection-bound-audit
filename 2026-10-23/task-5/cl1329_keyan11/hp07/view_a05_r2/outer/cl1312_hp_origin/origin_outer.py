"""Source for the existing 241 operator. No CLI, connection, ticket creation or retry.
This library is outside the reviewed 50. The trusted caller authenticates the site
binding independently of admission and keeps the original domain active throughout.
The existing operator owns bwrap and the sole temporary control channel.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys
import time
import zipfile

RUN='HP07-a05'
HOME=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
CODE=HOME/'HP07-a05.code'
BASE=HOME/'pair1303_a05'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
MANIFEST='81a5cb827c220daee17edfe94954205d50668fe0e8ffa6da50d61476340f49fe'
TREE='735b0eb196ea56028fc1606a30439dabf2daf5efb0d1809d52a098ff1fd6684b'
OBJECTS='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef'
BUNDLE='d240812eb5cc16e02523a50fe8ca228fc0ebbf4ab67c82a4ac4cfa9b63d48e8f'
LINK='6e559df885ca4995891ffb78ff1fe8f92cba0276fef58719eefb41b5b5783af3'
GRANT='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
REQUEST='12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672'
REVIEWS=['e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485',
         'c9e5cfeaf6bcc8a7168a962d78fbefa6e25d830e3e0a854cb11c8097eed92d96',
         'db8ff696a2d90b56a193d62da53a892664e5f72d65c9990e8508de1f46f4ffae']
EVIDENCE={'technical_review','pc_prelog','origin_admission','mtr_accept_release',
          'bytes_decision','lifetime_decision','original_domain'}
PLANNED=set('models_cpu cpu_scratch ipc_extra unpack_peak libs_and_sandbox features_policy '
            'plan_objects digest_work parent_recompute other_and_reserve'.split())
BUDGET={'planned':PLANNED, 'cpu_h':{'6','7','8'},'process_allowance':{'6','7','8'},
        'gpu':{'model','contexts','workspace','inputs_outputs','reserve'}}
ENV={'PATH':str(Path(PY).parent)+':/usr/bin:/bin','LANG':'C.UTF-8','HOME':'/tmp',
     'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor','XDG_CACHE_HOME':'/tmp/xdg','TORCH_HOME':'/tmp/torch','MPLCONFIGDIR':'/tmp/mpl',
     'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1',
     'CUDA_VISIBLE_DEVICES':'0','CUDA_DEVICE_ORDER':'PCI_BUS_ID','CUBLAS_WORKSPACE_CONFIG':':4096:8'}
def need(x):
    if not x: raise RuntimeError('HOLD')
def sha(data):
    return hashlib.sha256(data).hexdigest()
def wire(o):
    return (json.dumps(o,separators=(',',':'),allow_nan=False)+'\n').encode()
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def decode(data):
    return json.loads(data,object_pairs_hook=unique)
def digest(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and int(x,16)>0)
def positive(x):
    need(type(x) is int and x>0)
def budget(b,quota):
    need(set(b)==set(BUDGET))
    for k,fields in BUDGET.items():
        need(set(b[k])==fields)
        for v in b[k].values(): positive(v)
    need(set(quota)=={'memory_headroom','gpu_headroom','disk_headroom','process_headroom'})
    for k in ('memory_headroom','gpu_headroom','disk_headroom'): positive(quota[k])
    need(set(quota['process_headroom'])==BUDGET['cpu_h'])
    for s in b['cpu_h']:
        cap=quota['process_headroom'][s]
        positive(cap)
        need(cap>=b['process_allowance'][s]>b['cpu_h'][s])
    minimum=74832956439+sum(b['planned'].values())+sum(b['cpu_h'].values())
    need(quota['memory_headroom']>minimum and quota['disk_headroom']>=2**31)
    need(quota['gpu_headroom']>sum(b['gpu'].values()))
    return minimum

LIFETIME_DECISION='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd'
BYTES_DECISION='2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c'
def binding(raw,site):
    # site comes from the operator's verified records, never from the code archive
    # or a self-declaration by the entry. Digests do not verify evidence semantics.
    need(type(raw) is bytes and 0<len(raw)<=1048576)
    need(site['target']=='241' and site['run']==RUN and site['reviews'][:3]==REVIEWS and len(site['reviews'])==4)
    digest(site['reviews'][3])
    need(site['reviews'][3] not in REVIEWS)
    need(site['admission_sha256']==sha(raw) and site['manifest']==MANIFEST)
    need(site['state']=='ACTIVE_ONCE' and site['objects_sha256']==OBJECTS)
    for k in ('python_sha256','admission_sha256','quota_basis','runtime_basis','domain_basis'):
        digest(site[k])
    r=decode(raw)
    fixed=dict(entry=str(CODE),manifest=MANIFEST,run=RUN,grant=GRANT,tree=TREE,
               scope='AutoBot-unlabelled-pair-full-menu',authority=REQUEST,
               python=PY,phases=['H','pair'],operations=['cpu_once','gpu0_once'])
    need(set(r)==set(fixed)|{'host','uid','objects','evidence','python_sha256','budget'})
    need(all(r[k]==v for k,v in fixed.items()))
    positive(r['uid'])
    need(all(r[k]==site[k] for k in ('host','uid','python_sha256','evidence','budget')))
    need(set(r['evidence'])==EVIDENCE)
    need(r['evidence']['lifetime_decision']==LIFETIME_DECISION)
    need(r['evidence']['bytes_decision']==BYTES_DECISION)
    for h in r['evidence'].values():digest(h)
    need(sha(wire(r['objects']))==OBJECTS)
    return budget(r['budget'],site['quota'])

def current(site):
    need(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==site['uid']!=0 and socket.gethostname()==site['host'])
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==site['boot'])
    for k in ('valid_from_ns','valid_until_ns'):positive(site[k])
    need(site['valid_from_ns']<=time.time_ns()<site['valid_until_ns'])

def private(path):
    need(path.resolve(strict=True)==path)
    s=path.stat()
    need(stat.S_ISDIR(s.st_mode) and s.st_uid==os.geteuid() and stat.S_IMODE(s.st_mode)==0o700)
def syncdir(path):
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(path,data):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_NOFOLLOW|os.O_EXCL,0o400)
    with os.fdopen(fd,'wb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(f.fileno())
    syncdir(path.parent)
def private_prefix():
    u='/usr/bin/unshare'
    need(sha(Path(u).read_bytes())=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
    return [u,'--user','--map-current-user','--mount','--propagation','private','--']

def check_payload(blob):
    private_prefix()
    need(type(blob) is bytes and sha(blob)==BUNDLE)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        m=z.read('files.json')
        need(sha(m)==MANIFEST)
        files=decode(m)
        need(len(files)==53 and sha(wire(sorted(files.items())))==TREE)
        need(len(z.namelist())==54 and set(z.namelist())==set(files)|{'files.json'})
        payload={'files.json':m}
        for name,h in files.items():
            need(re.fullmatch(r'[a-zA-Z0-9_./]+',name) and not name.startswith('/'))
            need(not {'','.','..'}.intersection(name.split('/')))
            data=z.read(name)
            need(sha(data)==h)
            payload[name]=data
        return payload

def stage(blob,raw,site):
    """Future installation under externally exclusive custody, never reuse a partial tree."""
    binding(raw,site)
    current(site)
    payload=check_payload(blob)
    payload['admission.json']=raw
    private(HOME)
    os.umask(0o077)
    CODE.mkdir(mode=0o700)
    syncdir(HOME)
    # BASE can be an authenticated existing empty private root. Never create the run leaf.
    if not os.path.lexists(BASE):
        BASE.mkdir(mode=0o700)
        syncdir(HOME)
    private(BASE)
    need(not any(BASE.iterdir()))
    for name,data in payload.items():
        p=CODE/name
        p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        private(p.parent)
        put(p,data)
    for directory in sorted({a for name in payload for a in (CODE/name).parents
                             if a==CODE or CODE in a.parents},key=lambda p:-len(p.parts)):
        syncdir(directory)
    return MANIFEST,sha(raw)

def live(raw,site):
    minimum=binding(raw,site)
    current(site)
    private(CODE)
    private(BASE)
    need(not any(BASE.iterdir()))
    exe=Path(PY).resolve(strict=True)
    need(sha(exe.read_bytes())==site['python_sha256'])
    need((CODE/'admission.json').read_bytes()==raw)
    manifest=(CODE/'files.json').read_bytes()
    need(sha(manifest)==MANIFEST)
    for rel,h in decode(manifest).items():
        path=CODE/rel
        need(path.resolve(strict=True)==path and CODE in path.parents)
        st=path.stat()
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid())
        need(sha(path.read_bytes())==h)
    # Read-only mounts and scratch are checked in entry and by the outer via procfs.
    avail=next(int(x.split()[1])*1024 for x in Path('/proc/meminfo').read_text().splitlines()
               if x.startswith('MemAvailable:'))
    disk=os.statvfs(BASE)
    need(avail>minimum and disk.f_bavail*disk.f_frsize>=2**31)
    current(site)

def invoke(raw,site):
    """Original operator, outside the guest. All exceptions lock this number."""
    import resource,types,socket
    live(raw,site)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    # Exclusive original-domain latch. The controller creates BASE/RUN itself.
    put(BASE/(RUN+'.start'),wire([RUN,MANIFEST,sha(raw),os.getpid(),time.time_ns()]))
    argv=[PY,'-I','-B',str(CODE/'entry.py'),MANIFEST,sha(raw)]
    current(site)
    data=(CODE/'hp07_fd.py').read_bytes()
    need(sha(data)==LINK)
    bridge=types.ModuleType('hp07_fd')
    exec(compile(data,'hp07_fd.py','exec',dont_inherit=True),bridge.__dict__)
    record=decode(raw)
    args=private_prefix()+bridge.sandbox(record,ENV,argv)
    def event(name,fields):
        put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))
    host,peer=bridge.channel()
    current(site)
    with host,peer,subprocess.Popen(args,stdin=peer,stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},
                          close_fds=True,shell=False,umask=0o077) as proc:
        peer.close()
        parent=None
        host_line=0
        try:
            parent=bridge.supervise(host,record,sha(raw),event)
        except BaseException as exc:
            tb=exc.__traceback__
            while tb is not None:
                code=tb.tb_frame.f_code
                if code.co_filename=='hp07_fd.py' and code.co_name in ('supervise','receive','endpoint','mounts','born','history'):
                    host_line=tb.tb_lineno
                tb=tb.tb_next
            # Drop the one channel and preserve actual terminal status. No retry.
            host.close()
        buf=bytearray()
        overflow=False
        while True:
            part=proc.stdout.read(256)
            if not part:break
            if len(buf)+len(part)>128:overflow=True
            elif not overflow:buf.extend(part)
        rc=proc.wait()
        match=re.fullmatch(rb'HP07-a05 PENDING_PC ([0-9a-f]{64})\n',bytes(buf))
        proof=match[1].decode('ascii') if parent is not None and rc==0 and match and not overflow else None
        put(BASE/(RUN+'.exit'),wire([RUN,parent,proc.pid,rc,proof,time.time_ns()]))
        if parent is None and rc==80:
            loc=None if overflow else re.fullmatch(rb'PRE (entry|bridge) ([1-9][0-9]{0,2})',bytes(buf))
            point=None if loc is None else [loc[1].decode('ascii'),int(loc[2])]
            event('pre_failure',[host_line,point])
    return dict(run=RUN,pid=parent,wrapper=proc.pid,exit=rc,status='PENDING_PC' if proof else 'LOCK',proof=proof)
