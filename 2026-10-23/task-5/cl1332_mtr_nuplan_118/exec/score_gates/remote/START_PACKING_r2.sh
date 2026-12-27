nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# label-free: the full packing comparison of seeds 06 and 07 after PACKING_TEST PASS; new folders, because the older serial chain already holds packing_s06 and packing_s07
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
grep -q '^PACKING_TEST PASS ' packing_r1/run.log
test ! -e packing_r1/full_s06; test ! -e packing_r1/full_s07; test ! -e packing_r1/run2.sh
cat > packing_r1/run2.sh <<'EOF_R'
set -u
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
export PYTHONPATH=$PWD/bundle:$PWD/packing_r1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY=/home/thsxw/cl820/cl823/venv/bin/python
F6="view/prod_formal_s06/index dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed"; C6="view/prod_certificate_s06/index a133360fe8ad7760cacccb75037f12e82f98b1c381e6ffb231e5a0e916e09487"
F7="view/prod_formal_s07/index cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0"; C7="view/prod_certificate_s07/index 52259727145f76aafa0abeec19a40245b5d3c7a91545421cde0b55ea59048615"
echo "$(date -Is) full start"
nice -n 10 $PY -B packing_r1/packing_parallel.py $F6 $C6 packing_r1/full_s06 9 > packing_r1/full_s06.out 2> packing_r1/full_s06.err & A=$!
nice -n 10 $PY -B packing_r1/packing_parallel.py $F7 $C7 packing_r1/full_s07 9 > packing_r1/full_s07.out 2> packing_r1/full_s07.err & Z=$!
wait $A; echo "$(date -Is) packing 06 rc $?"
wait $Z; echo "$(date -Is) packing 07 rc $?"
echo PACKING_END
EOF_R
setsid nohup bash packing_r1/run2.sh > packing_r1/run2.log 2>&1 < /dev/null &
sleep 3
cat packing_r1/run2.log
echo START_DONE
