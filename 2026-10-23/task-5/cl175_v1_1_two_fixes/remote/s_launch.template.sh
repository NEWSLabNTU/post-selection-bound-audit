date -Iseconds
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
uptime; free -g | head -2
P=/home/thsxw/cl131/policy_pipeline_v1_0
C3=/home/thsxw/cl131/cl173_converter/code
O=/home/thsxw/cl131/policy_pipeline_v1_1/code/cl162/labels.py
V=/home/thsxw/cl131/policy_pipeline_v1_1_cl175
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $V && { echo "STOP: $V exists"; exit 3; }
chk() { echo "$2  $1" | sha256sum -c - || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $P/code_s2/deploy_cl162_stage2.tar 55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751
chk $P/features/MANIFEST.json 9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed
chk $P/labels/planted/HEADER.json d6d3f7c7a34d43ef7f9dfab7a6731ad4c49b07a2fc083c66cec0aa40e66640c9
chk $O 20be73b6192c2d95dfcdb4c490db7c0311b463cbbb41e101902bdeb3142dc2fc
chk $C3/deploy_cl173.tar d9278b1f5df271d11231f561969c9dcbada8707f5276c8fe89d21fbd642005be
chk $C3/tests/test_cl173.py 8dbd4d99d0d936c0a326cd1ca06e8744f0ad189c60ca4d84811a2498337ea80d
mkdir -p $V/code $V/tests_cl175 $V/runs $V/logs $V/tmp
cd $V/code && echo '__B64V__' | base64 -d > deploy_v1_1_cl175.tar && chk $V/code/deploy_v1_1_cl175.tar __SHAV__ && tar -xf deploy_v1_1_cl175.tar < /dev/null
cd $V/tests_cl175 && echo '__B64T__' | base64 -d > deploy_tests_cl175.tar && chk $V/tests_cl175/deploy_tests_cl175.tar __SHAT__ && tar -xf deploy_tests_cl175.tar < /dev/null
sha256sum $V/code/cl162/labels.py $V/tests_cl175/test_cl175.py
echo "== new v1.1 vs v1.0 code_s2, file by file"
( cd $P/code_s2 && find . -type f ! -name "deploy_*.tar" ! -path "*__pycache__*" | sort ) > $V/logs/v10_files.txt
( cd $V/code && find . -type f ! -name "deploy_*.tar" ! -path "*__pycache__*" | sort ) > $V/logs/v11_files.txt
cmp -s $V/logs/v10_files.txt $V/logs/v11_files.txt && echo "same file list ($(wc -l < $V/logs/v10_files.txt) files)" || diff $V/logs/v10_files.txt $V/logs/v11_files.txt
while read f; do cmp -s "$P/code_s2/$f" "$V/code/$f" || echo "DIFFERS: $f"; done < $V/logs/v10_files.txt
( cd $V/code && find . -type f ! -name "deploy_*.tar" | sort | xargs sha256sum ) > $V/logs/v11_sha256.txt
echo "== unit tests (CPU)"
export CUDA_VISIBLE_DEVICES=
cd $V/code && CL162_INPUTS=$V/code/inputs TMPDIR=$V/tmp nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl162 > $V/logs/test_cl162.log 2>&1; echo "test_cl162_rc=$?"; grep -E "^Ran|^OK|FAIL" $V/logs/test_cl162.log
cd $C3 && CL162_CODE=$P/code_s2 CL162_V11_CODE=$V/code TMPDIR=$V/tmp nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl173 > $V/logs/test_cl173.log 2>&1; echo "test_cl173_rc=$?"; grep -E "^Ran|^OK|FAIL" $V/logs/test_cl173.log
cd $C3 && PYTHONPATH=$V/tests_cl175 CL162_CODE=$P/code_s2 CL162_V11_CODE=$V/code CL173_V11_LABELS=$O TMPDIR=$V/tmp nice -n 19 $PY -B -W ignore -m unittest -v test_cl175 > $V/logs/test_cl175.log 2>&1; echo "test_cl175_rc=$?"; grep -E "^Ran|^OK|FAIL|ok$" $V/logs/test_cl175.log
cat > $V/run.sh <<RUN
cd $V/code
export CUDA_VISIBLE_DEVICES= TMPDIR=$V/tmp OMP_NUM_THREADS=6 MKL_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
/usr/bin/time -v -o $V/logs/planted_r.time nice -n 19 $PY -B -m cl162.run_pipeline --matched $V/code/inputs/development_v2_matched_recordings.csv --stat-inference $V/code/inputs/stat_inference.py --features $P/features --budgets 10,20,40 --threads 6 --device cpu --labels $P/labels/planted --out $V/runs/planted_r --timing $V/logs/planted_r.timing.json < /dev/null > $V/logs/planted_r.stdout 2> $V/logs/planted_r.stderr
echo "planted_r_rc=\$?" >> $V/run.rc
nf=\$(cd $P/runs/planted_r && find . -type f | wc -l); nv=\$(cd $V/runs/planted_r && find . -type f | wc -l)
diff -rq $P/runs/planted_r $V/runs/planted_r > $V/logs/repro_diff_detail.txt; echo "diff_rc=\$?" >> $V/run.rc
echo "files_v10=\$nf files_v11=\$nv diff_lines=\$(wc -l < $V/logs/repro_diff_detail.txt)" > $V/logs/repro_diff.txt
( cd $P/runs/planted_r && find . -type f | sort | xargs sha256sum ) > $V/logs/v10_planted_r_sha256.txt
( cd $V/runs/planted_r && find . -type f | sort | xargs sha256sum ) > $V/logs/v11_planted_r_sha256.txt
cmp -s $V/logs/v10_planted_r_sha256.txt $V/logs/v11_planted_r_sha256.txt && echo "sha_lists_identical=1" >> $V/run.rc || echo "sha_lists_identical=0" >> $V/run.rc
echo "all_done=1" >> $V/run.rc
RUN
sha256sum $V/run.sh
grep -q "^OK" $V/logs/test_cl162.log && grep -q "^OK" $V/logs/test_cl173.log && grep -q "^OK" $V/logs/test_cl175.log || { echo "STOP: a unit test failed; rerun not started"; exit 9; }
nohup setsid sh $V/run.sh < /dev/null > $V/logs/run_wrapper.log 2>&1 &
echo $! > $V/run.pid
sleep 15; ps -o pid,etime,args --ppid $(cat $V/run.pid) | cut -c1-120
echo === end
