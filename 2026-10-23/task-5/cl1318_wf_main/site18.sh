nvidia-smi -i 0 --query-gpu=index,uuid,name,driver_version,memory.free --format=csv,noheader || exit 11
set -eu
echo 'expected before O GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f empty; now observation only'
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
cd /home/thsxw
umask 077
ulimit -c 0
p=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo 'expected Python SHA 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
sha256sum "$p"
test "$(sha256sum "$p" | cut -d' ' -f1)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
echo "expected tmux and nice, observation only"
command -v tmux
command -v nice
env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 nice -n 19 "$p" -I -B -c '
from pathlib import Path as P
import os,sys,resource,stat,ctypes,errno,subprocess as sp,socket,importlib.metadata as md,fcntl
def obs(k,x,e): print(k,"observed",x,"expected",e,flush=True)
home=P.cwd()
obs("identity",(socket.gethostname(),os.geteuid(),os.getuid(),home.as_posix()),("newslab-server-241",1000090,1000090,"/home/thsxw"))
obs("shell_parent_and_probe_only",(os.getppid(),os.getpid()),"not production PIDs")
obs("runtime",(sys.executable,sys.version_info[:3],sys.flags.isolated,sys.dont_write_bytecode,sys.flags.optimize,os.nice(0),resource.getrlimit(resource.RLIMIT_CORE)[0],os.getenv("CUDA_VISIBLE_DEVICES")),("/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python",(3,10,22),1,True,0,19,0,""))
obs("stdin_null",os.path.samefile("/proc/self/fd/0","/dev/null"),True)
obs("sealing_API",(hasattr(os,"memfd_create"),hasattr(fcntl,"F_ADD_SEALS"),hasattr(fcntl,"F_SEAL_WRITE")),(True,True,True))
for k,v in (("torch","2.11.0+cu128"),("numpy","2.2.6"),("omegaconf","2.3.1"),("PyYAML","6.0.3"),("nvidia-cudnn-cu12","9.19.0.56"),("nvidia-cuda-runtime-cu12","12.8.90"),("protobuf","installed")):
 try: ver=md.version(k)
 except md.PackageNotFoundError: ver="absent"
 obs(k,ver,v)
for p in (home,home/"WF_TRAIN_CL1312_a01"):
 s=p.lstat()
 obs(p,(p.resolve()==p,s.st_uid,oct(stat.S_IMODE(s.st_mode)),os.access(p,os.R_OK|os.W_OK|os.X_OK)),(True,1000090,"0o700",True))
for rel in ["WF_O_CL1306","WF-O-CL1307-a01","WF-O-CL1307-a01.entry","WF-O-CL1307-a01.grant.json","WF-MAIN-CL1313-a01","WF-MAIN-CL1313-a01.entry","WF-MAIN-CL1313-a01.grant.json","/tmp/tmux-1000090/WFO1307a01"]+[f"WF_TRAIN_CL1312_a01/main_{s}.{k}" for s in (20261006,20261007,20261008) for k in ("claim","done")]:
 try:(home/rel).lstat()
 except FileNotFoundError: st="unused"
 except OSError as e: st=("unknown",e.errno)
 else:st="occupied"
 obs(rel,st,"unused")
dev,fs,opts=sp.check_output(["findmnt","-no","SOURCE,FSTYPE,OPTIONS","-T",str(home)],text=True).split()
obs("home_mount",(dev,fs,"rw" in opts.split(","),"quota" in opts),("/dev/sdb1","ext4",True,False))
lib=ctypes.CDLL(None,use_errno=True)
for kind,who in enumerate((os.getuid(),os.getgid())):
 rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
 obs("own_quota_"+str(kind),(rc,ctypes.get_errno()),(-1,errno.ESRCH))
v=os.statvfs(home)
obs("home_available_bytes_inodes",(v.f_bavail*v.f_frsize,v.f_favail),"O >=10737418240 and >=18000; account for commitments")
for k in ("RLIMIT_NOFILE","RLIMIT_FSIZE","RLIMIT_AS","RLIMIT_NPROC"):
 obs(k,resource.getrlimit(getattr(resource,k)),"observation only")
obs("fd_count_including_observer",len(os.listdir("/proc/self/fd")),"observation only")
obs("memavailable_bytes",int(next(line for line in P("/proc/meminfo").read_text().splitlines() if line.startswith("MemAvailable:")).split()[1])*1024,"net overlapping peaks")
obs("affinity",len(os.sched_getaffinity(0)),"CPU resources only")
root=P("/sys/fs/cgroup")
for row in P("/proc/self/cgroup").read_text().splitlines():
 if row.startswith("0::/") and ".." not in P(row[3:]).parts:
  p=root/row[4:]
  while p.is_relative_to(root):
   for k in ("memory.max","memory.current","memory.high","pids.max","pids.current","cpu.max"):
    if (p/k).is_file():obs(k,(p/k).read_text().strip(),"own ancestor cap or observation")
   p=p.parent
' </dev/null
date -Is
