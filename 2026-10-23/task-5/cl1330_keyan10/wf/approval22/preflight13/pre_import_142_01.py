"""Local only. First adhoc counter in session matched sha only and reported
47 RESULT: PASS then AssertionError before sending. Raw non-sha rows in the
original were C15 and C37, exec, reproduced below. Explicitly check the kind
for each item and hash the original bytes of all 49. No binding changed."""
import hashlib, re
from pathlib import Path
T=Path.cwd().resolve()
D=T/'cl_mainline_operations_20261222'
def get(p,sha):
    assert p.is_file() and p.resolve()==p and p.is_relative_to(T)
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return b.decode('utf-8')
n,h,s,N=["WF142_IMPORT_ONLY","bf1f829b04756f934b784add12e83a0240a11304f9c2f4bf3ba5e28c9f99ffbe","b44189ad5e5ace4367c16297fe2db82abc8e89a246bbf5d1fa50de20c5435da9","49"]
c=get(D/('CLAIMS_'+n+'.txt'),s).splitlines()
assert 'draft sha256 after fill: '+h in c and c[-1]=='RESULT: PASS'
b=get(D/(n+'.md'),h)
lines=b.split('```claims')[-1].split('```')[0].strip().splitlines()
assert len(lines)==int(N)==49
for i,row in enumerate(lines,1):
    label,kind,path,d=row.split(' | ')
    assert label=='C%02d'%i and kind==('exec' if i in (15,37) else 'sha')
    assert path.startswith('T5\\') and re.fullmatch('[a-f0-9]{64}',d)
    p=T/path[3:]
    assert p.is_file() and p.resolve()==p and p.is_relative_to(T)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==d
    if kind=='exec':print(row)
assert '--timeout 600' in b
print(n,h,s,'49/49',c[-1])
