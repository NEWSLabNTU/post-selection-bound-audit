from pathlib import Path
import sys,hashlib
p=Path(__file__).resolve()
d=p.parent
def raw(*x):print(*x,file=f,flush=True)
with (d/'purpose_raw28.txt').open('x',encoding='utf8') as f:
    raw('script observed',hashlib.sha256(p.read_bytes()).hexdigest(),'expected',sys.argv[1])
    for fname in ['purpose_index28.py','purpose_index28.txt','premises28.tsv','premises_directory28.tsv','premises_root28.tsv']:
        path=d/fname
        data=path.read_bytes()
        raw(fname,hashlib.sha256(data).hexdigest())
        for i,line in enumerate(data.decode('utf-8-sig').splitlines(),1):
            if 'scope_front28' in line or fname=='purpose_index28.py' and i in (43,53) or fname=='purpose_index28.txt' and ('FileNotFoundError' in line or 'purpose_index28.py' in line):
                raw(fname,i,line)
    raw('current tool output directory',d)
    raw('names in current records level for scope_front28*',[q.name for q in d.iterdir() if q.name.startswith('scope_front28')])
    raw('after observed',hashlib.sha256(p.read_bytes()).hexdigest(),'expected',sys.argv[1])
