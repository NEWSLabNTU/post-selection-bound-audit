set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
N=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
C="$N/private_ndpnet_s06_20261209/epoch32.ckpt"
O="$W/sample_ndpnet_20261006_terminal"
cd "$W"
test ! -e "$O"
test ! -e "$W/ledger_ndpnet_20261006"
test "$(cat runtime/ndp06_env_setup.exit)" = 0
echo 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b  '"$C" | sha256sum -c -
echo '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b  '"${C%/*}/training_config.json" | sha256sum -c -
echo '0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8  entry/predict_ledger_r4.py' | sha256sum -c -
echo '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a  entry/shared_actions.py' | sha256sum -c -
echo '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a  entry/registered_pool.py' | sha256sum -c -
echo '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  '"$N/native_v1/windows.jsonl" | sha256sum -c -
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
device=$(nvidia-smi --query-gpu=uuid --format=csv,noheader)
case "$device" in GPU-????????-????-????-????-????????????) ;; *) echo GPU_ID_UNEXPECTED; exit 2;; esac
test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" || { echo GPU_BUSY; exit 2; }
nvidia-smi --query-gpu=name,uuid,memory.free --format=csv,noheader
export CUDA_VISIBLE_DEVICES="$device" TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$W/venv/bin/python" -B entry/predict_ledger_243_ndpnet.py --model ndpnet --seed 20261006 --checkpoint "$C" --inputs "$N/native_v1" --output "$O" --device cuda:0 --rehearsal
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
