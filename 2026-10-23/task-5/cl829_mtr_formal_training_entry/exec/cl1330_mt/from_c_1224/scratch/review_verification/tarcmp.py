import sys,tarfile,hashlib
from pathlib import Path
E=Path(sys.argv[1]);T=E/'cl1330_mt/tail08/walk139/kit139_try.tar'
t=tarfile.open(T);same=0
for m in t.getmembers():
    if not m.isfile() or not m.name.startswith('exec/'):continue
    a=t.extractfile(m).read();p=E/m.name[5:]
    b=p.read_bytes() if p.exists() else None
    if a==b:same+=1
    else:print('DIFF',m.name,len(a),None if b is None else len(b))
print('same',same)
print(t.extractfile('exec/cl1330_mt/tail08/walk139/linux/smi.py').read().decode())
