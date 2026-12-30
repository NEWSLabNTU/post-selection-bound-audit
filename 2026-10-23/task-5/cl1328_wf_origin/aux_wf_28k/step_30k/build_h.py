"""PC only. Reproducible, code-only ZIP for the authorized installer. No network."""
from pathlib import Path
import hashlib,sys,io,zipfile
D=Path(__file__).resolve().parent
T=D.parents[2]
def need(t):
    if not t:raise ValueError('build')
def sha(x):return hashlib.sha256(x).hexdigest()
name,h=sys.argv[1:]
need(name in ('SEED','POOL') and T==Path.cwd())
plan=(D/(name+'.tsv')).read_bytes()
need(sha(plan)==h)
files={'frozen/__init__.py':b''}
for row in plan.decode().splitlines():
    target,source,pin=row.split('\t')
    need(target.endswith('.py') and target not in files and not target.startswith('/') and '..' not in target)
    data=(T/source).read_bytes()
    need(sha(data)==pin)
    compile(data,target,'exec')
    files[target]=data
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_STORED) as z:
    for member,data in sorted(files.items()):
        z.writestr(zipfile.ZipInfo(member),data)
dest=D/('w06.pyz' if name=='SEED' else 'pool.pyz')
with dest.open('xb') as stream:stream.write(buf.getvalue())
with zipfile.ZipFile(dest) as z:
    need(z.namelist()==sorted(files) and all(z.read(k)==v for k,v in files.items()))
print('SOURCES',name,h,'MEMBERS',len(files),'SHA256',sha(dest.read_bytes()))
