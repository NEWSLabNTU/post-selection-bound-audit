set -eu
umask 077
P=/mnt/disk1/thsxw
W="$P/ndpnet_densetnt_evalprep_20261203"
S="$P/ndpnet_densetnt_evalprep_20261203_s08_20261211"
I="$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210/native_v1"
N="$HOME/labdrive_home/ndpnet_densetnt_evalprep_20261203/private_ndpnet_s08_20261211"
date -Is
test "$(findmnt -T "$P" -n -o SOURCE)" = /dev/sda1
test "$(nvidia-smi --query-gpu=uuid --format=csv,noheader)" = GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
nvidia-smi --query-gpu=memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
free=$(df -B1 --output=avail "$P" | tail -n1)
size=$(du -s -B1 "$W/ledger_ndpnet_20261006" | cut -f1)
echo "CAPACITY free=$free s06=$size"
test "$free" -gt "$((2*size))"
test "$(findmnt -T "$N" -n -o TARGET)" = "$HOME/labdrive_home"
test ! -e "$S"
sha256sum -c <<EOF
91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17  $N/epoch32.ckpt
49b45376ec0026359e0bd63fb6360fcb9f71e35be591551d0a577ec75cfb3e65  $N/training_config.json
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  $I/windows.jsonl
c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2  $W/entry/predict_ledger_243_ndpnet_s07_progress.py
36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a  $W/entry/shared_actions.py
d36b6404b861e8633e5b87f4d5eda4a11cea2f8766ca4940c7d2aa325aedf293  $W/entry/readback_ledger.py
EOF
mkdir -m 700 "$S"
mkdir -m 700 "$S/weights" "$S/native_v1"
cp -- "$N/epoch32.ckpt" "$N/training_config.json" "$S/weights/"
sha256sum -c <<EOF
91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17  $S/weights/epoch32.ckpt
49b45376ec0026359e0bd63fb6360fcb9f71e35be591551d0a577ec75cfb3e65  $S/weights/training_config.json
EOF
nice -n 15 ionice -c 2 -n 7 python3 -I -B - "$I" "$S" <<'PY'
import gzip,hashlib,json,sys
from pathlib import Path
src,s=map(Path,sys.argv[1:])
dst=s/'native_v1'
cfg=json.loads((s/'weights/training_config.json').read_bytes())
assert (cfg['seed'],cfg['members'])==(20261008,387903)
idx=(src/'windows.jsonl').read_bytes()
rows=[json.loads(x) for x in idx.splitlines()]
assert (len(rows),sum(1+(len(r['roster'])-1)*(2+len(r['outside'])) for r in rows))==(5858,3299254)
for r in rows:
 rel=Path(r['payload'])
 f=(src/rel).resolve()
 assert not rel.is_absolute() and '..' not in rel.parts and f.is_relative_to(src.resolve())
 data=f.read_bytes()
 assert hashlib.sha256(gzip.decompress(data)).hexdigest()==r['payload_sha256'],rel
 target=dst/rel
 target.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
 with target.open('xb') as out: out.write(data)
with (dst/'windows.jsonl').open('xb') as out: out.write(idx)
print('NDP08_INPUTS_STAGED',len(rows),hashlib.sha256((dst/'windows.jsonl').read_bytes()).hexdigest(),flush=True)
PY
cat > "$S/run.sh" <<'CL1017_LAUNCH'
#!/bin/bash
# Seed 08, one run authorized by CL1017.
set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
S="/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211"
C="$S/weights/epoch32.ckpt"
A="$W/entry/predict_ledger_243_ndpnet_s07_progress.py"
I="$S/native_v1"
O="$S/ledger_ndpnet_20261008"
G=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
test ! -e "$O"
test "$(findmnt -T "$S" -n -o SOURCE)" = /dev/sda1
test "$(nvidia-smi --query-gpu=uuid --format=csv,noheader)" = "$G"
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
df -B1 --output=avail "$S"
sha256sum -c <<EOF_SUMS
91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17  $C
49b45376ec0026359e0bd63fb6360fcb9f71e35be591551d0a577ec75cfb3e65  $S/weights/training_config.json
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  $I/windows.jsonl
c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2  $A
36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a  $W/entry/shared_actions.py
d36b6404b861e8633e5b87f4d5eda4a11cea2f8766ca4940c7d2aa325aedf293  $W/entry/readback_ledger.py
EOF_SUMS
cd "$W"
export CUDA_VISIBLE_DEVICES="$G" PYTHONDONTWRITEBYTECODE=1 TMPDIR="$S" XDG_CACHE_HOME="$S" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$W/venv/bin/python" -B "$A" --model ndpnet --seed 20261008 --checkpoint "$C" --inputs "$I" --output "$O" --device cuda:0
CUDA_VISIBLE_DEVICES= "$W/venv/bin/python" -B entry/readback_ledger.py --ledger "$O" --index "$I/windows.jsonl" --model ndpnet --seed 20261008 --checkpoint-sha 91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17 --adapter-sha c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2 --actions-sha 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
echo NDP08_FORMAL_READBACK_COMPLETE
CL1017_LAUNCH
echo '1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f  run.sh' | (cd "$S" && sha256sum -c)
bash -n "$S/run.sh"
test ! -e "$S/ledger_ndpnet_20261008"
date -Is
nohup bash -c 's=$1; bash "$s/run.sh"; rc=$?; printf "EXIT %s\n" "$rc" >"$s/exit.txt"; exit "$rc"' _ "$S" >"$S/production.log" 2>&1 </dev/null &
echo "NDP08_LAUNCHED PID $!"
