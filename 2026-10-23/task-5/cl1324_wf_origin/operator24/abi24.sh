set -eu
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
p=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
expected=181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
printf '%s  %s\n' "$expected" "$p" | sha256sum -c -
date -Is
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' "$p" -I -S -B - <<'PY'
import os,sys,ctypes,fcntl,select,socket,struct,resource,re
from pathlib import Path
print("Metadata only. No calls to subject APIs.")
print(sys.executable,sys.version_info[:3],os.uname().machine,os.uname().release,os.confstr("CS_GNU_LIBC_VERSION"),struct.calcsize('P'))
print("boot",Path("/proc/sys/kernel/random/boot_id").read_text().strip())
for m,keys in ((os,'pidfd_open memfd_create pread get_inheritable readlink O_NOFOLLOW O_DIRECTORY'),
               (socket,'SCM_CREDENTIALS SO_PEERCRED SO_PASSCRED CMSG_SPACE SOL_SOCKET AF_UNIX SOCK_STREAM MSG_CTRUNC MSG_TRUNC'),
               (socket.socket,'recvmsg sendall getsockopt setsockopt'),
               (select,'select'),(resource,'RLIMIT_CORE'),
               (fcntl,'fcntl flock F_ADD_SEALS F_GET_SEALS F_SEAL_WRITE')):
    print(m.__name__,[(k,('callable' if callable(getattr(m,k,None)) else getattr(m,k,None))) for k in keys.split()])
lib=ctypes.CDLL(None,use_errno=True)
print("libc exports",[(k,hasattr(lib,k)) for k in ('pidfd_open','syscall','memfd_create','fcntl','pread')])
for name in ('x86_64-linux-gnu/asm/unistd_64.h','asm-generic/socket.h','x86_64-linux-gnu/bits/socket.h'):
    path=Path('/usr/include')/name
    if path.is_file():
        print(name,[x.strip() for x in path.read_text().splitlines() if re.search(r'\b(__NR_pidfd_open|SO_PEERCRED|SO_PASSCRED|SCM_CREDENTIALS)\b',x) and re.search(r'[0-9]',x)])
    else:print(name,'unavailable')
PY
date -Is
