set -eu
exec /usr/bin/python3 -IBSu -c '
import os,sys,hashlib,json,re,stat,datetime,socket,codecs
features=[[6,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb"],[8,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/hcv_m_i.npy","4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6"],[9,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/hcv_m_o.npy","6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db"],[10,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/index_oi.npy","ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312"],[11,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/windows_index.csv","a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127"],[12,"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/x_o.npy","c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"]]
roots=[[18,20261006,"/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal","0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95","147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b"],[25,20261007,"/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal","e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59","cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2"],[32,20261008,"/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal","23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798","1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba"]]
where="host"
def now():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def emit(event,**fields):print(json.dumps(dict(event=event,at=now(),**fields),separators=(",",":")),flush=True)
def need(cond,reason):
 if not cond:raise ValueError(reason)
def identity(s):return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
def directory(path):
 fd=os.open("/",os.O_RDONLY|os.O_DIRECTORY)
 for part in path.strip("/").split("/"):
  need(part not in ("",".",".."),"directory")
  new=os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)
  os.close(fd)
  fd=new
 return fd
def info(fd,name):
 s=os.stat(name,dir_fd=fd,follow_symlinks=False)
 need(stat.S_ISREG(s.st_mode),"not a regular file")
 return identity(s)
def unique(pairs):
 d=dict(pairs)
 need(len(d)==len(pairs),"duplicate JSON field")
 return d
# Incremental reading of the two index fields and per-window membership.
# Parse no shard and emit no other values from the index.
def membership(f,h,header):
 decoder=json.JSONDecoder(object_pairs_hook=unique)
 utf=codecs.getincrementaldecoder("utf-8")()
 buf=""
 eof=False
 def more():
  nonlocal buf,eof
  b=f.read(262144)
  h.update(b)
  eof=not b
  buf+=utf.decode(b,final=eof)
 def peek():
  nonlocal buf
  while True:
   buf=buf.lstrip()
   if buf or eof:return buf[:1]
   more()
 def take(c):
  nonlocal buf
  need(peek()==c,"index delimiter")
  buf=buf[1:]
 def value():
  nonlocal buf
  peek()
  while True:
   try:
    obj,k=decoder.raw_decode(buf)
    buf=buf[k:]
    return obj
   except json.JSONDecodeError:
    if eof:raise
    more()
 take("{")
 seen=set()
 files={}
 while True:
  k=value()
  need(k in ("header_sha256","windows") and k not in seen,"index fields")
  seen.add(k)
  take(":")
  if k=="header_sha256":
   need(value()==header,"header reference")
  else:
   take("[")
   while True:
    row=value()
    wid=row["window_id"]
    pin=row["shard_sha256"]
    need(re.fullmatch("[0-9a-f]{64}",wid) and re.fullmatch("[0-9a-f]{64}",pin),"unsafe name or missing hash")
    n=wid+".npz"
    need(n not in files,"duplicate window")
    files[n]=pin
    if peek()=="]":break
    take(",")
   take("]")
  if peek()=="}":break
  take(",")
 take("}")
 need(len(seen)==2 and not peek() and files,"incomplete or trailing index")
 return files
def measure(fd,root,n,pin,kind,row,seed=0,ordinal=0,header=None):
 global where
 where=root+"/"+n
 start=now()
 before=info(fd,n)
 h=hashlib.sha256()
 members=None
 with os.fdopen(os.open(n,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW,dir_fd=fd),"rb") as f:
  need(before==identity(os.fstat(f.fileno())),"open identity")
  if header is not None:members=membership(f,h,header)
  else:
   for b in iter(lambda:f.read(1048576),b""):h.update(b)
  need(f.tell()==before[2] and identity(os.fstat(f.fileno()))==before and info(fd,n)==before,"changed during read")
 actual=h.hexdigest()
 emit(kind,path=where,start=start,row=row,seed=seed,ordinal=ordinal,size=before[2],planned=pin,observed=actual)
 need(actual==pin,"SHA256 mismatch")
 return members,before
def main():
 global where
 host=socket.gethostname()
 need(host=="newslab-server-241","host identity")
 emit("host",name=host)
 for row,path,pin in features:
  where=path
  root,n=os.path.split(path)
  fd=directory(root)
  measure(fd,root,n,pin,"feature",row)
  os.close(fd)
 for row,seed,root,ip,hp in roots:
  where=root
  fd=directory(root)
  ds=identity(os.fstat(fd))
  names=set(os.listdir(fd))
  need({"INDEX.json","HEADER.json"}<=names,"missing index or header")
  files,idx=measure(fd,root,"INDEX.json",ip,"index",row,seed,header=hp)
  where=root
  planned=set(files)|{"INDEX.json","HEADER.json"}
  if names!=planned:
   emit("difference",seed=seed,missing=sorted(planned-names),extra=sorted(names-planned))
   raise ValueError("membership")
  need(len(files)==2915,"window count")
  checked={"INDEX.json":idx}
  _,checked["HEADER.json"]=measure(fd,root,"HEADER.json",hp,"header",row,seed)
  distinct={v[:2] for v in checked.values()}
  need(len(distinct)==2,"ambiguous control names")
  total=0
  for pos,(n,h) in enumerate(files.items(),1):
   where=root+"/"+n
   need(info(fd,n)[:2] not in distinct,"ambiguous inode")
   _,s=measure(fd,root,n,h,"member",row,seed,pos)
   checked[n]=s
   distinct.add(s[:2])
   total+=s[2]
  where=root
  need(set(os.listdir(fd))==planned and identity(os.fstat(fd))==ds,"changed directory")
  for n,s in checked.items():
   where=root+"/"+n
   need(info(fd,n)==s,"member changed")
  where=root
  again=directory(root)
  need(identity(os.fstat(again))==ds,"root changed")
  os.close(again)
  os.close(fd)
  emit("inventory",row=row,seed=seed,root=root,members=len(files),member_bytes=total,files=len(checked),missing=0,extra=0)
 emit("complete",features=len(features),ledgers=len(roots))
try:main()
except BaseException as exc:
 emit("STOP",path=where,error=type(exc).__name__,detail=str(exc)[:400])
 sys.exit(1)
'
