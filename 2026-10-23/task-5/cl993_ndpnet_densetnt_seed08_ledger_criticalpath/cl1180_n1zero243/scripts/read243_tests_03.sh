nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only, except the checks of CPU rows and of the S0 file of seed 06, written under tests/t03
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; PY="$A/venv/bin/python -B"; export CUDA_VISIBLE_DEVICES=; echo "NOW $(date -Is)"; tail -8 $J/tests/t02/test_runner.txt; sed 's/"source_bytes.*npz_sha256/ ... npz_sha256/' $J/s0/extract.log
if [ -e $J/s0/formal_s0_20261006.json ] && ! [ -e $J/tests/t03 ]; then mkdir $J/tests/t03
for p in 1 2; do $PY $J/code/verify_s0.py $J/s0/formal_s0_20261006.npz $R/runs/a_20261006_p${p}_t1 $R/checks/formal_20261006_p$p.json; echo "EXIT $?"; done
$PY $J/code/check_zero.py $J/code/config_N1.json 20261006 $J/lists/cpu_small.txt $J/tests/t01/cpu_r5t $J/tests/t03/cpu.json $J/tests/t03/cpu.npz; echo "EXIT_CPU_ROWS $?"
$PY $J/code/check_zero.py $J/code/config_N1.json 20261007 $J/lists/cpu_small.txt $J/tests/t01/cpu_r5t $J/tests/t03/other_seed.json $J/tests/t03/other_seed.npz | cut -c1-600; echo "EXIT_OTHER_SEED (must be 2) ${PIPESTATUS[0]}"
$PY $J/code/check_zero.py $J/code/config_N1.json 20261006 $J/lists/card_two.txt $J/tests/t01/cpu_r5t $J/tests/t03/other_list.json $J/tests/t03/other_list.npz | cut -c1-300; echo "EXIT_OTHER_LIST (must be 2) ${PIPESTATUS[0]}"; fi
tail -4 $J/trial/trial.log | cut -c1-600; tail -2 $R/job.log | cut -c1-160; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
