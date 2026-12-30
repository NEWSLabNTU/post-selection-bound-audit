from pathlib import Path
import sys,hashlib
p=Path(__file__).resolve().parent
for f,keys in [('test_patch_q5.py',('def read(','if name!=','return marker[','SLOT=Path')),('patch_q5.py',("mark=get(","except BaseException:","unverified")),('../../../../../launch_dense.py',('def get(p)',"get(SLOT/"))]:
    b=(p/f).read_bytes()
    print(f,hashlib.sha256(b).hexdigest())
    for i,s in enumerate(b.decode().splitlines(),1):
        if any(k in s for k in keys):print(i,s)
a=Path('.')/'failed'
print(type(a),repr(a),type('failed'),a=='failed',a==Path('failed'),a.name,{'failed':True}.get(a),{'failed':True}.get(a.name))
for line in (p/'records/focused.post').read_text(encoding='utf8').splitlines():
    if line.startswith(('case drive ','exit=')):print(line)