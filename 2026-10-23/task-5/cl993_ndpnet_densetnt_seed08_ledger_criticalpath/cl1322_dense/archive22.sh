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
R=H/'dense_x118_20261211/ref'
pins={'ledger06_fh95_rows.gz':('bd5b7fb954a6ea055af160285ad27f166319d45f2b9908546266858fb1e687ca',263952794),
      'ledger06_fh95.sqlite':('866fb0271d0029021916e657ea42981ec1e335f249882bf420fec3c511901b21',514646016),
      'REF_OK':(None,26)}
need(sys.argv[1:]==['ref'])
batch='ref'
def directory(p,dev):
 a=p.lstat()
 need(p.resolve(strict=True)==p and stat.S_ISDIR(a.st_mode) and a.st_uid==uid and a.st_dev==dev and a.st_mode&2==0)
 return (a.st_dev,a.st_ino)
dev=H.stat().st_dev;dest=D.stat().st_dev
need(dev!=dest)
directory(H,dev);directory(D,dest)
for q in (R.parent,R):directory(q,dev)
need(set(q.name for q in R.iterdir())==set(pins))
items=[R/n for n in pins]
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
def syncdir(p):
 fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
 try:os.fsync(fd)
 finally:os.close(fd)
def save(p,obj):
 b=json.dumps(obj,sort_keys=True,separators=(',',':')).encode()
 with p.open('xb') as f:
  need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
 syncdir(p.parent)
 need(p.read_bytes()==b)
 print(p,hashlib.sha256(b).hexdigest())
def ensure(p):
 if p==D:return
 ensure(p.parent)
 if not os.path.lexists(p):
  p.mkdir(0o700);syncdir(p.parent)
 directory(p,dest);need(stat.S_IMODE(p.stat().st_mode)==0o700)
initial=room()
snap={p:met(p,dev) for p in items}
dirs={p:directory(p,dev) for p in {R,*(f.parent for f in items)}}
for p,m in snap.items():need(m['size']==pins[p.name][1])
inactive(list(dirs)+items)
reserve=30869501440+200000000+64000000
need(initial[1]>=reserve+sum(max(m['allocated'],(m['size']+4095)//4096*4096) for m in snap.values()))
need(not os.path.lexists(A))
ensure(A)
mp=A/(batch+'.restore.json')
manifest=[]
for p,m in snap.items():
 q=A/p.relative_to(H)
 ensure(q.parent)
 need(not os.path.lexists(q) and met(p,dev)==m)
 with q.open('xb') as f:
  h=readhash(p,f);f.flush()
  os.fchown(f.fileno(),m['uid'],m['gid']);os.fchmod(f.fileno(),m['mode'])
  os.utime(f.fileno(),ns=(m['atime'],m['mtime']));os.fsync(f.fileno())
 syncdir(q.parent)
 expected=pins[p.name][0]
 need(expected is None or h==expected)
 dm=met(q,dest)
 need(met(p,dev)==m and all(m[k]==dm[k] for k in ('uid','gid','mode','size','mtime','atime')))
 need(readhash(q)==h and met(q,dest)==dm)
 manifest.append(dict(original=str(p),retained=str(q),source=m,copy=dm,sha256=h))
save(mp,dict(host=socket.gethostname(),mapping=manifest,parents={str(k):v for k,v in dirs.items()}))
# Verify the inverse path, original directory identity and independent destination stream
# against the still present original before committing any relocation.
for rec in json.loads(mp.read_bytes())['mapping']:
 q=Path(rec['retained']);p=H/q.relative_to(A)
 need(str(p)==rec['original'] and p in snap and met(p,dev)==rec['source']==snap[p])
 need(met(q,dest)==rec['copy'] and readhash(q)==rec['sha256']==readhash(p))
 need(directory(p.parent,dev)==dirs[p.parent] and os.access(p.parent,os.W_OK|os.X_OK))
need(set(q.name for q in R.iterdir())==set(pins))
need(room()[1]>=reserve)
inactive(list(dirs)+items)
print('RESTORE_VERIFIED',len(manifest),'D0_ALLOC',sum(m['source']['allocated'] for m in manifest),'D1_ALLOC',sum(m['copy']['allocated'] for m in manifest))
for rec in manifest:
 p=Path(rec['original']);q=Path(rec['retained'])
 need(met(p,dev)==rec['source'] and met(q,dest)==rec['copy'] and directory(p.parent,dev)==dirs[p.parent])
 os.unlink(p)
 syncdir(p.parent)
 need(not os.path.lexists(p) and met(q,dest)==rec['copy'])
 print('RELOCATED',p,rec['sha256'],rec['source']['allocated'])
final=room()
save(A/(batch+'.receipt.json'),dict(map_sha=readhash(mp),before=initial,after=final,files=len(manifest)))
print('FREE_CHANGE',*[b-a for a,b in zip(initial,final)])
PY
