set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,sys,hashlib,stat,socket
from pathlib import Path
d=Path('/home/thsxw/cl788/wf1302b_exit')
a='wf20261006_a01'
def need(v):
    if not v:raise ValueError('HOLD')
need(socket.gethostname()=='newslab-server-241' and d.resolve(strict=True)==d)
fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
ds=os.fstat(fd)
need(ds.st_uid==os.getuid()==1000090 and stat.S_IMODE(ds.st_mode)==0o700)
for k in ('first','public','done','intent','child','terminal','consume','room','admin'):
    name=a+('.json' if k=='terminal' else '.'+k+'.json')
    try:f=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
    except FileNotFoundError:
        sys.stdout.buffer.write(('WF241 '+k+' MISSING\n').encode())
        continue
    with os.fdopen(f,'rb') as stream:
        st=os.fstat(f)
        need(st.st_uid==1000090 and stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_nlink==1 and st.st_size<=65536)
        data=stream.read(65537)
        need(st.st_size==len(data))
    sys.stdout.buffer.write(('WF241 %s %d %s\n'%(k,len(data),hashlib.sha256(data).hexdigest())).encode()+data)
    sys.stdout.buffer.flush()
sys.stdout.buffer.write(b'WF241 END\n')
os.close(fd)
PY
