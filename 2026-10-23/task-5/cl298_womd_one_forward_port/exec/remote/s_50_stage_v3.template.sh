nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; free -g | head -2; df -BG /home/thsxw | tail -1
N=/home/thsxw/cl131/cl298_womd_port; V=$N/v3; S=$N/v3stub
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -d $N || { echo "STOP: $N missing"; exit 3; }
for d in $V $S $N/c_run_v3 $N/c_run_v3.started $N/c_run_v3.rc; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
pgrep -u thsxw -f "cl298_|stub_real_b|stub_guards_b|stub_c_v3" && { echo "STOP: a cl298 process is running"; exit 3; }
mkdir -p $V $S/tools
echo "__B64__" | base64 -d > $V/deploy_v3.tar
cd $V
got=$(sha256sum deploy_v3.tar | cut -c1-64); echo "$got  deploy_v3.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
tar -xf deploy_v3.tar && sha256sum $(tar -tf deploy_v3.tar)
echo "__H64__" | base64 -d > $S/tools/stub_c_v3.py
got=$(sha256sum $S/tools/stub_c_v3.py | cut -c1-64); echo "$got  stub_c_v3.py"; [ "$got" = "__HSHA__" ] || { echo "STOP: harness SHA"; exit 4; }
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
echo "== closed-set tests (v3)"
nice -n 19 env PYTHONPATH=$C2/code:$V12 $PY -B -c "import sys, unittest; sys.path.insert(0, 'tests'); import test_cl298 as t; r = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(t)); print('skipped', len(r.skipped)); sys.exit(0 if r.wasSuccessful() and not r.skipped else 1)" > tests.out 2>&1; echo $? > tests.rc
tail -16 tests.out; echo "tests rc $(cat tests.rc)"
[ "$(cat tests.rc)" = 0 ] || { echo "STOP: tests"; exit 5; }
{ declare -p N V S PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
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
RUN
} > $S/stage.sh
nohup setsid bash $S/stage.sh > $S/stage.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $S
