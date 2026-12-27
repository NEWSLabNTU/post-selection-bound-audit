set -eu
umask 077
ulimit -c 0
root=/home/thsxw/cl788/cl1229c_synth
exe=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[ "$(readlink -f "$exe")" = "$exe"3.10 ]
[ "$(sha256sum "$exe")" = "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  $exe" ]
export CUDA_VISIBLE_DEVICES='' HOME="$root" TMPDIR="$root"
{
printf '%s\n' ''
} | "$exe" -IBS -c '
import os,sys,hashlib,socket,stat,json,pathlib,subprocess,shutil,base64,zlib,fcntl,importlib.metadata as md
P=pathlib.Path
z=P("/home/thsxw/cl788/cl1229c_synth")
mode="collect"
ft="ba6707d234ca11abe735870746fe48d5ef98b103857407751650c4688d42eb5a"
platform=None
def need(ok):
 if not ok:raise ValueError("precondition")
def sha(b):return hashlib.sha256(b).hexdigest()
def private():
 need(z.resolve()==z and z.stat().st_uid==os.getuid() and stat.S_IMODE(z.stat().st_mode)==0o700)
def checked(p,h):
 need(p.resolve()==p and z in p.parents and p.is_file())
 data=p.read_bytes()
 need(sha(data)==h)
 return data
def table():
 items=json.loads(checked(z/"files.json",ft))
 need(len(items)==56)
 return dict(items,**{"files.json":ft})
def verify():
 for n,h in table().items():
  raw=checked(z/n,h)
  need(stat.S_IMODE((z/n).stat().st_mode)==0o600)
  print("CHECK",n,sha(raw),"0600")
def runtime():
 need(platform["python"][:2]==[sys.executable,sys.version])
 env=P(sys.executable).parent.parent
 pk=[]
 for d in sorted(md.distributions(path=[str(env/"lib/python3.10/site-packages")]),key=lambda d:str(d._path)):
  r=d._path/"RECORD"
  need(r.resolve()==r and env in r.parents)
  pk.append([d.metadata["Name"],d.version,sha(r.read_bytes())])
  print("PACKAGE",str(r),pk[-1][2])
 need(pk==platform["packages"])
 print("EXE",sys.executable,sha(P(sys.executable).read_bytes()))
 print("RUNTIME",len(pk),sha(json.dumps(pk).encode()))
 for x in ("tmux","bash","nice","ionice","env"):
  path=shutil.which(x,path="/usr/bin:/bin")
  need(path is not None)
  print("UTILITY",path,"PRESENT")
need(socket.gethostname()=="newslab-server-241" and os.getuid()!=0 and z.resolve()==z)
if mode=="collect":
 private()
 result=z/"summary.json"
 if result.exists():
  need(result.resolve()==result)
  val=json.loads(result.read_bytes())
  print("RESULT",sha(result.read_bytes()),json.dumps(val,sort_keys=True))
 else:print("PENDING")
 out=z/"audit.txt"
 if out.exists() and out.resolve()==out:
  print("AUDIT",sha(out.read_bytes()))
  print(out.read_text()[-4096:])
 sys.exit(0)
runtime()
if mode=="place":
 need(not os.path.lexists(z))
 pack=json.loads(zlib.decompress(base64.b64decode(sys.stdin.buffer.read())))
 data={k:base64.b64decode(v) for k,v in pack.items()}
 need(sha(data["files.json"])==ft)
 items=json.loads(data["files.json"])
 need(set(items)|{"files.json"}==set(data) and len(items)==56)
 for n,h in items.items():need(sha(data[n])==h and (z/n).resolve()==z/n and z in (z/n).parents)
 z.mkdir(mode=0o700)
 private()
 print("PRIVATE",z,"0700",z.stat().st_uid)
 statfs=os.statvfs(z)
 print("CAPACITY",statfs.f_bavail*statfs.f_frsize,statfs.f_favail)
 need(statfs.f_bavail*statfs.f_frsize>1073741824 and statfs.f_favail>1000)
 fd=os.open(z,os.O_TMPFILE|os.O_RDWR,0o600)
 fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
 os.write(fd,b"synthetic")
 os.fsync(fd)
 need(os.pread(fd,9,0)==b"synthetic")
 os.fchmod(fd,0)
 dd=os.open(z,os.O_PATH|os.O_DIRECTORY)
 os.link("/proc/self/fd/%d"%fd,"anonymous.proof",dst_dir_fd=dd,follow_symlinks=True)
 os.close(dd)
 need(stat.S_IMODE((z/"anonymous.proof").stat().st_mode)==0)
 os.close(fd)
 print("CAPABILITY","anonymous link, fsync, lock and mode passed")
 for name,b in data.items():
  dest=z/name
  need(not os.path.lexists(dest) and dest.resolve()==dest and z in dest.parents)
  print("PRE",name,"MISSING")
  dest.parent.mkdir(parents=True,exist_ok=True)
  with dest.open("xb") as f:
   f.write(b);f.flush();os.fsync(f.fileno())
 verify()
 print("PLACED")
elif mode=="run":
 private()
 verify()
 os.chdir(z)
 for name in ("cases","summary.json","ONCE.json","result.json","mux","audit.txt","invented","runs","mock","dispatch.once"):
  need(not os.path.lexists(z/name))
 with (z/"dispatch.once").open("xb") as f:
  f.write(ft.encode());f.flush();os.fsync(f.fileno())
 env=dict(PATH="/usr/bin:/bin",SHELL="/bin/bash",LANG="C.UTF-8",CUDA_VISIBLE_DEVICES="",HOME=str(z),TMPDIR=str(z),TMUX_TMPDIR=str(z),OMP_NUM_THREADS="4",OPENBLAS_NUM_THREADS="4",MKL_NUM_THREADS="4")
 cmd="set -C; umask 077; exec nice -n 19 ionice -c2 -n7 "+sys.executable+" -IBu "+str(z/"sequence.py")+" > "+str(z/"audit.txt")+" 2>&1"
 subprocess.run(["tmux","-S",str(z/"mux"),"-f","/dev/null","new-session","-d","-s","cl1229c_evidence","-c",str(z),"/bin/bash","--noprofile","--norc","-c",cmd],env=env,check=True)
 print("DISPATCHED")
else:raise ValueError("mode")

'
