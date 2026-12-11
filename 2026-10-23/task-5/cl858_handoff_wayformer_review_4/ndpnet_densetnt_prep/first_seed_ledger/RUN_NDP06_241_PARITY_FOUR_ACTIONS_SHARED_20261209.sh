set -eu
W=/home/thsxw/ndpnet_densetnt_evalprep_20261203/ndp_241_lab_parity
N=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
C="$N/private_ndpnet_s06_20261209/epoch32.ckpt"
O="$W/sample_ndpnet_20261006_terminal_r2"
cd "$W"
test ! -e "$O"
test ! -e "$W/ledger_ndpnet_20261006"
test -x "$W/venv/bin/python"
if ! test -d "$W/native_v1"; then
"$W/venv/bin/python" -B - "$N/native_history_complete_v1.tar" "$W" <<'PY'
from pathlib import Path
import hashlib,re,shutil,sys,tarfile
archive=Path(sys.argv[1]);w=Path(sys.argv[2]);stage=w/'native_archive_stage_20261209'
assert archive.stat().st_size==2661324800 and not (w/'native_v1').exists()
stage.mkdir(mode=0o700)
with archive.open('rb') as raw:
 h=hashlib.sha256()
 class Input:
  def read(self,n=-1):
   b=raw.read(n);h.update(b);return b
 inp=Input()
 paths=set()
 with tarfile.open(fileobj=inp,mode='r|') as t:
  for m in t:
   name=m.name.removeprefix('./')
   if m.isdir():
    continue
   if not (name=='native_v1/windows.jsonl' or re.fullmatch(r'native_v1/payloads/[0-9a-f]+[.]pb[.]gz',name)):
    continue
   assert m.isfile(),name
   assert name not in paths
   paths.add(name)
   out=stage/name;out.parent.mkdir(parents=True,exist_ok=True)
   with t.extractfile(m) as r,out.open('xb') as f:
    shutil.copyfileobj(r,f)
 while inp.read(8*1024*1024):
  pass
 assert h.hexdigest()=='83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794',h.hexdigest()
ix=stage/'native_v1/windows.jsonl'
v=ix.read_bytes()
assert hashlib.sha256(v).hexdigest()=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
assert len(paths)==5859 and len(v.splitlines())==5858
(stage/'native_v1').rename(w/'native_v1')
stage.rmdir()
print('NDP06_NATIVE_ARCHIVE_STAGED 5858',h.hexdigest(),flush=True)
PY

fi

echo 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b  '"$C" | sha256sum -c -
echo '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b  '"${C%/*}/training_config.json" | sha256sum -c -
echo '0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8  entry/predict_ledger_r4.py' | sha256sum -c -
echo '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a  entry/shared_actions.py' | sha256sum -c -
echo '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a  entry/registered_pool.py' | sha256sum -c -
echo '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  '"$W/native_v1/windows.jsonl" | sha256sum -c -
"$W/venv/bin/python" -B - <<'PY'
from pathlib import Path
import hashlib
p=Path('entry/predict_ledger_r4.py')
s=p.read_bytes()
old=b"Path('/home/thsxw/ndpnet_womd_prep_20261202')"
new=("Path("+repr(str(Path.cwd()/'sources'))+")").encode()
assert s.count(old)==1
t=s.replace(old,new,1)
p=Path('entry/predict_ledger_243_ndpnet.py')
if p.exists():
    assert p.read_bytes()==t
else:
    with p.open('xb') as f: f.write(t)
print('ADAPTER',hashlib.sha256(t).hexdigest())
PY
device=$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)
test "$device" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
free=$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)
printf 'GPU0_FREE_MIB=%s\n' "$free"
test "$free" -ge 5120 || { echo GPU0_HEADROOM_INSUFFICIENT; exit 2; }
nvidia-smi -i 0 --query-gpu=name,uuid,memory.free --format=csv,noheader
export CUDA_VISIBLE_DEVICES="$device" TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$W/venv/bin/python" -B entry/predict_ledger_243_ndpnet.py --model ndpnet --seed 20261006 --checkpoint "$C" --inputs "$W/native_v1" --output "$O" --device cuda:0 --rehearsal
"$W/venv/bin/python" -B - "$O" <<'PY'
from pathlib import Path
import hashlib,json,sqlite3,sys
p=Path(sys.argv[1])
r=json.loads((p/'receipt.json').read_bytes())
with sqlite3.connect((p/'predictions.sqlite').as_uri()+'?mode=ro',uri=True) as db:
    rows=db.execute('SELECT action,length(xy60),length(scores) FROM predictions ORDER BY action').fetchall()
assert r['model']=='ndpnet' and r['seed']==20261006 and r['predictions']==len(rows)==4
assert all(x[1:]==(5760,48) for x in rows)
assert r['prediction_sha256']==hashlib.sha256((p/'predictions.sqlite').read_bytes()).hexdigest()
print('NDP06_SAMPLE_READBACK_PASS',r['checkpoint_sha256'],r['prediction_sha256'],[x[0] for x in rows])
PY

"$W/venv/bin/python" -B - "$O/predictions.sqlite" <<'PARITY'
from pathlib import Path
import hashlib,json,sqlite3,sys
p=Path(sys.argv[1])
expected=json.loads('[["637f20cafde22ff8","D:1",3,"75ae5c30e5e42109a155a481c3b8b1cb104fdc1c8746a355e64383ae749bb219","91652a26d72c987f5428c9da20bdf8467f8bb92d8e74d7995a08f74fb102d416"],["637f20cafde22ff8","O:1",5,"1c2c62649e7026feb913e4894c3d1e928ceead767bf278fc537258c1f5176b2e","247d95fb252a744c37d5cf9da04f44f36430578263ecd5fa27919faaacea44d1"],["637f20cafde22ff8","R:1:0",3,"182836f430e18f53d8f6ab3fb7f1f0fd212a0ff088f6e47401b5da6f4a5ca4a8","a73c9b8c0c69ebefada80a0de1303aa707293194abd7eaf91058aa467d3417c5"],["637f20cafde22ff8","S0",5,"071b41190f7b123760e311fc6a8d1630e886380b6c14d42afd30bdb32f4b0b7a","247d95fb252a744c37d5cf9da04f44f36430578263ecd5fa27919faaacea44d1"]]')
with sqlite3.connect(p.as_uri()+"?mode=ro",uri=True) as db:
    rows=db.execute("SELECT window_id,action,top_index,xy60,scores FROM predictions ORDER BY window_id,action").fetchall()
actual=[[w,a,t,hashlib.sha256(x).hexdigest(),hashlib.sha256(s).hexdigest()] for w,a,t,x,s in rows]
if actual!=expected:
    raise SystemExit("241 and 243 four-action byte-level output differs")
print("NDP06_241_243_PARITY_PASS",len(rows))
PARITY
