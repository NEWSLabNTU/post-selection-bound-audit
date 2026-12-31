nvidia-smi -h >/dev/null || exit 1
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=/home/thsxw/cl829_mtr_scoring
cd "$W"
B=$W/site_20261225/r3/bundle_s06/candidate_01
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08
A=$W/dev08_c5_20261231_01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
CACHE=/home/thsxw/cl788/full01_20261130_s05/full/cache
CSHA=7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d
ISHA=cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
mkdir -m700 "$A"
cd "$A"
exec 2>index.err
sha256sum -c --quiet <<EOF
f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e  $B/index_mtr_ledger.py
1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782  $B/wfledger/__init__.py
14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f  $B/wfledger/history.py
feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567  $B/wfledger/ledger.py
3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65  $B/wfledger/storage.py
0f8a9a0f7949196f5416743bd8a221fdb25a6e7a7e4fdc2aab984481cbeca631  $L/HEADER.json
EOF
echo SOFTWARE_HEADER_BOUND
mkdir prod_formal_s08
cd prod_formal_s08
for n in w HEADER.json LEDGER.jsonl; do ln -s "$L/$n" "$n"; done
if test -r "$L/index/INDEX.json"; then
  ln -s "$L/index" index
else
  PYTHONPATH=$B "$PY" -B -s "$B/index_mtr_ledger.py" "$PWD" a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962 formal "$CACHE" "$CSHA" >"$A/index.out"
fi
echo "$ISHA  index/INDEX.json" | sha256sum -c --quiet
echo I01_MATCH
date -Is
