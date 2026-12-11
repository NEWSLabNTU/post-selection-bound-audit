set -u
# CL268 stage 1: deploy (step 2), engineering dry run / tests (step 4), inventory (step 3).  CPU only.
date -Iseconds; hostname
nvidia-smi
H=/home/thsxw/cl131/cl268_trbias; V=$H/__VER__
E=/mnt/evo/thsxw/womd_train/cl268_trbias; O=$E/open
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
avail=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "evo avail bytes $avail"
[ "$avail" -ge 75161927680 ] || { echo "STOP: /mnt/evo below 70 GiB"; exit 5; }
test -e $V && { echo "STOP: $V exists"; exit 3; }
test -e $O/inventory && { echo "STOP: $O/inventory exists"; exit 3; }
mkdir -p $V $O/logs/__VER__ $O/dryrun/__VER__ && cd $V && base64 -d > deploy.tar <<'B64EOF'
__B64__
B64EOF
tar -xf deploy.tar < /dev/null
got=$(sha256sum deploy.tar | cut -c1-64); echo "$got  deploy.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
sha256sum code/*.py config_cl268.json
$PY -c "import h5py, numpy, sys; print(sys.version.split()[0], 'h5py', h5py.__version__, 'numpy', numpy.__version__)"
{ declare -p H V E O PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
export CL268_TEST_ROOT=$O/dryrun/__VER__ CL268_TOOLS_DIR=/home/thsxw/cl131/formal_s20261008/code TMPDIR=$O/dryrun/__VER__
date -Iseconds > $O/logs/__VER__/tests.started
nice -n 19 $PY -B test_cl268.py < /dev/null > $O/logs/__VER__/tests.stdout 2> $O/logs/__VER__/tests.stderr; echo $? > $O/logs/__VER__/tests.rc
date -Iseconds > $O/logs/__VER__/tests.done
[ "$(cat $O/logs/__VER__/tests.rc)" = "0" ] || exit 0
date -Iseconds > $O/logs/__VER__/inventory.started
nice -n 19 ionice -c2 -n7 $PY -B cl268_train_womd.py inventory --config $V/config_cl268.json --out $O/inventory < /dev/null > $O/logs/__VER__/inventory.stdout 2> $O/logs/__VER__/inventory.stderr; echo $? > $O/logs/__VER__/inventory.rc
date -Iseconds > $O/logs/__VER__/inventory.done
RUN
} > $V/run_stage1.sh
nohup setsid bash $V/run_stage1.sh > $O/logs/__VER__/run_stage1.log 2>&1 < /dev/null &
sleep 20; echo launched; ls -la $O/logs/__VER__; cat $O/logs/__VER__/tests.stderr | tail -20
