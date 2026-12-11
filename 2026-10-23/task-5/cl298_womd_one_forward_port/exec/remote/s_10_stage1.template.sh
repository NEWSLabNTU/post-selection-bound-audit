nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; nproc; free -g | head -2
N=/home/thsxw/cl131/cl298_womd_port; V=$N/v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N/v1 $N/tmp $N/access
echo "__B64__" | base64 -d > $V/deploy_v1.tar
cd $V
got=$(sha256sum deploy_v1.tar | cut -c1-64); echo "$got  deploy_v1.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
tar -xf deploy_v1.tar && sha256sum $(tar -tf deploy_v1.tar)
echo "== read-only reference digests (whole file only)"
nice -n 19 sha256sum /home/thsxw/cl131/cl259_dirprior/real/out/PER_WINDOW_s2026100[678].csv /home/thsxw/cl131/cl259_dirprior/real/out/SUMMARY.json
nice -n 19 sha256sum /home/thsxw/cl131/cl290_ownswap/real/out/PER_WINDOW_s2026100[678].csv /home/thsxw/cl131/cl290_ownswap/real/out/SUMMARY.json
echo "== nuPlan inputs (label-free; no label table)"
nice -n 19 sha256sum $V12/cl162/core.py $V12/cl162/features_v1.py $C2/cache_v2/HEADER.json /home/thsxw/cl131/formal_s2026100[678]/ledger/HEADER.json /home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json /home/thsxw/cl131/cl151_scoring/unlock_scoring.json /home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json
stat -c '%s bytes  mtime %y  %n' /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
echo "== WOMD inputs"
W=/mnt/evo/thsxw/womd_eval/formal_v1
nice -n 19 sha256sum $W/cache/WINDOWS.jsonl $W/phase_b_r3/ledger_20261006/INDEX.json $W/phase_b_r3/ledger_20261007/INDEX.json $W/cl279_port/FOLDS_WOMD.csv $W/cl279_port/FEATURES_WOMD_HISTORY.csv $W/cl279_port/FEATURES_WOMD_S0_s20261006.csv $W/cl279_port/FEATURES_WOMD_S0_s20261007.csv
echo "== tools"
nice -n 19 env PYTHONPATH=$C2/code $PY -B -c "from cl131.common import tools_sha256; import numpy; print('tools_sha256', tools_sha256(), 'numpy', numpy.__version__)"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
echo "== closed-set tests"
nice -n 19 env PYTHONPATH=$C2/code:$V12 $PY -B -c "import sys, unittest; sys.path.insert(0, 'tests'); import test_cl298 as t; r = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(t)); print('skipped', len(r.skipped)); sys.exit(0 if r.wasSuccessful() and not r.skipped else 1)" > tests.out 2>&1; echo $? > tests.rc
cat tests.out | tail -25; echo "tests rc $(cat tests.rc)"
[ "$(cat tests.rc)" = 0 ] || { echo "STOP: tests"; exit 5; }
{ declare -p N V PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $N/stage1.started
/usr/bin/time -v -o $N/timing_b.time nice -n 19 ionice -c3 $PY -B $V/cl298_b.py timing --config $V/config_b_dry.json --out $N/timing_b --seed 20261006 --outer-fold 0 < /dev/null > $N/timing_b.stdout 2> $N/timing_b.stderr; echo $? > $N/timing_b.rc
/usr/bin/time -v -o $N/timing_c.time nice -n 19 ionice -c3 $PY -B $V/cl298_c.py timing --config $V/config_c.json --out $N/timing_c --seed 20261006 --outer-fold 0 < /dev/null > $N/timing_c.stdout 2> $N/timing_c.stderr; echo $? > $N/timing_c.rc
/usr/bin/time -v -o $N/dry_b.time nice -n 19 ionice -c3 $PY -B $V/cl298_b.py dry --config $V/config_b_dry.json --out $N/dry_b --seed 20261006 < /dev/null > $N/dry_b.stdout 2> $N/dry_b.stderr; echo $? > $N/dry_b.rc
date -Ins > $N/stage1.done
RUN
} > $N/stage1.sh
nohup setsid bash $N/stage1.sh > $N/stage1.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $N
