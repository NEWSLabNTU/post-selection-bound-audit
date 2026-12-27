"""PC, offline. The kit that will be sent against the present files. check_kit.py TAG"""
import sys,tarfile
from pathlib import Path
from common import sha
W=Path(__file__).resolve().parent;E=W.parents[2]
raw=(W/('kit139_'+sys.argv[1]+'.tar')).read_bytes();print('tar',sha(raw),len(raw))
bad=0
with tarfile.open(W/('kit139_'+sys.argv[1]+'.tar')) as t:
    names=[m for m in t.getmembers() if m.isfile()];other=[m.name for m in t.getmembers() if not (m.isfile() or m.isdir())]
    body={m.name.removeprefix('./'):t.extractfile(m).read() for m in names}
listed=body['KIT.sha256'];print('list',sha(listed),'entries',len(listed.splitlines()),'files',len(body),'neither file nor folder',other)
for l in listed.decode().splitlines():
    h,n=l.split(' ',1);n=n.lstrip(' *').removeprefix('./');bad+=sha(body[n])!=h
print('entries that differ from the list',bad)
for n in sorted(body):
    if '/tail08/b08' in n:
        q=E.parent/n if (E.parent/n).exists() else None;print(n,'same as present' if q and q.read_bytes()==body[n] else 'DIFFERENT OR MISSING')
diff=[n for n in body if (E.parent/n).exists() and (E.parent/n).read_bytes()!=body[n]];missing=[n for n in body if not (E.parent/n).exists()]
print('different from present',diff);print('not in the exec folder',missing[:20],len(missing));print('absolute or upward names',[n for n in body if n.startswith('/') or '..' in n])
