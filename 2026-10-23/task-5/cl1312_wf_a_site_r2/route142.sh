set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
date -Is
CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,socket,time
assert os.getuid()==os.geteuid()==1000090
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.settimeout(9)
    s.bind(('10.2.15.142',0))
    print('CONNECT','10.4.42.241',43132,time.time_ns(),flush=True)
    try:
        s.connect(('10.4.42.241',43132))
    except OSError as e:
        print('CONNECT_FAILED',type(e).__name__,e.errno,time.time_ns())
    else:
        print('CONNECTED',s.getpeername(),time.time_ns())
PY
date -Is
