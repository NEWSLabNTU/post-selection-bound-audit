set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server-241
cd /home/thsxw
gpu_shared() {
  local uuid
  uuid=$(/usr/bin/nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)
  test "$uuid" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
}
gpu_shared
/usr/bin/python3 -I -B -S - <<'PY'
from pathlib import Path
import hashlib,io,zipfile,base64,json,os
def H(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise SystemExit('HOLD')
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
raw=base64.b64decode('@ZIP_BYTES@',validate=True)
g=base64.b64decode('@GRANT_BYTES@',validate=True)
need(H(raw)=='00114fe6cb27596df83d74671f81010f9165d69351b5a7467e65553530443800' and H(g)=='@GRANT_SHA@')
z=zipfile.ZipFile(io.BytesIO(raw))
manifest=z.read('FILES.json')
need(H(manifest)==json.loads(g)['manifest']=='b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b')
m=json.loads(manifest)
m['FILES.json']=H(manifest)
need(set(z.namelist())==set(m) and len(z.namelist())==len(m)==19)
E=Path('/home/thsxw/WF-O-CL1307-a01.entry')
G=Path('/home/thsxw/WF-O-CL1307-a01.grant.json')
need(all(not os.path.lexists(n) for n in (E,G,'WF_O_CL1306','WF-O-CL1307-a01')))
E.mkdir(mode=0o700)
for n,h in m.items():
    need(not Path(n).is_absolute() and '..' not in Path(n).parts)
    p=E/n
    if p.parent!=E and not p.parent.exists():p.parent.mkdir(mode=0o700)
    put(p,z.read(n))
    need(H(p.read_bytes())==h)
put(G,g)
for d in [p for p in E.iterdir() if p.is_dir()]+[E,E.parent]:
    fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
print('STAGED',len(m),H(manifest),H(G.read_bytes()))
PY
gpu_shared
date -Is
