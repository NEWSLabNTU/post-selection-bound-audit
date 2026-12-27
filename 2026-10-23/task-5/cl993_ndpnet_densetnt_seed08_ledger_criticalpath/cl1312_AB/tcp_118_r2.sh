nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-118-server
/usr/bin/python3 -I -B -S - <<'PY'
import socket
src='10.2.15.118'
dst=('10.4.42.241',43133)
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.settimeout(10)
    s.bind((src,0))
    a=s.getsockname()
    s.connect(dst)
    if s.getsockname()!=a or a[0]!=src or s.getpeername()!=dst: raise ValueError('endpoint mismatch')
print('closed tuple',*a,*dst)
PY
date -Is
