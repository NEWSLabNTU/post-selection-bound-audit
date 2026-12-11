N="/home/thsxw/cl131/cl298_womd_port"
V="/home/thsxw/cl131/cl298_womd_port/v3"
S="/home/thsxw/cl131/cl298_womd_port/v3stub"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
V12="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
cd $S
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
H="nice -n 19 ionice -c3 $PY -B $S/tools/stub_c_v3.py"
date -Ins > $S/stage.started
for st in full timing guards; do
  ( /usr/bin/time -v -o $S/$st.time $H $st --code $V --config $V/config_c.json --out $S/$st --trace $S/trace_$st.json < /dev/null > $S/$st.stdout 2> $S/$st.stderr; echo $? > $S/$st.rc ) &
done
wait
$H cover --code $V --out $S/COVERAGE.json --trace full=$S/trace_full.json timing=$S/trace_timing.json guards=$S/trace_guards.json > $S/cover.stdout 2> $S/cover.stderr; echo $? > $S/cover.rc
date -Ins > $S/stage.done
