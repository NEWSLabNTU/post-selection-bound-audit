from pathlib import Path
from hashlib import sha256
import difflib
base=Path(__file__).resolve().parent
with (base/'records/doc_delta.txt').open('x',encoding='utf8',newline='\n') as o:
    def read(n,expected):
        raw=(base/n).read_bytes()
        obs=sha256(raw).hexdigest()
        print(n,'expected',expected,'observed',obs,file=o,flush=True)
        if obs!=expected: raise SystemExit(2)
        return raw
    a=read('DELIVERY_WF_INDEPENDENT_PC_1228.md','58727c2a499a4bcda879d389afebc03f8474228996ef811496c3f238f460dae9')
    b=read('DELIVERY_WF_INDEPENDENT_PC_1228_r2.md','d6db7bceb7f0defc9d1c220c0ce3ad28a9d7a34e2c4a76eeaa4f92ad31c8b45c')
    orig=read('CLAIMS_DELIVERY_WF_INDEPENDENT_PC_1228.txt','b8e46f9424ae699aa2caa74d48a3ba1639fd44b5c10c27c9225e0112374ffe6e')
    lines=a.splitlines(keepends=True)
    lines[11]=lines[11].replace(b'|\n',b' [C3][C9][C12]|\n')
    print('only L12 insertion expected True observed',b==b''.join(lines),file=o)
    o.writelines(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'original','r2',n=0))
    print(orig.decode().splitlines()[-1],file=o)
    if b!=b''.join(lines):raise SystemExit(2)
