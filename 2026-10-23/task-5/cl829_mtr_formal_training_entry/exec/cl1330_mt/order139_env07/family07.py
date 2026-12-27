"""Restricted projection. No job, model or inputs. One identity read after preconditions."""
import hashlib,json,os,re,socket,stat,subprocess,sys
from pathlib import Path
UID=1000090
A=Path('/var/tmp/thsxw_mtr_womd07_139_20261210')
ENV=Path('/home/thsxw/MT139-CL1311-07-a01/code/env.sha256')
F=Path('/var/tmp/MT139-CL1311-07-a01/formal/RUN_IDENTITY.json')
FP='b7ff3ed8c5df54e0e9172196a8f8ebcd4b86e2b50f34211b7c4e0b6ae0d0857a'
EP='a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(v):
    if not v:raise ValueError
def stamp(s):
    return s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns
def checkfile(p):
    need(p.resolve(strict=True)==p)
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_size>0)
    if p in (F,ENV):need(s.st_uid==UID and s.st_nlink==1 and s.st_mode&0o022==0)
    return stamp(s)
def take(p,identity=False):
    a=checkfile(p)
    with os.fdopen(os.open(p,os.O_NOFOLLOW|os.O_RDONLY|os.O_NONBLOCK),'rb') as f:
        need(a==stamp(os.fstat(f.fileno())))
        if identity:
            need(p in (F,ENV))
            raw=f.read()
            need(len(raw)==a[5] and sha(raw)==(FP if p==F else EP))
        else:
            h=hashlib.sha256()
            for b in iter(lambda:f.read(1048576),b''):h.update(b)
            raw=h.hexdigest()
        need(a==stamp(os.fstat(f.fileno()))==checkfile(p))
    return raw
def category(p):
    if A/'shared' in p.parents:return 'project_extension'
    if A/'runtime' in p.parents:
        if '/lib-dynload/' in str(p):return 'stdlib'
        if '/site-packages/' in str(p):return 'package'
        return 'runtime'
    if p.name.startswith(('libcuda','libnvidia','libnv','libcudnn')):return 'driver_cuda'
    return 'system_other'
def package(p):
    def query(*args):
        r=subprocess.run(['/usr/bin/dpkg-query',*args],env={'LC_ALL':'C','PATH':'/usr/bin:/bin'},
                         stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=8)
        return r.stdout.decode().splitlines() if r.returncode==0 else []
    options=[str(p)]
    if str(p).startswith('/usr/lib/'):options.append(str(p)[4:])
    for name in options:
        for value in query('-S',name):
            pkg,sep,f=value.partition(': ')
            if sep and name==f and re.fullmatch(r'[a-z0-9][a-z0-9.+:-]*',pkg):
                version=query('-W','-f=$'+'{Version}',pkg)
                if len(version)==1 and re.fullmatch(r'[0-9A-Za-z.+:~_-]{1,90}',version[0]):
                    return pkg,version[0]
    return 'unknown','unknown'
def run():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.argv==['-'])
    pins={}
    for n,line in enumerate(take(ENV,True).decode().splitlines(),1):
        h,key=line.split('  ')
        p=Path(key)
        if p.parent!=A and not any(q in p.parents for q in (A/'full_inputs',A/'runtime',A/'shared')):continue
        need(key not in pins);pins[key]=n,h
    need(len(pins)==20728)
    for d in (F.parent.parent,F.parent):
        need(d.resolve(strict=True)==d and d.stat().st_uid==UID and d.is_dir() and not d.stat().st_mode&0o022)
    libs=json.loads(take(F,True))['runtime_start']['libraries']
    need(len(libs)==336)
    expected={Path(k):v for k,v in libs.items() if k not in pins and category(Path(k))=='system_other'}
    need(len(expected)==23)
    actual={}
    for p,h in expected.items():
        need(any(d in p.parents for d in map(Path,('/usr/lib','/usr/lib64','/lib','/lib64'))) or str(p).startswith('/usr/local/cuda'))
        need(re.fullmatch(r'[A-Za-z0-9_./+-]+',str(p)) and re.search(r'\.so(?:\.|$)',p.name))
        actual[p]=take(p)
    target,=[p for p in actual if actual[p]!=expected[p]]
    family=target.name.partition('.so')[0]
    need(re.fullmatch(r'[a-zA-Z0-9_.+-]{1,100}',family))
    pkg,version=package(target)
    return dict(family=family,package=pkg,version=version,same=False,
                known_copy_in_named_system_set=expected[target] in actual.values(),
                registered_sha=expected[target],current_sha=actual[target])
if __name__=='__main__':
    try:print(json.dumps(run(),sort_keys=True,separators=(',',':')))
    except BaseException:sys.exit(47)
