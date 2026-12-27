set -eu
P=/home/thsxw/mtr_formal_241
D=$P/mt_cl1308_a01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
hostname
id -un
if test -e "$D" || test -L "$D"; then echo ROOT_OCCUPIED; exit 0; fi
echo ROOT_ABSENT
test -d "$P" && test -w "$P" && echo PARENT_WRITABLE
df -B1 --output=avail "$P"
grep '^MemAvailable:' /proc/meminfo
for bin in /bin/bash /usr/bin/sha256sum /usr/bin/nice /usr/bin/ionice /usr/bin/flock /usr/bin/bwrap /usr/bin/tmux "$PY"; do
 if test -x "$bin"; then sha256sum "$bin"; else echo MISSING "$bin"; fi
done
if command -v quota >/dev/null; then quota -s; else echo QUOTA_UNPROVEN; fi
if test -x "$PY"; then
 CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "$PY" -IB -c 'import sys,os,hashlib,h5py,numpy;print(sys.version.split()[0],h5py.__version__,numpy.__version__,sys.dont_write_bytecode);print("CPU_IMPORTS",len(sys.modules));print("ENV_SHA",hashlib.sha256("\n".join(sorted(set(os.path.realpath(m.__file__)+" "+hashlib.sha256(open(m.__file__,"rb").read()).hexdigest() for m in tuple(sys.modules.values()) if getattr(m,"__file__",None) and os.path.isfile(m.__file__)))).encode()).hexdigest())'
fi
