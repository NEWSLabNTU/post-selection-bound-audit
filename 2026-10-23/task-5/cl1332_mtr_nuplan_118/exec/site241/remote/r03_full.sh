nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W
test ! -e run_full.sh
cat > run_full.sh <<'EOF_R'
# full-scale rehearsal of one seed with constructed labels.  usage: run_full.sh 06|07
S=$1
W=/home/thsxw/cl829_mtr_scoring/site_20261225
L=/home/thsxw/cl829_mtr_scoring/ledgers_20261225
B=$W/r3/bundle_s$S/candidate_01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
case $S in
06) FI=dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed; CI=a133360fe8ad7760cacccb75037f12e82f98b1c381e6ffb231e5a0e916e09487; F=ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10; C=9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8;;
07) FI=cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0; CI=52259727145f76aafa0abeec19a40245b5d3c7a91545421cde0b55ea59048615; F=3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15; C=387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf;;
*) exit 9;; esac
n=0
until grep -q '^REHEARSAL PASS' $W/small_s06_b.log && grep -q "INDEX_SAME formal_s$S $FI" $W/index_all.log && grep -q "INDEX_SAME certificate_s$S $CI" $W/index_all.log; do
  grep -q '^REHEARSAL FAIL\|^REHEARSAL_END' $W/small_s06_b.log && ! grep -q '^REHEARSAL PASS' $W/small_s06_b.log && { echo SMALL_NOT_PASSED; echo FULL_END; exit 5; }
  grep -q "INDEX_DIFFERS\|LEDGER_DIFFERS" $W/index_all.log && { echo INDEX_NOT_SAME; echo FULL_END; exit 6; }
  n=$((n + 1)); [ $n -gt 720 ] && { echo WAITED_3H; echo FULL_END; exit 7; }; sleep 15; done
[ "$(df -BG --output=avail /home | tail -1 | tr -dc 0-9)" -ge 230 ] || { echo SPACE; echo FULL_END; exit 8; }
export PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $B
echo "$(date -Is) full $S start after $n waits"
[ -d /home/thsxw/cl829_mtr_scoring/rehearsal_s$S ] || mkdir /home/thsxw/cl829_mtr_scoring/rehearsal_s$S
$PY -B rehearse_mtr.py r3_full $L/prod_formal_s$S/index $FI $L/prod_certificate_s$S/index $CI $F $C full
echo "REHEARSE_RC $?"
echo "$(date -Is) full $S end"
du -sh /home/thsxw/cl829_mtr_scoring/rehearsal_s$S/r3_full
echo FULL_END
EOF_R
for S in 06 07; do setsid nohup taskset -c 0-7 nice -n 19 bash run_full.sh $S > full_s$S.log 2>&1 < /dev/null & echo "PID $S $!"; done
sleep 3
sed -n '/PASS R10/,$p' small_s06_b.log | cut -c1-240
tail -n 2 index_all.log
echo R03_END
