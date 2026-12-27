"""PC side, offline. Collects exactly the files the 139 walk needs into kit139.tar (paths below exec/) and prints its digest.
All members are copies; the originals named here are read only."""
import io,sys,tarfile
from common import *
want=[]
def add(p):want.append(p)
overlay=M/'link08prod/overlay'
names=[l.split('  ')[1] for l in (overlay/'PACKAGE.sha256').read_text().splitlines()]
add(overlay/'PACKAGE.sha256')
for n in names:
    if n!='env.sha256':add(overlay/n if (overlay/n).exists() else E/'cl1311_mtr139_r2'/n)
for n in ('site139.py','pair139.py','evidence.py','metrics.py','placement.py','reconcile.py','downstream.py','construct.py','receipt.py','terminal07.py'):
    p=overlay/n if (overlay/n).exists() else E/'cl1311_mtr139_r2'/n
    if p not in want:add(p)
sys.path.insert(0,str(TAIL/'b08_r3'));import wire08b
for n,(folder,h) in wire08b.ORIGINAL.items():
    if folder/n not in want:add(folder/n)
add(E/'cl1311_mtr139_r2/env.sha256')
add(M/'order139s08/BINDINGS.tsv')
for n in wire08b.OWN+('receive08b.py','wire08b.py'):add(TAIL/'b08_r3'/n)
for s in ('ocert08_r4','ocert07_r4'):want.extend(sorted((TAIL/s).glob('*.py')))
for n in ('common','fixture','ledgers','worker08c','fakeb','pack08b','run08b','cases08b','compare_clean','on139','procs','panes','compile310'):add(W/(n+'.py'))
for n in ('posix_on_pc.py','smi.py'):add(W/'linux'/n)
assert len(want)==len(set(want))
files={'exec/'+p.relative_to(E).as_posix():p.read_bytes() for p in want}
listed=''.join(sha(b)+'  '+n+'\n' for n,b in sorted(files.items())).encode()
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w',format=tarfile.USTAR_FORMAT) as t:
    dirs=sorted({'/'.join(n.split('/')[:i]) for n in files for i in range(1,n.count('/')+1)}|{'exec/cl1330_mt/tail08/walk139/records'})
    for d in dirs:
        i=tarfile.TarInfo(d);i.type=tarfile.DIRTYPE;i.mode=0o700;t.addfile(i)
    for n,b in [*sorted(files.items()),('KIT.sha256',listed)]:
        i=tarfile.TarInfo(n);i.size=len(b);i.mode=0o600;t.addfile(i,io.BytesIO(b))
raw=buf.getvalue()
with (W/sys.argv[1]).open('xb') as f:f.write(raw)
print('files',len(files),'bytes',len(raw),'tar',sha(raw),'list',sha(listed))
