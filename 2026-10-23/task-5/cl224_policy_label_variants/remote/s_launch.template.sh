date -Iseconds
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
uptime; free -g | head -2; nproc
P=/home/thsxw/cl131/policy_pipeline_v1_0
V11=/home/thsxw/cl131/policy_pipeline_v1_1_cl175
V=/home/thsxw/cl131/policy_pipeline_v1_2_cl224
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $V && { echo "STOP: $V exists"; exit 3; }
chk() { echo "$2  $1" | sha256sum -c - || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $V11/code/deploy_v1_1_cl175.tar 74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936
chk $P/features/MANIFEST.json 9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed
chk $P/labels/planted/HEADER.json d6d3f7c7a34d43ef7f9dfab7a6731ad4c49b07a2fc083c66cec0aa40e66640c9
grep -q '"synthetic": true' $P/labels/planted/HEADER.json || { echo "STOP: planted table not synthetic-marked"; exit 5; }
sha256sum $V11/runs/planted_r/MANIFEST.json
mkdir -p $V/code $V/runs $V/logs $V/tmp
cd $V/code && echo '__B64__' | base64 -d > deploy_v1_2_cl224.tar && chk $V/code/deploy_v1_2_cl224.tar __SHA__ && tar -xf deploy_v1_2_cl224.tar < /dev/null
( cd $V/code && find . -type f ! -name "deploy_*.tar" | sort | xargs sha256sum ) > $V/logs/v12_sha256.txt
echo "== CL224 tests T1-T8 on the CL162 fixture (CPU)"
export CUDA_VISIBLE_DEVICES=
cd $V/code && CL162_INPUTS=$V/code/inputs CL224_V11_CODE=$V11/code TMPDIR=$V/tmp nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl224 > $V/logs/test_cl224.log 2>&1; echo "test_cl224_rc=$?"; grep -E "^Ran|^OK|FAIL|ERROR" $V/logs/test_cl224.log
grep -q "^OK" $V/logs/test_cl224.log || { echo "STOP: a test failed; planted runs not started"; exit 9; }
cat > $V/run.sh <<RUN
cd $V/code
export CUDA_VISIBLE_DEVICES= TMPDIR=$V/tmp OMP_NUM_THREADS=6 MKL_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
COMMON="--matched $V/code/inputs/development_v2_matched_recordings.csv --stat-inference $V/code/inputs/stat_inference.py --features $P/features --budgets 10,20,40 --threads 6 --device cpu --labels $P/labels/planted"
( /usr/bin/time -v -o $V/logs/own.time nice -n 19 $PY -B -m cl162.run_pipeline \$COMMON --label-variant own --out $V/runs/own --timing $V/logs/own.timing.json < /dev/null > $V/logs/own.stdout 2> $V/logs/own.stderr; echo "own_rc=\$?" >> $V/run.rc ) &
( /usr/bin/time -v -o $V/logs/additive.time nice -n 19 $PY -B -m cl162.run_pipeline \$COMMON --label-variant additive --diag-out $V/runs/diag_additive --out $V/runs/additive --timing $V/logs/additive.timing.json < /dev/null > $V/logs/additive.stdout 2> $V/logs/additive.stderr; echo "additive_rc=\$?" >> $V/run.rc ) &
( /usr/bin/time -v -o $V/logs/loso_mean.time nice -n 19 $PY -B -m cl162.run_pipeline \$COMMON --label-variant loso_mean --diag-out $V/runs/diag_loso_mean --out $V/runs/loso_mean --timing $V/logs/loso_mean.timing.json < /dev/null > $V/logs/loso_mean.stdout 2> $V/logs/loso_mean.stderr; echo "loso_mean_rc=\$?" >> $V/run.rc ) &
wait
( cd $V11/runs/planted_r && find . -type f | sort | xargs sha256sum ) > $V/logs/v11_planted_r_sha256.txt
for r in own additive loso_mean; do
  ( cd $V/runs/\$r && find . -type f | sort | xargs sha256sum ) > $V/logs/\${r}_sha256.txt
  diff -rq $V11/runs/planted_r $V/runs/\$r > $V/logs/\${r}_vs_v11_diff.txt; echo "\${r}_vs_v11_diff_rc=\$?" >> $V/run.rc
  cmp -s $V/logs/v11_planted_r_sha256.txt $V/logs/\${r}_sha256.txt && echo "\${r}_sha_list_identical_to_v11=1" >> $V/run.rc || echo "\${r}_sha_list_identical_to_v11=0" >> $V/run.rc
done
for r in additive loso_mean; do ( cd $V/runs/diag_\$r && find . -type f | sort | xargs sha256sum ) > $V/logs/diag_\${r}_sha256.txt; done
echo "all_done=1" >> $V/run.rc
RUN
sha256sum $V/run.sh
nohup setsid sh $V/run.sh < /dev/null > $V/logs/run_wrapper.log 2>&1 &
echo $! > $V/run.pid
sleep 20; ps -o pid,etime,args --ppid $(cat $V/run.pid) | cut -c1-150
echo === end
