N="/home/thsxw/cl131/cl298_womd_port"
V="/home/thsxw/cl131/cl298_womd_port/v2"
S="/home/thsxw/cl131/cl298_womd_port/v2stub"
G="/home/thsxw/cl131/cl298_womd_port/v2stub_guard"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
V12="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
cd $G
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $G/guards.started
nice -n 19 ionice -c3 $PY -B $G/harness/stub_guards_b.py --v2 $V --stub-config $S/refs/config_stub_pass.json --out $G/guards --trace $G/trace_guards.json < /dev/null > $G/guards.stdout 2> $G/guards.stderr; echo $? > $G/guards.rc
nice -n 19 $PY -B $V/tests/stub_real_b.py cover --out $G/COVERAGE_ALL.json --trace phase1=$S/trace_phase1_s20261006.json phase1=$S/trace_phase1_s20261007.json phase1=$S/trace_phase1_s20261008.json real_pass=$S/trace_real_pass.json real_cmpfail=$S/trace_real_cmpfail.json real_identfail=$S/trace_real_identfail.json unit=$S/trace_unit.json guards=$G/trace_guards.json > $G/cover.stdout 2> $G/cover.stderr; echo $? > $G/cover.rc
date -Ins > $G/guards.done
