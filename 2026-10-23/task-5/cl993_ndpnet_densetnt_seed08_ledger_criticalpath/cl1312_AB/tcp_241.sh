nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server-241
/usr/bin/python3 -I -B -S - <<'PY'
import socket,datetime,time
def log(*fields):print(datetime.datetime.now().astimezone().isoformat(),*fields,flush=True)
source='10.2.15.118'
target=('10.4.42.241',43133)
def end(c,is_source):
    c.settimeout(5)
    a,b=(c.getsockname(),c.getpeername()) if is_source else (c.getpeername(),c.getsockname())
    log('source',a,'expected',source,'destination',b,'expected',target)
    if a[0]!=source or b!=target:raise ValueError('endpoint mismatch')
    c.shutdown(socket.SHUT_WR)
    data=c.recv(1)
    log('sent',0,'received',len(data),'expected 0,0')
    if data!=b'':raise ValueError('data received')
with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.settimeout(26)
    s.bind(target)
    s.listen(1)
    log('listening once',target)
    c,addr=s.accept()
    s.close()
    with c:end(c,False)
log('closed')
PY
date -Is
