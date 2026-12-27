nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W
test ! -e index_all.sh
cat > index_all.sh <<'EOF_R'
# builds the four indexes, each as soon as its copy is complete, and compares every digest with the one built on 118
W=/home/thsxw/cl829_mtr_scoring/site_20261225
L=/home/thsxw/cl829_mtr_scoring/ledgers_20261225
B=$W/r3/bundle_s06/candidate_01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
CACHE=/home/thsxw/cl788/full01_20261130_s05/full/cache
CSHA=7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d
export PYTHONPATH=$B PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $B
one() {
  n=0; until grep -q "^COPIED prod_$1 " $W/copy.log; do n=$((n + 1)); [ $n -gt 720 ] && { echo "$1 not copied in 2 h"; return; }; sleep 10; done
  echo "$(date -Is) $1 index start"
  echo "$2  $L/prod_$1/LEDGER.jsonl" | sha256sum -c --quiet && echo "$3  $L/prod_$1/HEADER.json" | sha256sum -c --quiet || { echo "$1 LEDGER_DIFFERS"; return; }
  $PY -B index_mtr_ledger.py $L/prod_$1 $2 ${1%_*} $CACHE $CSHA
  got=$(sha256sum $L/prod_$1/index/INDEX.json | cut -d' ' -f1)
  [ "$got" = "$4" ] && echo "$(date -Is) INDEX_SAME $1 $got" || echo "$(date -Is) INDEX_DIFFERS $1 $got"
}
one formal_s06 ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10 786864775ecdde87713db9a59463a1eba8ad5dbb9b39fee7f0604d8e37b4c71d dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed
one certificate_s06 9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8 f368d0ea045b52016f0ca0bb53db2600026f60174122e82276a067aff6e6536f a133360fe8ad7760cacccb75037f12e82f98b1c381e6ffb231e5a0e916e09487
one formal_s07 3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15 97188edbe0db49298d3b0b761832ff7371e4c062a475a8dc7d5b1fe8ef014096 cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0
one certificate_s07 387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf 577ce6055320768acbac714a3920a9315984482535e012a1c0d96890375a763e 52259727145f76aafa0abeec19a40245b5d3c7a91545421cde0b55ea59048615
echo INDEX_ALL_END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 bash index_all.sh > index_all.log 2>&1 < /dev/null &
echo "PID $!"
sleep 25
cat index_all.log
grep -o '"scientific_ledger": *[a-z]*' /home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s06/HEADER.json || true
ls /home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s06 | head
ls -d /home/thsxw/cl829_mtr_policy/*; ls /home/thsxw/cl829_mtr_policy/mtr_nuplan_policy31_rehearsal_r1/fake_real_outputs/fits/own_base | head -20; ls /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211
sha256sum /home/thsxw/cl829_mtr_policy/mtr_nuplan_policy31_rehearsal_r1/fake_real_outputs/fits/own_base/MANIFEST.json
(cd /home/thsxw/cl829_mtr_policy/blindfit_r3 && ls && ls code)
