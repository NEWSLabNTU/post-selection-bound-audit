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
def mapping():
    py=A/'runtime/bin/python'
    need(py.resolve(strict=True)==py.with_name('python3.10'))
    need(take(py.resolve())=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    env=dict(PATH='/usr/bin:/bin',HOME='/home/thsxw',LC_ALL='C.UTF-8',PYTHONNOUSERSITE='1',
             PYTHONHASHSEED='20261007',CUDA_VISIBLE_DEVICES='',CUDA_DEVICE_ORDER='PCI_BUS_ID',
             CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')
    src="""import os,sys,importlib
sys.path=[p for p in sys.path if p]
from pathlib import Path
import csv,hashlib,importlib,io,json,os,re,socket,sys,time
import numpy as np
import importlib.util,stat,subprocess,resource
from types import SimpleNamespace
import argparse,io,json,os,platform,sys,time
from datetime import datetime,timezone
import torch
if torch.cuda.is_initialized() or str(torch.__version__)!='2.11.0+cu128':raise ValueError
paths=set()
for line in Path('/proc/self/maps').read_text().splitlines():
    f=line.split(maxsplit=5)
    if len(f)!=6 or not f[-1].startswith('/') or not re.search(r'\\.so(?:\\.|$| )',Path(f[-1]).name):continue
    s=os.stat(f[-1])
    if int(f[4])!=s.st_ino or tuple(int(x,16) for x in f[3].split(':'))!=(os.major(s.st_dev),os.minor(s.st_dev)):raise ValueError
    paths.add(f[-1])
print(json.dumps(sorted(paths)))
"""
    r=subprocess.run([str(py),'-Bsu','-c',src],cwd='/',env=env,stdin=subprocess.DEVNULL,
                     stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    need(r.returncode==0)
    z=set(json.loads(r.stdout));need(z)
    return z
def category(p):
    if A/'shared' in p.parents:return 'project_extension'
    if A/'runtime' in p.parents:
        if '/lib-dynload/' in str(p):return 'stdlib'
        if '/site-packages/' in str(p):return 'package'
        return 'runtime'
    if p.name.startswith(('libcuda','libnvidia','libnv','libcudnn')):return 'driver_cuda'
    return 'system_other'
def project(active,expected,index):
    need(type(expected) is dict and expected)
    rows={}
    for key in sorted(set(expected)|active):
        p=Path(key)
        need(p.is_absolute() and re.search(r'\.so(?:\.|$)',p.name))
        state='common' if key in active and key in expected else ('reference_only' if key in expected else 'import_only')
        n,h=index.get(key,(0,None))
        e=expected.get(key)
        if e is not None:need(re.fullmatch('[a-f0-9]{64}',e))
        group=category(p)
        allowed=(n and any(q in p.parents for q in (A/'runtime',A/'shared'))) or any(q in p.parents for q in
                 (Path('/usr/lib'),Path('/usr/lib64'),Path('/lib'),Path('/lib64'))) or str(p).startswith('/usr/local/cuda')
        if allowed:
            real=take(p)
            match='same' if (not e or real==e) and (not h or real==h) else 'different'
        else:match='outside'
        pin='unlisted' if not n else ('pin_diff' if e and h!=e else 'pinned')
        tag='.'.join((state,group,pin,match))
        item=rows.setdefault(tag,dict(count=0,lines=[]))
        item['count']+=1
        if n and (state!='common' or match!='same'):item['lines'].append(n)
    return rows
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
    active=mapping()
    for d in (F.parent.parent,F.parent):
        need(d.resolve(strict=True)==d and d.stat().st_uid==UID and d.is_dir() and not d.stat().st_mode&0o022)
    expected=json.loads(take(F,True))['runtime_start']['libraries']
    return project(active,expected,pins)
if __name__=='__main__':
    try:print(json.dumps(run(),sort_keys=True,separators=(',',':')))
    except BaseException:sys.exit(47)
