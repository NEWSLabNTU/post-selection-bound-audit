set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server-241
date -Is
CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,socket,time
assert os.getuid()==os.geteuid()==1000090
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.settimeout(18)
    s.bind(('10.4.42.241',43132))
    s.listen(1)
    print('LISTEN',s.getsockname(),time.time_ns(),flush=True)
    try:
        conn,peer=s.accept()
    except TimeoutError:
        print('ACCEPT_TIMEOUT',time.time_ns())
    else:
        with conn:
            assert peer[0]=='10.2.15.142'
            print('MATCHED_PEER',peer[0],time.time_ns())
PY
date -Is
