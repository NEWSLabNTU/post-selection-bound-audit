"""Offline-only delta. Preserve first package and event names. No site imports."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
S=D/'e9_a02'
T=D/'e9_a02_r2'
names=('worker24.py','pair24.py','dependencies24.py','admin24.py','leg24.py','activation24.py','custody24.py','pc24.py')
def sha(b):return hashlib.sha256(b).hexdigest()
def pins():
    h={n:sha(data[n]) for n in names}
    return dict(files=h,bundle=sha(json.dumps(h,sort_keys=True).encode()))
def edit(n,b,c):
    old=b.encode()
    if data[n].count(old)!=1:raise ValueError(n)
    data[n]=data[n].replace(old,c.encode())
data={n:(S/n).read_bytes() for n in names}
if pins()['bundle']!='c9a3607e58be8795f4074e96bf8624ef8a11ae23e7ade06e5eb68f4b2350595e':
    raise ValueError('original bundle')
edit('pc24.py',"D.name=='e9_a02'","D.name=='e9_a02_r2'")
edit('admin24.py',"""        pin=ident(read(root/'returned')) if rc==0 else None
        mark(root/'outer',dict(info,rc=rc,returned=pin,when=time.time_ns()))

        if rc!=0:
            usage=resource.getrusage(resource.RUSAGE_CHILDREN)""",
"""        when=time.time_ns()
        duration=time.monotonic_ns()-before_spawn
        # The dedicated outer waits on exactly one worker, including on stop.
        usage=resource.getrusage(resource.RUSAGE_CHILDREN) if host=='241' or rc!=0 else None
        pin=ident(read(root/'returned')) if rc==0 else None
        end=dict(info,rc=rc,returned=pin,when=when)
        if host=='241':
            end.update(maxrss_kib=usage.ru_maxrss,elapsed_ns=duration,
                       user_s=usage.ru_utime,system_s=usage.ru_stime)
        mark(root/'outer',end)

        if rc!=0:""")
edit('admin24.py','                elapsed_ns=time.monotonic_ns()-before_spawn,',
                   '                elapsed_ns=duration,')
edit('admin24.py',"""        return dict(exit=rc,budget=read(root/'budget-close') if host=='241' else None)""",
"""        if host=='241':
            need(rc['event']==tag and rc['returned']==ident(read(root/'returned')))
            need(rc['maxrss_kib']>0 and rc['elapsed_ns']>0 and min(rc['user_s'],rc['system_s'])>=0)
        return dict(exit=rc,budget=read(root/'budget-close') if host=='241' else None)""")
T.mkdir(exist_ok=False)
for n,b in data.items():
    with (T/n).open('xb') as f:
        if f.write(b)!=len(b):raise IOError(n)
    if (T/n).read_bytes()!=b:raise IOError(n)
print(json.dumps(pins(),sort_keys=True))
