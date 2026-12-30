from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
import difflib
raw=pinned(prev/'test_ack28_r2.py','59a70ae06ecac5532ae6f46284edcaf75c31e3ac12c3d4fbd85d18af0a110bad')
new=pinned(work/'outer_only.py','72b820d59a2d20e5c2a870987e10c213cf66d7661fd0ac4e0ca586ccea4ea1e7')
delta=''.join(difflib.unified_diff(raw.decode().splitlines(True),new.decode().splitlines(True),fromfile='test_ack28_r2.py',tofile='layers_a5_01/outer_only.py'))
with (work/'records'/'a5.diff').open('xb') as f:
    f.write(delta.encode())
print('diff',sha(delta.encode()))
