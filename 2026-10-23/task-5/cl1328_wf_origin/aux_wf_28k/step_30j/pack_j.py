"""PC, public software staging bytes only. No production run."""
from pathlib import Path
import io,hashlib,sys,zipfile
D=Path(__file__).resolve().parent
T=D.parents[2]
def need(t):
    if not t:raise ValueError('cold')
def sha(b):return hashlib.sha256(b).hexdigest()
plan=(D/'BOOT.tsv').read_bytes()
need(sha(plan)==sys.argv[1] and Path.cwd()==T)
files={}
for line in plan.decode().splitlines():
    k,f,h=line.split('\t')
    need(k not in files and not k.startswith('/') and '..' not in k and f.startswith('cl1328_wf_origin/aux_wf_28k/step_30') and '..' not in f)
    b=(T/f).read_bytes()
    need(sha(b)==h and k.endswith(('.py','.sh','.pyz')))
    if k.endswith('.py'):compile(b,k,'exec')
    files[k]=b
need(len(files)==14)
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_STORED) as z:
    for k,b in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),b)
dst=D/'holder_j.zip'
with dst.open('xb') as out:need(out.write(buf.getvalue())==len(buf.getvalue()))
with zipfile.ZipFile(dst) as z:
    need(z.namelist()==sorted(files) and all(z.read(k)==v for k,v in files.items()))
print('COLD',len(files),sha(dst.read_bytes()))
