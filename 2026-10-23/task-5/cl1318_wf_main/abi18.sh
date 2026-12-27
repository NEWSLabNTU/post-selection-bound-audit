nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader || exit 11
set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
echo "ABI names only, no allocation, no candidate import and no seal call"
env -i PATH=/usr/bin:/bin HOME=/home/thsxw CUDA_VISIBLE_DEVICES='' /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -ISB - <<'PY'
import ctypes,os,sys,fcntl
print("production ABI",sys.executable,os.uname().machine,os.uname().release,os.confstr("CS_GNU_LIBC_VERSION"),"expected Linux x86_64 glibc >= 2.27")
print("libc symbol, fcntl, pread, inheritable",hasattr(ctypes.CDLL(None),"memfd_create"),hasattr(fcntl,"fcntl"),hasattr(os,"pread"),hasattr(os,"get_inheritable"),"expected True True True True")
PY
/usr/bin/python3 -ISB - <<'PY'
import os,fcntl,sys
print("host ABI constants only",sys.executable,sys.version_info[:3])
for m,n,e in ((os,"MFD_CLOEXEC",1),(os,"MFD_ALLOW_SEALING",2),(fcntl,"F_ADD_SEALS",1033),(fcntl,"F_GET_SEALS",1034),(fcntl,"F_SEAL_SEAL",1),(fcntl,"F_SEAL_SHRINK",2),(fcntl,"F_SEAL_GROW",4),(fcntl,"F_SEAL_WRITE",8)):
 print(n,"observed",getattr(m,n,None),"expected",e)
PY
date -Is
