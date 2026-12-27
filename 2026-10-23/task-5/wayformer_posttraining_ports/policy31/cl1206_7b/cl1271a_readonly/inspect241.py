"""Independent 241 precheck. Reads administrative bytes and package metadata."""
import datetime,hashlib,importlib.metadata as md,json,os,re,socket,stat,sys
from pathlib import Path as P
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='microseconds')
def log(event,**kw):print(json.dumps(dict(at=now(),event=event,**kw),separators=(',',':')),flush=True)
def need(ok,tag):
    if not ok:
        log('STOP',reason=str(tag))
        raise SystemExit(1)
B=P('/home/thsxw/cl788/wf1206')
A=B/'authority'
R=B/'runs'
cfg=json.loads(sys.argv[1])
uid=os.getuid()
host=socket.gethostname()
need(host=='newslab-server-241' and uid==cfg['root']['uid'],'host or uid')
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize,'flags')
log('host',name=host,uid=uid,flags=str(sys.flags),triples=cfg['triples'])
def directories():
    for p,ref in zip((B,A,R),[cfg['root']]+cfg['parents']):
        need(str(p)==ref['path'] and p.resolve(strict=True)==p,p)
        s=p.lstat()
        need(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==uid and [s.st_dev,s.st_ino]==ref['identity'],p)
        log('directory',path=str(p),identity=ref['identity'],mode='0700')
    with os.scandir(R) as it:need(next(it,None) is None,'runs not empty')
    log('runs_empty',empty=True)
directories()
seen=set()
def read(p,h):
    need(re.fullmatch('[0-9a-f]{64}',h) and str(p) in cfg['files'] and p.resolve(strict=True)==p,p)
    pin=cfg['files'][str(p)]
    need(h==pin[0],p)
    with p.open('rb') as f:
        s=os.fstat(f.fileno())
        need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600 and [s.st_size,s.st_dev,s.st_ino]==pin[1:],p)
        raw=f.read()
    actual=sha(raw)
    need(actual==h and len(raw)==s.st_size and os.path.samestat(s,p.lstat()),p)
    seen.add(str(p))
    log('file',path=str(p),sha256=actual,size=s.st_size,mode='0600',dev=s.st_dev,inode=s.st_ino)
    return raw
def runtime(t):
    exe,ver,h=t['python']
    need(t['python']==cfg['python'] and exe==sys.executable and sys.version==ver,'python identity')
    env=P(exe).parent.parent
    target=P(exe).resolve(strict=True)
    need(target==env/'bin/python3.10' and sha(target.read_bytes())==h,'python digest')
    log('interpreter',executable=exe,version=ver,digest=h,resolved=str(target))
    lib=env/'lib/python3.10'
    site=lib/'site-packages'
    need(site.resolve(strict=True)==site,'site')
    packages=[]
    for dist in sorted(md.distributions(path=[str(site)]),key=lambda x:str(x._path)):
        p=dist._path
        need(p.resolve(strict=True).is_relative_to(lib),p)
        for n in ('METADATA','PKG-INFO','RECORD'):
            need((p/n).resolve().is_relative_to(lib),p/n)
        r=p/'RECORD'
        row=[dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None]
        i=len(packages)
        need(i<len(t['packages']) and t['packages'][i]==row,'package '+str(i))
        packages.append(row)
    need(packages==t['packages'],'package set')
    log('packages',count=len(packages),ordered=packages)
need(len(cfg['triples'])==len(cfg['links'])==3,'arg rows')
for args,link in zip(cfg['triples'],cfg['links']):
    need(len(args)==3,'argument count')
    key,sign,owner=args
    seed=int(key)
    need(seed in (20261006,20261007,20261008) and str(seed)==key and seed==link['seed'],'seed')
    log('args',args=args)
    t=json.loads(read(B/'sign.json',sign))
    read(B/'launch241.py',t['launcher'])
    read(B/'code/launch/blindfit_launch.sh',t['shell'])
    runtime(t)
    d=t['systems'][key]
    need(all(d[k]==link[k] for k in ('binding','manifest','plan','unlock','release')),'binding pins')
    b=json.loads(read(B/(key+'.json'),d['binding']))
    need(len(b['code'])==43 and set(b['code'])==set(cfg['order']),'code set')
    measured=[]
    for name in cfg['order']:
        p=B/'code'/name
        need(p.is_relative_to(B/'code') and '..' not in p.parts,p)
        measured.append(sha(read(p,b['code'][name]))+'  '+name+'\n')
    manifest=sha(''.join(measured).encode())
    need(manifest==d['manifest']==cfg['manifest_sha256'],'manifest')
    lab=b['labels']
    need(b['mode']=='real' and b['system']==seed and lab['kind']=='real' and b['runtime']['device']=='cpu','mode')
    need(lab['release_path']==str(A/(key+'.release.json')) and lab['unlock_path']==str(A/(key+'.unlock.json')) and lab['unlock_sha256']==d['unlock'],'authority links')
    rel=json.loads(read(P(lab['release_path']),d['release']))
    u=json.loads(read(P(lab['unlock_path']),d['unlock']))
    need(u['registration_path']==str(B/'plan.md'),'plan path')
    read(B/'plan.md',d['plan'])
    need(u['seed']==seed and u['purpose']=='scoring' and u['registration_sha256']==d['plan'] and u['draft'] is False and u['phrase']=='DEV-UNBLIND:scoring:'+d['plan'],'unlock')
    need(rel==dict(schema='cl449-release-v1',system=seed,binding_sha256=d['binding'],code_manifest_sha256=manifest,phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,d['binding'])),'release')
    attempt='wf%d_a01'%seed
    a=json.loads(read(A/(key+'.owner.json'),owner))
    need(a['owner'] and a['signed_at'] and a['scope']=='CL1206_DEV_BLIND_FIT_ONLY' and a==dict(cfg['source'],seed=seed,attempt=attempt,binding=d['binding'],release=d['release'],sign_sha256=sign),'approval')
    need(attempt==link['attempt'] and owner==link['owner_sha256'] and sign==link['sign_sha256'] and b['run_root']==str(R/key)==link['root'],'run root or approval link')
    log('binding',link=link,code_count=len(measured),manifest=manifest,approval=True)
need(seen==set(cfg['files']),'coverage')
directories()
log('complete',unique_files=len(seen),seeds=len(cfg['triples']),launch=False)
