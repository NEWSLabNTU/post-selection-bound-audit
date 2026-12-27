set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server-241
cd /home/thsxw
test ! -e "/tmp/tmux-$(id -u)/WFO1307a01"
gpu_clear() {
  local seen uuid
  uuid=$(/usr/bin/nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)
  test "$uuid" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
  seen=$(/usr/bin/nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits)
  test -z "$seen"
}
gpu_clear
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
need(H(raw)=='d45b068a096eca062ce6949648e81b89507bde926c360d2f54a176ecbd3246cf' and H(g)=='@GRANT_SHA@')
z=zipfile.ZipFile(io.BytesIO(raw))
manifest=z.read('FILES.json')
need(H(manifest)==json.loads(g)['manifest']=='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f')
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
gpu_clear
date -Is
/usr/bin/tmux -L WFO1307a01 -f /dev/null new-session -d -s WF-O-CL1307-a01 -x 180 -y 40 /bin/bash --noprofile --norc /home/thsxw/WF-O-CL1307-a01.entry/outer.sh 1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f @GRANT_SHA@
