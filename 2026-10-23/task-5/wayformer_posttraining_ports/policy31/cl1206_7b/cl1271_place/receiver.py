"""CL1271.P1. Plaintext input, exclusive placement and digest receipts. No program imports from project."""
import os,sys,socket,hashlib,stat,json,datetime
base="/home/thsxw/cl788/wf1206"
deps=__DEPENDENCIES__
targets=__TARGETS__
uid=os.geteuid()
where=base
def log(event,**kw):
 print(json.dumps(dict(event=event,path=where,at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),**kw)),flush=True)
def need(ok,reason):
 if not ok:raise ValueError(reason)
def key(a):return a.st_dev,a.st_ino
def sha(b):return hashlib.sha256(b).hexdigest()
dirs=[]
def continuity():
 for parent,n,fd,private in dirs:
  s=os.stat(n,dir_fd=parent,follow_symlinks=False)
  need(stat.S_ISDIR(s.st_mode) and key(s)==key(os.fstat(fd)),"directory identity")
  if private:need(s.st_uid==uid and stat.S_IMODE(s.st_mode)==0o700,"private directory")
def step(parent,n,private=True):
 fd=os.open(n,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent)
 dirs.append((parent,n,fd,private))
 continuity()
 return fd
def check(s):
 need(stat.S_ISREG(s.st_mode) and s.st_uid==uid and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600,"regular file identity")
 return key(s)
def absent(fd,n):
 try:os.stat(n,dir_fd=fd,follow_symlinks=False)
 except FileNotFoundError:
  log("absent")
  return
 raise FileExistsError(n)
def measure(fd,n,size,pin,event,identity=None):
 continuity()
 s=os.stat(n,dir_fd=fd,follow_symlinks=False)
 k=check(s)
 need(identity is None or identity==k,"file changed")
 need(s.st_size==size,"length")
 with os.fdopen(os.open(n,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd),"rb") as r:
  need(check(os.fstat(r.fileno()))==k,"open identity")
  b=r.read(size+1)
 t=os.stat(n,dir_fd=fd,follow_symlinks=False)
 need(check(t)==k and s.st_ctime_ns==t.st_ctime_ns,"read continuity")
 h=sha(b)
 log(event,identity=k,mode="0600",size=len(b),planned=pin,observed=h)
 need(len(b)==size and h==pin,"digest")
 return k
def main():
 global where
 os.umask(0o077)
 host=socket.gethostname()
 need(host=="newslab-server-241" and uid==os.getuid()==1000090,"host identity")
 need(len(deps)==7 and len(targets)==9,"scope")
 payload={}
 for name,size,h in targets:
  where=base+"/authority/"+name
  need(name not in payload and "/" not in name and name not in (".",".."),"name")
  b=sys.stdin.buffer.read(size)
  need(len(b)==size and sha(b)==h,"source bytes")
  payload[name]=b
 need(sys.stdin.buffer.read(1)==b"","trailing bytes")
 where=base
 fd=os.open("/",os.O_RDONLY|os.O_DIRECTORY)
 for n in ("home","thsxw","cl788","wf1206"):fd=step(fd,n,n=="wf1206")
 root=key(os.fstat(fd))
 need(root==(2065,43653008),"root identity")
 log("root",host=host,uid=uid,identity=root,mode="0700")
 for n in ("authority","runs"):
  where=base+"/"+n
  absent(fd,n)
 where=base
 shell=step(step(fd,"code"),"launch")
 for n,size,pin in deps:
  where=base+"/"+n
  measure(shell if n=="code/launch/blindfit_launch.sh" else fd,n.split("/")[-1],size,pin,"dependency")
 where=base
 v=os.fstatvfs(fd)
 free=v.f_bavail*v.f_frsize
 unit=max(v.f_frsize,v.f_bsize)
 space=sum(((s+unit-1)//unit)*unit for n,s,h in targets)+unit*11
 log("capacity",free_bytes=free,free_nodes=v.f_favail,required_bytes=space,required_nodes=11)
 need(free>=space and v.f_favail>=11,"capacity")
 handles={}
 for n in ("authority","runs"):
  where=base+"/"+n
  continuity()
  os.mkdir(n,0o700,dir_fd=fd)
  d=step(fd,n)
  handles[n]=d
  os.fsync(fd)
  need(not os.listdir(d),"new parent not empty")
  log("parent",mode="0700",identity=key(os.fstat(d)),empty=True)
 a=handles["authority"]
 for n,size,h in targets:
  where=base+"/authority/"+n
  absent(a,n)
 created={}
 for n,size,h in targets:
  where=base+"/authority/"+n
  continuity()
  w=os.open(n,os.O_WRONLY|os.O_NOFOLLOW|os.O_CREAT|os.O_EXCL,0o600,dir_fd=a)
  with os.fdopen(w,"wb") as f:
   created[n]=check(os.fstat(w))
   need(f.write(payload[n])==size,"write")
   f.flush()
   os.fsync(w)
  os.fsync(a)
  measure(a,n,size,h,"immediate",created[n])
 for n,size,h in targets:
  where=base+"/authority/"+n
  measure(a,n,size,h,"final",created[n])
 where=base
 continuity()
 need(set(os.listdir(a))==set(created) and len(created)==9,"authority set")
 need(os.listdir(handles["runs"])==[],"runs occupancy")
 log("complete",authority_files=9,runs_entries=0,dependencies=7,activation=False)
try:main()
except BaseException as e:
 log("STOP",reason=type(e).__name__,detail=str(e)[:250])
 sys.exit(1)
