set -eu
umask 077
date -Is
/usr/bin/python3 -IBS -u - "$@" <<'PY'
import os,sys,stat,socket,pwd,hashlib,json,subprocess,time
from pathlib import Path
def need(x):
 if not x: raise RuntimeError('HOLD')
uid=os.getuid()
need(uid==os.geteuid()==1000090 and pwd.getpwuid(uid).pw_name=='thsxw' and socket.gethostname()=='newslab-118-server')
H=Path('/home/thsxw')
D=Path('/mnt/renegade/thsxw')
A=D/'cl1322_d_private'
def directory(p,dev):
 a=p.lstat()
 need(p.resolve(strict=True)==p and stat.S_ISDIR(a.st_mode) and a.st_uid==uid and a.st_dev==dev and a.st_mode&2==0)
 return (a.st_dev,a.st_ino)
dev=H.stat().st_dev;dest=D.stat().st_dev
need(dev!=dest)
directory(H,dev);directory(D,dest)
def met(p,d):
 a=p.lstat()
 need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_uid==uid and
      a.st_dev==d and a.st_mode&0o7002==0 and not os.listxattr(p,follow_symlinks=False))
 return dict(dev=d,ino=a.st_ino,size=a.st_size,allocated=512*a.st_blocks,uid=a.st_uid,gid=a.st_gid,
             mode=stat.S_IMODE(a.st_mode),atime=a.st_atime_ns,mtime=a.st_mtime_ns,ctime=a.st_ctime_ns)
def inactive(paths):
 for i in range(0,len(paths),80):
  p=subprocess.run(['/usr/bin/fuser','-s',*map(str,paths[i:i+80])],capture_output=True,timeout=15)
  need(p.returncode==1 and not p.stdout and not p.stderr)
def room():
 row=[]
 for p in (H,D):
  f=os.statvfs(p);need(f.f_frsize==4096)
  row.append(f.f_bavail*f.f_frsize)
 print('FREE',time.time_ns(),*row)
 return row
def readhash(p,out=None):
 h=hashlib.sha256()
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NOATIME),'rb') as src:
  while True:
   b=src.read(1048576)
   if not b:break
   h.update(b)
   if out:need(out.write(b)==len(b))
 return h.hexdigest()
import ctypes,errno,json,os,pwd,socket,stat,subprocess
from pathlib import Path
PARENTS={'newslab-118-server':[('/home/thsxw','/dev/nvme0n1p2'),('/mnt/renegade/thsxw','/dev/nvme1n1p1')],
         'newslab-server-241':[('/home/thsxw/womd_recv_v1','/dev/sdb1')]}
def volume(p,device):
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',p],text=True).split()
    path=Path(p)
    a=path.stat()
    mount=(path.resolve(strict=True)==path and stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid()
           and dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
           and os.access(p,os.W_OK|os.X_OK) and a.st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(p)
    expected=[[-1,'ESRCH'],[-1,'ESRCH']]
    return dict(path=p,device=dev,fs=fs,options=opts,mount=mount,observed=result,expected=expected,
                site_criterion=mount and result==expected,available=v.f_bavail*v.f_frsize,
                free_inodes=v.f_favail,block=v.f_frsize)

import tarfile,io
need(sys.argv[1:]==['CL1322_dense_cold'])
M=H/'labdrive_home'
P=M/'CL1313_private.ZJKolBez'
N=P/'CL1322_dense_cold'
directory(A,dest)
need(stat.S_IMODE(A.stat().st_mode)==0o700)
def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
def site(created):
 need(hashlib.sha256(col('SOURCE')).hexdigest()=='584ff93215d598bd3f4c3893e25355c9f6a7de929b6522ad620f37fba7aa5097')
 need(col('FSTYPE')==b'fuse.sshfs' and col('TARGET')==os.fsencode(M))
 opts=col('OPTIONS').split(b',')
 need(b'rw' in opts and b'allow_other' not in opts)
 for p in ([M,P,N] if created else [M,P]):
  need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==uid and p.stat().st_dev==M.stat().st_dev and os.access(p,7))
 f=os.statvfs(P)
 print('NAS',f.f_frsize*f.f_bavail,'inodes_reported',f.f_favail)
 need(f.f_frsize*f.f_bavail>1052420000000+3000000000)
 for p,dv in [(H,'/dev/nvme0n1p2'),(D,'/dev/nvme1n1p1')]:
  v=volume(str(p),dv)
  print(p,'ext4_quota',v['site_criterion'],v['block'],v['free_inodes'])
  need(v['site_criterion'] and v['block']==4096 and v['free_inodes']>6000)
 return room()
pins={
 'ref.restore.json':'cb6f95e9aae3d925a7d5ef4f6b57c93f0c9a6fe85373d1bf4ab20c8dddea7544',
 'ref.receipt.json':'10edec558ab4847106330977021037f127f7ab4182497d475654fad9a39cd22e',
 'rehearsal.restore.json':'51391cae70a850cba5cef11e3759ccea694cb9223250bbf6e1e233c8becee960',
 'rehearsal.receipt.json':'630ed28121b73835c451a66a6def83699603e737d4cd799bf6689f5aed061ace'}
before=site(False)
need(not os.path.lexists(N))
docs={};items={};dirs={};rel={}
for name,digest in pins.items():
 p=A/name
 met(p,dest)
 need(readhash(p)==digest)
 docs[name]=p.read_bytes()
 need(hashlib.sha256(docs[name]).hexdigest()==digest)
for batch,count,root in [('ref',3,'dense_x118_20261211/ref'),('rehearsal',1463,'dense_checks118_20261214')]:
 receipt=json.loads(docs[batch+'.receipt.json'])
 need(receipt['map_sha']==pins[batch+'.restore.json'] and receipt['files']==count)
 mp=json.loads(docs[batch+'.restore.json'])
 need(mp['host']==socket.gethostname() and len(mp['mapping'])==count)
 for rec in mp['mapping']:
  p=Path(rec['retained']);r=p.relative_to(A)
  need('..' not in r.parts and str(r).startswith(root+'/') and str(H/r)==rec['original'] and p not in items)
  for q in p.parents:
   if q==A:break
   dirs[q]=directory(q,dest)
  need(met(p,dest)==rec['copy'] and os.access(p.parent,3))
  need(all(rec['copy'][k]==rec['source'][k] for k in ('size','uid','gid','atime','mtime','mode')))
  items[p]=rec
  rel[p]='files/'+r.as_posix()
need(len(items)==1466 and len(set(rel.values()))==1466)
inactive(list(dirs)+list(items))
restore=b"""CL1322 cold only. Keep both maps and receipts. The digest in the 118 operator record is authoritative.
Check archive SHA256, then the four manifest SHA256s against that record. Accept only the exact ordered
regular members in those maps, with matching sizes, modes, uid/gid, nanosecond mtimes and SHA256s.
files/<relative> maps to original /home/thsxw/<relative>, via retained /mnt/renegade/thsxw/cl1322_d_private/<relative>.
Restore only under separate authorization. Use a private fresh stage, no symlinks/links, no overwrite.
For each original use the source attributes in the matching restore.json; restore gid, mode, atime and mtime ns,
fsync files and parents and rehash independently. Retain original directories and restore the recorded rehearsal
parent attributes bottom up if needed. Original inodes and ctimes are provenance only. Do not reactivate jobs.
"""
docs['RESTORE.txt']=restore
class HashIO:
 def __init__(self,f):
  self.f=f;self.h=hashlib.sha256();self.n=0
 def write(self,b):
  n=self.f.write(b);need(n==len(b));self.h.update(b);self.n+=n;return n
 def read(self,n):
  b=self.f.read(n);self.h.update(b);self.n+=len(b);return b
def digest_member(f):
 h=hashlib.sha256()
 while True:
  b=f.read(1048576)
  if not b:break
  h.update(b)
 return h.hexdigest()
N.mkdir(0o700)
site(True)
arc=N/'CL1322_ref_rehearsal.tar'
with arc.open('xb',buffering=1048576) as f:
 w=HashIO(f)
 with tarfile.open(mode='w|',fileobj=w,format=tarfile.PAX_FORMAT,bufsize=1048576) as tf:
  for name,b in docs.items():
   info=tarfile.TarInfo('maps/'+name);info.mode=0o600;info.size=len(b);tf.addfile(info,io.BytesIO(b))
  for p,rec in items.items():
   m=rec['copy'];need(met(p,dest)==m)
   info=tarfile.TarInfo(rel[p]);info.mode=m['mode'];info.uid=m['uid'];info.gid=m['gid'];info.size=m['size']
   info.mtime=m['mtime']//10**9
   info.pax_headers={'mtime':'%d.%09d'%divmod(m['mtime'],10**9),'atime':'%d.%09d'%divmod(m['atime'],10**9)}
   with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOATIME|os.O_NOFOLLOW),'rb') as original:
    origin=HashIO(original);tf.addfile(info,origin)
    need(origin.n==m['size'] and origin.h.hexdigest()==rec['sha256'] and met(p,dest)==m)
 f.flush();os.fsync(f.fileno())
def checked_nas(q,n):
 a=q.lstat()
 need(stat.S_ISREG(a.st_mode) and a.st_size==n and a.st_uid==uid and a.st_nlink==1 and q.resolve(strict=True)==q and a.st_dev==M.stat().st_dev)
 return (a.st_ino,a.st_size,a.st_mtime_ns)
stamp=checked_nas(arc,w.n)
print('NAS_WRITTEN',arc,w.n,w.h.hexdigest())
with arc.open('rb',buffering=1048576) as f:
 scan=HashIO(f)
 with tarfile.open(mode='r|',fileobj=scan,bufsize=1048576) as tf:
  for name,b in docs.items():
   info=tf.next()
   need(info.isreg() and info.name=='maps/'+name and info.size==len(b) and tf.extractfile(info).read()==b)
  for p,rec in items.items():
   info=tf.next();m=rec['source']
   need(info.isreg() and info.name==rel[p] and (info.size,info.uid,info.gid,info.mode)==(m['size'],m['uid'],m['gid'],m['mode']))
   for k in ('mtime','atime'):need(info.pax_headers[k]=='%d.%09d'%divmod(m[k],10**9))
   need(digest_member(tf.extractfile(info))==rec['sha256'])
  need(tf.next() is None)
 while scan.read(1048576):pass
 need(scan.n==w.n and scan.h.digest()==w.h.digest())
need(stamp==checked_nas(arc,w.n))
print('READBACK_SHA_OK',len(items),w.h.hexdigest())
def seal(path,obj):
 raw=json.dumps(obj,sort_keys=True,separators=(',',':')).encode()
 with path.open('xb') as f:
  need(f.write(raw)==len(raw));f.flush();os.fsync(f.fileno())
 checked_nas(path,len(raw));need(path.read_bytes()==raw)
 print(path,hashlib.sha256(raw).hexdigest())
seal(N/'restore.json',dict(archive=str(arc),size=w.n,sha256=w.h.hexdigest(),maps=pins,member_count=len(items),restore=restore.decode()))
for name,digest in pins.items():need(readhash(A/name)==digest)
for p,rec in items.items():need(met(p,dest)==rec['copy'] and readhash(p)==rec['sha256'])
for q,ident in dirs.items():need(directory(q,dest)==ident)
pre=site(True)
inactive(list(dirs)+list(items))
need(stamp==checked_nas(arc,w.n))
print('READY',len(items),sum(r['copy']['allocated'] for r in items.values()))
for p,rec in items.items():
 need(met(p,dest)==rec['copy'] and directory(p.parent,dest)==dirs[p.parent])
 os.unlink(p)
 need(not os.path.lexists(p))
for q in dirs:
 fd=os.open(q,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 try:os.fsync(fd)
 finally:os.close(fd)
after=room()
print('RELEASED',len(items),'FREE_CHANGE',*[a-b for a,b in zip(after,pre)])
seal(N/'receipt.json',dict(sha256=w.h.hexdigest(),count=len(items),before=before,pre=pre,after=after))
PY
date -Is
