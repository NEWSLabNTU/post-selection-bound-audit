nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
nproc; free -g | head -2; uptime
date -Iseconds
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
B=/home/thsxw/cl131/cl172_additivity; N=$B/run
ST=/home/thsxw/cl131/cl169_posthoc_s3/store
WT2=/home/thsxw/cl131/cl152_desc/out/window_quantities.csv
WT3=/home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv
test -d $B/sampler || { echo "STOP: sampler dir missing"; exit 3; }
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N && cd $N && echo '__B64__' | base64 -d > deploy_cl172.tar && tar -xf deploy_cl172.tar < /dev/null && sha256sum deploy_cl172.tar cl172_sampler.py cl172_analysis.py cl172_run.py tests/*.py
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk cl172_sampler.py e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08
chk $B/sampler/cl172_sampler.py e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08
chk $ST/store_s2.sha256 b914f72ac9c5f320bfeb5854f6a8c5a9794d5c9ba758477864ffd33b8a31fc26
chk $ST/store_s3.sha256 3b9115c42c0bcc75dd8b8efa2c27b816f6a257ed0971f9fcdb3113110bfd5a9b
chk $ST/store_s2.npz b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65
chk $ST/store_s3.npz 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0
grep -q "^b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65 " $ST/store_s2.sha256 || { echo "STOP: side file s2"; exit 4; }
grep -q "^75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0 " $ST/store_s3.sha256 || { echo "STOP: side file s3"; exit 4; }
chk $WT2 bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767
chk $WT3 31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d
$PY -B -c "import numpy, sys; print('numpy', numpy.__version__); print(sys.version)" < /dev/null
mkdir -p $N/tmp
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0
nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl172_sampler tests.test_cl172_analysis < /dev/null > $N/tests.log 2>&1
echo "tests_rc=\$?" > $N/stage.rc
grep -q "^tests_rc=0$" $N/stage.rc || exit 0
for S in s2 s3; do
  [ \$S = s2 ] && W=$WT2 || W=$WT3
  for R in r1 r2; do
    ( /usr/bin/time -v -o $N/\${S}_\${R}.time nice -n 19 $PY -B $N/cl172_run.py --store $ST/store_\$S.npz --windows \$W --seed \$S --out $N/\${S}_\${R} < /dev/null > $N/\${S}_\${R}.stdout 2> $N/\${S}_\${R}.stderr; echo "\${S}_\${R}_rc=\$?" >> $N/stage.rc ) &
  done
  wait
  ( cd $N/\${S}_r1 && sha256sum * ) > $N/\${S}_r1.sha256
  ( cd $N/\${S}_r2 && sha256sum * ) > $N/\${S}_r2.sha256
  if cmp -s $N/\${S}_r1.sha256 $N/\${S}_r2.sha256; then echo "\${S}_identical=1" >> $N/stage.rc; else echo "\${S}_identical=0" >> $N/stage.rc; fi
  grep -q "^\${S}_r1_rc=0$" $N/stage.rc && grep -q "^\${S}_r2_rc=0$" $N/stage.rc && grep -q "^\${S}_identical=1$" $N/stage.rc || { echo "stopped_after=\$S" >> $N/stage.rc; exit 0; }
done
echo "all_done=1" >> $N/stage.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 10; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150
date -Iseconds
echo === end
