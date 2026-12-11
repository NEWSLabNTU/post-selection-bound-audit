N="/home/thsxw/cl131/cl298_womd_port"
V="/home/thsxw/cl131/cl298_womd_port/v2"
S="/home/thsxw/cl131/cl298_womd_port/v2stub"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
V12="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
H="nice -n 19 ionice -c3 $PY -B $V/tests/stub_real_b.py"
date -Ins > $S/stage.started
for s in 20261006 20261007 20261008; do
  ( /usr/bin/time -v -o $S/phase1_s$s.time $H phase1 --config $V/config_b_dry.json --seed $s --out $S/phase1_s$s --trace $S/trace_phase1_s$s.json < /dev/null > $S/phase1_s$s.stdout 2> $S/phase1_s$s.stderr; echo $? > $S/phase1_s$s.rc ) &
done
wait
for s in 20261006 20261007 20261008; do [ "$(cat $S/phase1_s$s.rc)" = 0 ] || { echo "phase1 $s failed" > $S/stage.stopped; date -Ins > $S/stage.done; exit 0; }; done
$H refs --config $V/config_b_real.json --phase1 $S/phase1_s20261006 $S/phase1_s20261007 $S/phase1_s20261008 --out $S/refs > $S/refs.stdout 2> $S/refs.stderr; echo $? > $S/refs.rc
P1="$S/phase1_s20261006 $S/phase1_s20261007 $S/phase1_s20261008"
( /usr/bin/time -v -o $S/real_pass.time $H real --config $S/refs/config_stub_pass.json --out $S/real_pass --trace $S/trace_real_pass.json --expect pass --phase1 $P1 < /dev/null > $S/real_pass.stdout 2> $S/real_pass.stderr; echo $? > $S/real_pass.rc ) &
( $H real --config $S/refs/config_stub_cmpfail.json --out $S/real_cmpfail --trace $S/trace_real_cmpfail.json --expect cmpfail --refs-info $S/refs/REFS_INFO.json < /dev/null > $S/real_cmpfail.stdout 2> $S/real_cmpfail.stderr; echo $? > $S/real_cmpfail.rc ) &
( $H real --config $S/refs/config_stub_identfail.json --out $S/real_identfail --trace $S/trace_real_identfail.json --expect identfail < /dev/null > $S/real_identfail.stdout 2> $S/real_identfail.stderr; echo $? > $S/real_identfail.rc ) &
( $H unit --out $S/unit --trace $S/trace_unit.json < /dev/null > $S/unit.stdout 2> $S/unit.stderr; echo $? > $S/unit.rc ) &
wait
$H cover --out $S/COVERAGE.json --trace phase1=$S/trace_phase1_s20261006.json phase1=$S/trace_phase1_s20261007.json phase1=$S/trace_phase1_s20261008.json real_pass=$S/trace_real_pass.json real_cmpfail=$S/trace_real_cmpfail.json real_identfail=$S/trace_real_identfail.json unit=$S/trace_unit.json > $S/cover.stdout 2> $S/cover.stderr; echo $? > $S/cover.rc
date -Ins > $S/stage.done
