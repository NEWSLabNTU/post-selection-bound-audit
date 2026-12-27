from pathlib import Path
import sys,hashlib
s=Path(__file__).resolve()
r=s.parent
p=r/'resource_standins'/'positive'
with (r/'resource_raw.txt').open('x',encoding='utf8') as out:
    def display(*x):print(*x,file=out,flush=True)
    display('diagnostic sha',hashlib.sha256(s.read_bytes()).hexdigest())
    for f in (r/'check_resource.py',r/'mock_resource.py',r/'check_resource.txt',
              p/'custody'/'packet'/'stderr.txt',p/'custody'/'packet'/'stdout.txt',
              p/'public'/'0001_10.4.42.241'/'meta.json',p/'custody'/'packet'/'stopped.json'):
        b=f.read_bytes()
        display(f,len(b),hashlib.sha256(b).hexdigest())
        if f.suffix=='.py':
            for i,t in enumerate(b.decode().splitlines(),1):
                if i<=5 or 'Popen' in t or 'sys.path' in t or 'single port exit' in t:display(i,t)
        elif f.name=='check_resource.txt':display(b.decode().splitlines()[-2:])
        else:display(repr(b))
    display('diagnostic sha',hashlib.sha256(s.read_bytes()).hexdigest())
