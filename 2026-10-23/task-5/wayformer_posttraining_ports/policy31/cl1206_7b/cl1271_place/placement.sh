set -eu -o pipefail
umask 077
builtin printf '%s' '{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1206/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261006}
{"binding_sha256":"a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f","code_manifest_sha256":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","phrase":"RELEASE-CL449-BLIND-FIT:20261006:a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f","schema":"cl449-release-v1","system":20261006}
{"attempt":"wf20261006_a01","binding":"a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f","decision_path":"D:\\Codex\\2026-10-23\\task-5\\cl1271_wayformer_b_issuance\\OWNER_CL1271_B.txt","decision_sha256":"6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017","owner":"\u8d1f\u8d23\u4eba","release":"91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261006,"sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","signed_at":"2026-12-15T14:07:39.636+08:00"}
{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1206/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261007}
{"binding_sha256":"6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b","code_manifest_sha256":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","phrase":"RELEASE-CL449-BLIND-FIT:20261007:6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b","schema":"cl449-release-v1","system":20261007}
{"attempt":"wf20261007_a01","binding":"6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b","decision_path":"D:\\Codex\\2026-10-23\\task-5\\cl1271_wayformer_b_issuance\\OWNER_CL1271_B.txt","decision_sha256":"6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017","owner":"\u8d1f\u8d23\u4eba","release":"6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261007,"sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","signed_at":"2026-12-15T14:07:39.636+08:00"}
{"draft":false,"phrase":"DEV-UNBLIND:scoring:405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","purpose":"scoring","registration_path":"/home/thsxw/cl788/wf1206/plan.md","registration_sha256":"405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","registration_source":"cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","seed":20261008}
{"binding_sha256":"4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21","code_manifest_sha256":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","phrase":"RELEASE-CL449-BLIND-FIT:20261008:4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21","schema":"cl449-release-v1","system":20261008}
{"attempt":"wf20261008_a01","binding":"4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21","decision_path":"D:\\Codex\\2026-10-23\\task-5\\cl1271_wayformer_b_issuance\\OWNER_CL1271_B.txt","decision_sha256":"6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017","owner":"\u8d1f\u8d23\u4eba","release":"5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e","scope":"CL1206_DEV_BLIND_FIT_ONLY","seed":20261008,"sign_sha256":"e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c","signed_at":"2026-12-15T14:07:39.636+08:00"}
' | /usr/bin/python3 -IBSu -c '"""CL1271.P1. Plaintext input, exclusive placement and digest receipts. No program imports from project."""
import os,sys,socket,hashlib,stat,json,datetime
base="/home/thsxw/cl788/wf1206"
deps=[["sign.json", 18765, "e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c"], ["20261006.json", 7313, "a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f"], ["20261007.json", 7313, "6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b"], ["20261008.json", 7313, "4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21"], ["plan.md", 105359, "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"], ["launch241.py", 3284, "4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7"], ["code/launch/blindfit_launch.sh", 289, "6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35"]]
targets=[["20261006.unlock.json", 400, "7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6"], ["20261006.release.json", 331, "91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c"], ["20261006.owner.json", 571, "88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540"], ["20261007.unlock.json", 400, "31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62"], ["20261007.release.json", 331, "6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f"], ["20261007.owner.json", 571, "d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d"], ["20261008.unlock.json", 400, "70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a"], ["20261008.release.json", 331, "5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e"], ["20261008.owner.json", 571, "c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb"]]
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
'
