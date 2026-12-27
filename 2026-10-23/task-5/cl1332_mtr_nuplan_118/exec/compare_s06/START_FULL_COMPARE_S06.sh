nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# seed 06, formal against certificate over all actions with the program of seed 07; label-free, CPU only, both ledgers read only.
# Now: test on the three stored check pairs of seed 06.  The full run waits until the comparison of seed 07 has ended, so it never runs beside
# the certificate ledger of seed 07 or its read-back.
set -euo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
D=$P/full_compare_s06
date -Is
[ "$(hostname)" = newslab-118-server ]
test ! -e $D
mkdir $D
cd $D
cp $P/full_compare_s07/compare_ledgers.py $P/full_compare_s07/top1_gap.py $P/full_compare_s07/full_compare_r2.py $P/full_compare_s07/SUMS.txt .
echo '0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b  full_compare_r2.py' | sha256sum -c
sha256sum -c SUMS.txt
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
printf '%s  %s\n' ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10 $L/prod_formal_s06/LEDGER.jsonl \
  786864775ecdde87713db9a59463a1eba8ad5dbb9b39fee7f0604d8e37b4c71d $L/prod_formal_s06/HEADER.json \
  9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8 $L/prod_certificate_s06/LEDGER.jsonl \
  f368d0ea045b52016f0ca0bb53db2600026f60174122e82276a067aff6e6536f $L/prod_certificate_s06/HEADER.json > LEDGERS_S06.txt
sha256sum -c LEDGERS_S06.txt
cat > run_full_s06.sh <<'EOF_D'
# waits for the end of the comparison of seed 07, then compares the two production ledgers of seed 06 once; CPU only
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $P/full_compare_s06 || exit 2
for i in $(seq 1 5760); do grep -q 'FULL_EXIT\|FULL_NOT_RUN' $P/full_compare_s07/run_full_s07.log && break; sleep 30; done
if grep -q 'FULL_EXIT' $P/full_compare_s07/run_full_s07.log; then
  echo "$(date -Is) full start"
  sha256sum -c --quiet LEDGERS_S06.txt && nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B full_compare_r2.py $L/prod_formal_s06 $L/prod_certificate_s06 formal_vs_certificate_s06 FULL_formal_vs_certificate_s06.json 6 windows=2915 actions=2563170 labels_read=False checkpoint_sha256=d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb
  echo "$(date -Is) FULL_EXIT $?"
else
  echo "$(date -Is) FULL_NOT_RUN"
fi
EOF_D
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY="nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B full_compare_r2.py"
C="windows=32 actions=18832 top1_changes=0 kept_set_changes=0"
$PY $O/gpu1_formal_off_s06 $O/gpu1_cert_off_s06 K6b TEST_K6b.json 2 $C bitwise_equal_actions=0 all64_above_0.1mm=43 all64_above_1mm=22
$PY $O/gpu1_formal_off_s06 $O/gpu1_formal_perm_s06 K5 TEST_K5.json 2 $C bitwise_equal_actions=17180 all64_above_0.1mm=5 all64_above_1mm=2 | grep -v SELFTEST
$PY $O/gpu1_formal_off_s06 $O/gpu1_formal_batch64_s06 K6a TEST_K6a.json 2 $C bitwise_equal_actions=687 all64_above_0.1mm=52 all64_above_1mm=18 | grep -v SELFTEST
date -Is
setsid nohup bash run_full_s06.sh > run_full_s06.log 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 2
cat run_full_s06.log
ps -u thsxw -o pid,etime,args | grep '[r]un_full_s0' | cut -c1-120
echo START_DONE
