"""Restricted projection. No job, model or inputs. One identity read after preconditions."""
import hashlib,json,os,re,socket,stat,subprocess,sys
from pathlib import Path
UID=1000090
A=Path('/var/tmp/thsxw_mtr_womd07_139_20261210')
ENV=Path('/home/thsxw/MT139-CL1311-08-a01/code/env.sha256')
F=Path('/mnt/wd/thsxw/MT139-CL1311-08-a01/hot/formal/RUN_IDENTITY.json')
FP='00291c7ae09c1d60bcb75ce437beae851c48ae293fc8e6ba1a9399978baa36ea'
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
def run():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.argv==['-'])
    pins={}
    for n,line in enumerate(take(ENV,True).decode().splitlines(),1):
        h,key=line.split('  ')
        p=Path(key)
        if p.parent!=Path("/var/tmp/thsxw_mtr_womd08_139_20261212") and not any(q in p.parents for q in (A/'full_inputs',A/'runtime',A/'shared')):continue
        need(key not in pins);pins[key]=n,h
    need(len(pins)==20729)
    root=ENV.parent.parent
    rec=root/'formal.json'
    need(rec.resolve(strict=True)==rec and rec.stat().st_uid==UID and rec.is_file())
    data=rec.read_bytes()
    need(sha(data)=='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')
    z=json.loads(data)
    need(z['pins']['RUN_IDENTITY.json']==FP and z['counts']==[5858,3150786] and [x['rc'] for x in z['stages']]==[0,0])
    for d in (F.parent.parent,F.parent):
        need(d.resolve(strict=True)==d and d.stat().st_uid==UID and d.is_dir() and not d.stat().st_mode&0o022)
    expected=json.loads(take(F,True))['runtime_start']['libraries']
    need(type(expected) is dict and expected)
    rows={}
    for key,h in sorted(expected.items()):
        p=Path(key)
        need(p.is_absolute() and re.search(r'\.so(?:\.|$)',p.name) and re.fullmatch('[a-f0-9]{64}',h))
        n,pin=pins.get(key,(0,None))
        allowed=(n and any(q in p.parents for q in (A/'runtime',A/'shared'))) or any(q in p.parents for q in
                 (Path('/usr/lib'),Path('/usr/lib64'),Path('/lib'),Path('/lib64'))) or str(p).startswith('/usr/local/cuda')
        if allowed:
            real=take(p)
            result='same' if real==h and (not n or pin==h) else 'different'
        else:result='outside'
        group='nss_sss' if p.name.startswith('libnss_sss.so') else category(p)
        tag='.'.join((group,'pinned' if n else 'unlisted',result))
        item=rows.setdefault(tag,dict(count=0,lines=[]))
        item['count']+=1
        if n and result!='same':item['lines'].append(n)
    return rows
if __name__=='__main__':
    try:print(json.dumps(run(),sort_keys=True,separators=(',',':')))
    except BaseException:sys.exit(47)
