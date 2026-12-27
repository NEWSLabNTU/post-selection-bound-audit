set -eu
date -Is
/usr/bin/python3 -I -B - <<'PY'
from pathlib import Path
import socket,os,hashlib,stat,json,time
host=socket.gethostname()
assert os.getuid()==1000090 and host in ('newslab-server-241','newslab-118-server')
source=host=='newslab-118-server'
root=Path('/mnt/renegade/thsxw' if source else '/home/thsxw/womd_recv_v1')
j=root/'DenseTNT_CL1312_AB'
r='B3-source' if source else 'B3-intake'
assert j.resolve(strict=True)==j and j.stat().st_uid==os.getuid()
d=j/('DenseTNT-CL1312-'+r)
tag='DenseTNT-LAB-'+r+'-'
def known(p):
    if not os.path.lexists(p):return False
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and p.resolve(strict=True)==p
    return st
def rec(p):
    st=known(p)
    if st:
        b=p.read_bytes()
        x=json.loads(b)
        print(p.name,hashlib.sha256(b).hexdigest(),{n:x[n] for n in ('pid','supervisor','child_exit','step','rc','when','hold','time_ns','kind','eof','start') if n in x})
for n in ('parent','start','failure','fault','end','exit','outer20'):
    rec(j/(tag+n))
for n in ('hold24-seat','closed24'):rec(j/n)
rec(d/'begin')
for s in (20261006,20261007,20261008):
    for n in ('open','export','sent-footer','acknowledged','hold') if source else ('open','intake','independent-readback','intake-verified','ack-sent','hold'):
        rec(d/f'{s}-{n}')
    if not source:
        z=known(root/'densetnt_b_cl1308'/f'densetnt_{s}_first30.bin')
        if z:print('intake',s,z.st_size,z.st_mtime_ns)
print('observed',time.time_ns())
PY
date -Is
