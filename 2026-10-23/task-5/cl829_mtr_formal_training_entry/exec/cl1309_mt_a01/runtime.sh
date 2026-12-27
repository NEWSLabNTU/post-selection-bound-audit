set -eu -o pipefail
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
hostname
test ! -e /home/thsxw/mtr_formal_241/mt_cl1308_a01
for tool in /usr/bin/bwrap /usr/bin/flock /usr/bin/ionice /usr/bin/nice; do test -x "$tool"; done
for t in /usr/bin/env /usr/bin/hostname /usr/bin/id /usr/bin/stat; do sha256sum "$t"; done
findmnt -no FSTYPE,OPTIONS -T /home/thsxw/mtr_formal_241 | cut -c1-160
/usr/bin/bwrap --version
/usr/bin/bwrap --unshare-all --die-with-parent --new-session --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --proc /proc --dev /dev --clearenv --setenv PATH /usr/bin /usr/bin/id -u
echo ISOLATION_PROBE_OK
CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /usr/bin/nice -n 19 /usr/bin/ionice -c3 "$PY" -IB -c 'import h5py,numpy,sys,os,hashlib,fcntl,io,json,csv,re,stat,socket,dataclasses,contextlib,collections,subprocess,resource,types,math,statistics,itertools,pathlib,time
print("PRIORITY",os.nice(0),subprocess.check_output(["/usr/bin/ionice","-p",str(os.getpid())],text=True).strip())
paths={os.path.realpath(m.__file__) for m in tuple(sys.modules.values()) if getattr(m,"__file__",None) and os.path.isfile(m.__file__)}
paths.update(os.path.realpath(p.split()[-1]) for p in open("/proc/self/maps") if p.split()[-1].startswith("/") and os.path.isfile(p.split()[-1]))
for p in sorted(paths):print(hashlib.sha256(open(p,"rb").read()).hexdigest(),p,sep="  ")'
