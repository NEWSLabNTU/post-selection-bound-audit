date -Iseconds
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
df -BG /home | tail -1; free -g | head -2; nproc; uptime
P=/home/thsxw/cl131/policy_pipeline_v1_0
N=/home/thsxw/cl131/cl173_converter
V=/home/thsxw/cl131/policy_pipeline_v1_1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
S2=/home/thsxw/cl131/cl151_scoring/out
S3=/home/thsxw/cl131/formal_s20261008/cl167/scoring/out
ST=/home/thsxw/cl131/cl169_posthoc_s3/store
C=/home/thsxw/cl131/formal_s20261007/cache_v2
L2=/home/thsxw/cl131/formal_s20261007/ledger
L3=/home/thsxw/cl131/formal_s20261008/ledger
test -e $N && { echo "STOP: $N exists"; exit 3; }
test -e $V && { echo "STOP: $V exists"; exit 3; }
FREE=$(df -BG --output=avail /home | tail -1 | tr -dc 0-9); [ "$FREE" -ge 20 ] || { echo "STOP: less than 20 GB free"; exit 6; }
chk() { echo "$2  $1" | sha256sum -c - || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $P/code_s2/deploy_cl162_stage2.tar 55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751
chk $P/features/MANIFEST.json 9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed
chk $P/labels/heavy/HEADER.json 3a03a21eb7228d2f5b3647c887ccb4bc02d773afeb272dde95cc7e58f82f39fa
chk $P/labels/planted/HEADER.json d6d3f7c7a34d43ef7f9dfab7a6731ad4c49b07a2fc083c66cec0aa40e66640c9
chk $P/labels/noise/HEADER.json d5a4fedeaa22edfca308da35afd438402f8321b1f03946eea4f7995327ed36be
chk $S2/actions.csv c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be
chk $S2/windows.csv 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe
chk $S3/windows.csv 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736
chk $ST/store_s2.npz b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65
chk $ST/store_s3.npz 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0
chk $C/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $L2/HEADER.json 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
chk $L3/HEADER.json 9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42
A3=$(sha256sum $S3/actions.csv | cut -c1-64); echo "seed3 actions.csv $A3"
case $A3 in 1852e475*9884) ;; *) echo "STOP: seed3 actions.csv differs from CL167 (1852e475...9884)"; exit 4;; esac
cd $P/code_s2 && sha256sum -c - <<EOF || { echo "STOP: frozen files differ"; exit 4; }
aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5  cl162/features_v1.py
3580845ffb739555b9db9e213a46107e9347e24b53e0d914bc15d68181ab2f5d  cl162/labels.py
44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca  cl162/core.py
96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa  cl162/report.py
bc484b3428fb06ebc5ad9892389b04c8a4c5cb73243aac11463794a09d2d9159  cl162/run_pipeline.py
f35703fafdf094463ec7383b2ee31995ecb3eff3d82dce6aa865a9bd6594bbac  cl162/compare.py
6ca09fa4ba54028d11b8978f03c2c64ec182a23afbc7835c060f25fcf1aa6e53  tests/test_cl162.py
EOF
mkdir -p $N/code $N/logs $N/slices $N/synth $N/tmp && cd $N/code && echo '__B64C__' | base64 -d > deploy_cl173.tar && chk $N/code/deploy_cl173.tar __SHAC__ && tar -xf deploy_cl173.tar < /dev/null && find . -name "*.py" | sort | xargs sha256sum
mkdir -p $V/code $V/runs $V/logs $V/tmp && cd $V/code && echo '__B64V__' | base64 -d > deploy_v1_1.tar && chk $V/code/deploy_v1_1.tar __SHAV__ && tar -xf deploy_v1_1.tar < /dev/null
echo "== v1.1 vs v1.0 code_s2, file by file (deploy tars excluded)"
( cd $P/code_s2 && find . -type f ! -name "deploy_*.tar" ! -path "*__pycache__*" | sort ) > $N/logs/v10_files.txt
( cd $V/code && find . -type f ! -name "deploy_*.tar" ! -path "*__pycache__*" | sort ) > $N/logs/v11_files.txt
cmp -s $N/logs/v10_files.txt $N/logs/v11_files.txt && echo "same file list ($(wc -l < $N/logs/v10_files.txt) files)" || { echo "file lists differ"; diff $N/logs/v10_files.txt $N/logs/v11_files.txt; }
while read f; do cmp -s "$P/code_s2/$f" "$V/code/$f" || echo "DIFFERS: $f"; done < $N/logs/v10_files.txt
( cd $V/code && find . -type f ! -name "deploy_*.tar" | sort | xargs sha256sum ) > $N/logs/v11_sha256.txt
echo "== unit tests"
cd $N/code && CUDA_VISIBLE_DEVICES= CL162_CODE=$P/code_s2 CL162_V11_CODE=$V/code TMPDIR=$N/tmp nice -n 19 $PY -B -W ignore -m unittest tests.test_cl173 > $N/logs/test_cl173.log 2>&1; echo "test_cl173_rc=$?"; tail -3 $N/logs/test_cl173.log
cd $V/code && CUDA_VISIBLE_DEVICES= CL162_INPUTS=$V/code/inputs TMPDIR=$V/tmp nice -n 19 $PY -B -W ignore -m unittest tests.test_cl162 > $V/logs/test_cl162_v11.log 2>&1; echo "test_cl162_v11_rc=$?"; tail -3 $V/logs/test_cl162_v11.log
cat > $N/run.sh <<RUN
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
# ---- part R: v1.1 reruns the six CL162 stage-2 synthetic runs (same command as v1.0 stage 2) and compares bytewise
(
cd $V/code
export OMP_NUM_THREADS=6 MKL_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 TMPDIR=$V/tmp
COMMON="--matched $V/code/inputs/development_v2_matched_recordings.csv --stat-inference $V/code/inputs/stat_inference.py --features $P/features --budgets 10,20,40 --threads 6 --device cpu"
run() { name=\$1; shift; /usr/bin/time -v -o $V/logs/\$name.time nice -n 19 $PY -B -m cl162.run_pipeline \$COMMON --out $V/runs/\$name --timing $V/logs/\$name.timing.json "\$@" < /dev/null > $V/logs/\$name.stdout 2> $V/logs/\$name.stderr; echo "\${name}_rc=\$?" >> $V/repro.rc; }
run planted_r --labels $P/labels/planted &
run noise_r --labels $P/labels/noise &
run planted_r_shuf2 --labels $P/labels/planted --test-shuffle-fold 2 &
wait
run noise_r_repeat --labels $P/labels/noise &
run planted_r_clip5 --labels $P/labels/planted --clip 5.0 &
run heavy_r --labels $P/labels/heavy &
wait
nice -n 19 $PY -B -m cl162.compare t6 $V/runs/noise_r $V/runs/noise_r_repeat > $V/logs/cmp_T6.json 2>&1
nice -n 19 $PY -B -m cl162.compare t4 $V/runs/planted_r $V/runs/planted_r_shuf2 2 > $V/logs/cmp_T4.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $V/runs/noise_r > $V/logs/cmp_T5_noise.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $V/runs/planted_r > $V/logs/cmp_T5_planted.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $V/runs/heavy_r > $V/logs/cmp_heavy.json 2>&1
nice -n 19 $PY -B -m cl162.compare clip $V/runs/planted_r $V/runs/planted_r_clip5 > $V/logs/cmp_clip.json 2>&1
for r in planted_r noise_r planted_r_shuf2 noise_r_repeat planted_r_clip5 heavy_r; do
  nf=\$(cd $P/runs/\$r && find . -type f | wc -l); d=\$(diff -rq $P/runs/\$r $V/runs/\$r | wc -l); echo "\$r files_v10=\$nf diff_lines=\$d" >> $V/logs/repro_diff.txt
  diff -rq $P/runs/\$r $V/runs/\$r >> $V/logs/repro_diff_detail.txt
done
for f in T6 T4 T5_noise T5_planted heavy clip; do cmp -s $P/logs/cmp_\$f.json $V/logs/cmp_\$f.json && echo "cmp_\$f identical" >> $V/logs/repro_diff.txt || echo "cmp_\$f DIFFERS" >> $V/logs/repro_diff.txt; done
echo "repro_done=1" >> $V/repro.rc
) &
# ---- part C: converter
cd $N/code
cv() { nice -n 19 $PY -B -m cl173.convert "\$@"; }
for spec in "20261007 $S2/actions.csv $S2/windows.csv $ST/store_s2.npz $L2 c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65" "20261008 $S3/actions.csv $S3/windows.csv $ST/store_s3.npz $L3 $A3 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0"; do
  set -- \$spec; sys=\$1; act=\$2; win=\$3; sto=\$4; led=\$5
  for rep in slice repeat; do
    /usr/bin/time -v -o $N/logs/convert_\${sys}_\$rep.time nice -n 19 $PY -B -m cl173.convert --system \$sys --kind real --actions \$act --windows \$win --store \$sto --cache $C --features $P/features --out $N/slices/s\${sys}_\$rep --expect-actions \$6 --expect-windows \$7 --expect-store \$8 --expect-cache b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 < /dev/null > $N/logs/convert_\${sys}_\$rep.stdout 2> $N/logs/convert_\${sys}_\$rep.stderr
    echo "convert_\${sys}_\${rep}_rc=\$?" >> $N/run.rc
  done
  /usr/bin/time -v -o $N/logs/checks_\$sys.time nice -n 19 $PY -B -m cl173.checks --system \$sys --slice $N/slices/s\${sys}_slice --slice-repeat $N/slices/s\${sys}_repeat --actions \$act --windows \$win --store \$sto --ledger \$led --cache $C --features $P/features --cl131 $P/code_s2/inputs --out $N/logs/checks_\$sys.json < /dev/null > $N/logs/checks_\$sys.stdout 2> $N/logs/checks_\$sys.stderr
  echo "checks_\${sys}_rc=\$?" >> $N/run.rc
done
for kind in heavy planted noise; do
  for s in 0 1 2; do
    sys=\$(echo 20261006 20261007 20261008 | cut -d" " -f\$((s+1)))
    nice -n 19 $PY -B -m cl173.reverse --table $P/labels/\$kind --system-index \$s --features $P/features --cache $C --out $N/synth/\$kind/rev_\$s > $N/logs/rev_\${kind}_\$s.log 2>&1; echo "rev_\${kind}_\${s}_rc=\$?" >> $N/run.rc
    R=$N/synth/\$kind/rev_\$s
    cv --system \$sys --kind synthetic --actions \$R/actions.csv --windows \$R/windows.csv --store \$R/store.npz --cache $C --features $P/features --out $N/synth/\$kind/slice_syn_\$s > $N/logs/cvsyn_\${kind}_\$s.log 2>&1; echo "cvsyn_\${kind}_\${s}_rc=\$?" >> $N/run.rc
    if [ \$kind = heavy ]; then cv --system \$sys --kind real --actions \$R/actions.csv --windows \$R/windows.csv --store \$R/store.npz --cache $C --features $P/features --out $N/synth/\$kind/slice_realmark_\$s > $N/logs/cvreal_\${kind}_\$s.log 2>&1; echo "cvreal_\${kind}_\${s}_rc=\$?" >> $N/run.rc; fi
  done
  nice -n 19 $PY -B -m cl173.assemble --features $P/features --out $N/synth/\$kind/table_syn --kind synthetic $N/synth/\$kind/slice_syn_0 $N/synth/\$kind/slice_syn_1 $N/synth/\$kind/slice_syn_2 > $N/logs/asm_\$kind.log 2>&1; echo "asm_\${kind}_rc=\$?" >> $N/run.rc
  PYTHONPATH=$P/code_s2 nice -n 19 $PY -B -m cl173.test1_compare $P/labels/\$kind $N/synth/\$kind/table_syn $P/features $N/logs/test1_\$kind.json > $N/logs/test1_\$kind.stdout 2>&1; echo "test1_\${kind}_rc=\$?" >> $N/run.rc
done
nice -n 19 $PY -B -m cl173.assemble --features $P/features --out $N/synth/heavy/table_realmark --kind real $N/synth/heavy/slice_realmark_0 $N/synth/heavy/slice_realmark_1 $N/synth/heavy/slice_realmark_2 > $N/logs/asm_heavy_realmark.log 2>&1; echo "asm_heavy_realmark_rc=\$?" >> $N/run.rc
nice -n 19 $PY -B -m cl173.assemble --features $P/features --out $N/synth/heavy/table_two_only --kind real $N/synth/heavy/slice_realmark_1 $N/synth/heavy/slice_realmark_2 > $N/logs/asm_two_only.log 2>&1; echo "asm_two_only_rc=\$?" >> $N/run.rc
PYTHONPATH=$P/code_s2 nice -n 19 $PY -B -m cl173.v11_fullscale $V/code/cl162/labels.py $N/synth/heavy/table_realmark $N/synth/heavy/table_syn $P/features $N/synth/heavy/v11_work $N/logs/v11_fullscale.json > $N/logs/v11_fullscale.stdout 2>&1; echo "v11_fullscale_rc=\$?" >> $N/run.rc
echo "partC_done=1" >> $N/run.rc
wait
echo "all_done=1" >> $N/run.rc
RUN
sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/logs/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 20; cat $N/run.rc 2>/dev/null; ps -o pid,etime,args --ppid $(cat $N/run.pid) | cut -c1-150
echo === end
