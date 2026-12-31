"""No CLI. Terminal deployment is a separate decision. Never extract untrusted names."""
from pathlib import Path
from hashlib import sha256
from io import BytesIO
import os,stat,re,zipfile

BILL='82ffa2eb66e3a7c51d21d56bc95e9cff9f354f5975619998652e8dfa4c66cf8d'
HOME=Path('/home/thsxw')
NEW='P12_ND_29O01'
def need(x,k):
    if not x:raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def valid(n):
    need(re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)+\.py',n) is not None,'path')
def split(bill):
    need(h(bill)==BILL,'bill')
    soft,private={},{}
    for row in bill.decode('ascii').splitlines():
        lane,stage,key,pin=row.split('\t')
        valid(key)
        need(key not in soft and key not in private,'duplicate')
        (soft if lane=='software' else private)[key]=pin
    need(len(soft)==60 and len(private)==5,'count')
    return soft,private
def build(t,bill):
    soft,_=split(bill)
    buf=BytesIO()
    with zipfile.ZipFile(buf,'w') as z:
        for n,pin in sorted(soft.items()):
            src=t/n
            need(src.resolve()==src,'alias')
            raw=src.read_bytes()
            need(h(raw)==pin,'source')
            i=zipfile.ZipInfo('t5/'+n)
            i.create_system=3
            i.external_attr=0o100600<<16
            z.writestr(i,raw)
    return buf.getvalue()
def verify(blob,bill,pin):
    need(h(blob)==pin,'archive')
    soft,_=split(bill)
    result={}
    with zipfile.ZipFile(BytesIO(blob)) as z:
        for i in z.infolist():
            n=i.filename
            valid(n)
            need(n.startswith('t5/') and n not in result and n[3:] in soft and
                 i.external_attr>>16==0o100600 and i.compress_type==0,'member')
            raw=z.read(i)
            need(h(raw)==soft[n[3:]],'payload')
            result[n]=raw
    need(len(result)==len(soft),'incomplete')
    return result

def write_new(root,files):
    for n in files:valid(n)
    root.mkdir(mode=0o700,exist_ok=False)
    dirs={root}
    for key,raw in files.items():
        dst=root/key
        for d in reversed(dst.parents):
            if d.parent in dirs and d not in dirs:
                d.mkdir(mode=0o700,exist_ok=False)
                dirs.add(d)
        need(dst.parent in dirs and dst.resolve()==dst,'parent')
        with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_BINARY if hasattr(os,'O_BINARY')
                              else os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600),'wb') as out:
            need(out.write(raw)==len(raw),'short')
        need(dst.read_bytes()==raw,'readback')
    if os.name=='posix':
        for p in list(dirs)+[root/k for k in files]:
            confirm(p,p in dirs)
def confirm(p,d):
    s=p.lstat()
    need(p.resolve()==p and s.st_uid==os.getuid() and
         s.st_mode==(stat.S_IFDIR|0o700 if d else stat.S_IFREG|0o600) and (d or s.st_nlink==1),'mode')
def install(blob,bill,approved_pin):
    """Only called inside an authenticated original installation order."""
    files=verify(blob,bill,approved_pin)
    need(os.name=='posix' and os.getuid()!=0 and os.getuid()==os.geteuid(),'uid')
    for d in (HOME.parent,HOME):
        s=d.lstat()
        need(d.resolve()==d and stat.S_ISDIR(s.st_mode) and not s.st_mode&0o022
             and s.st_uid==(0 if d==HOME.parent else os.getuid()),'home')
    write_new(HOME/NEW,files)
    return len(files)
