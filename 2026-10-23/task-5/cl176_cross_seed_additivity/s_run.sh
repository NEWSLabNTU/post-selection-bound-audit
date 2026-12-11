nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C7=/home/thsxw/cl131/formal_s20261007; C168=/home/thsxw/cl131/cl168_cross_seed; ST=/home/thsxw/cl131/cl169_posthoc_s3/store
R172=/home/thsxw/cl131/cl172_additivity/run
B=/home/thsxw/cl131/cl176_cross_seed; T=$B/tests_stage; N=$B/run
test -e $N && { echo "STOP: $N exists"; exit 3; }
grep -q "^OK$" $T/tests.log || { echo "STOP: tests not OK"; exit 3; }
mkdir -p $N/tmp && cp $T/cl176_cross.py $T/cl172_analysis.py $T/cl172_sampler.py $N/
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $N/cl176_cross.py 20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d
chk $N/cl172_analysis.py 60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f
chk $N/cl172_sampler.py e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08
chk $C168/cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk $C168/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk $C168/inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
chk $ST/store_s2.npz b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65
chk $ST/store_s3.npz 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0
chk /home/thsxw/cl131/cl152_desc/out/window_quantities.csv bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767
chk /home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv 31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d
chk $R172/s2_r1/PER_WINDOW_B7_s2.csv 816586c3a030d076fafc81b6f1d565d48cc9fe8fc6e9a1c74aa81d6c9e1d05cb
chk $R172/s3_r1/PER_WINDOW_B7_s3.csv a40228d9cbc3c3b998195882451e7798eb129247e64027e453cfe6fccb0de916
chk $C168/out/T3_oracle_transfer.csv 44e693ac92d80100ce00f653006ba81f18e67487caf43d5674a6909afd75c897
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$C7/code PYTHONHASHSEED=0
for R in r1 r2; do
  ( /usr/bin/time -v -o $N/\$R.time nice -n 19 $PY -B $N/cl176_cross.py --cl172-analysis $N/cl172_analysis.py --cl152 $C168/cl152_desc.py --scorer-dir $C168/cl100_f3_scorer --stat-inference $C168/stat_inference.py --city-csv $C168/inputs/development_v2_full_recordings.csv --store-2 $ST/store_s2.npz --store-3 $ST/store_s3.npz --windows-2 /home/thsxw/cl131/cl152_desc/out/window_quantities.csv --windows-3 /home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv --b7-2 $R172/s2_r1/PER_WINDOW_B7_s2.csv --b7-3 $R172/s3_r1/PER_WINDOW_B7_s3.csv --cl168-t3 $C168/out/T3_oracle_transfer.csv --out $N/\$R < /dev/null > $N/\$R.stdout 2> $N/\$R.stderr; echo "\${R}_rc=\$?" >> $N/stage.rc ) &
done
wait
( cd $N/r1 && sha256sum * ) > $N/r1.sha256
( cd $N/r2 && sha256sum * ) > $N/r2.sha256
cmp -s $N/r1.sha256 $N/r2.sha256 && echo "identical=1" >> $N/stage.rc || echo "identical=0" >> $N/stage.rc
echo "all_done=1" >> $N/stage.rc
RUN
sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo started
date -Iseconds
