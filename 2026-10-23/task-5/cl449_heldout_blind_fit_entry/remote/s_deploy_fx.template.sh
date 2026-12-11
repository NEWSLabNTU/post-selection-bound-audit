date -Iseconds; uptime | sed 's/.*load/load/'
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/home/thsxw/cl131/cl449_blindfit; V=$N/__VER__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V && cd $V && echo '__B64__' | base64 -d > deploy_cl449.tar && tar -xf deploy_cl449.tar < /dev/null
got=$(sha256sum deploy_cl449.tar | cut -c1-64); [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA $got"; exit 4; }
cat > SHA256SUMS.txt <<'SUMS'
__FILESHA__
SUMS
sha256sum -c --quiet SHA256SUMS.txt && echo "files OK $(wc -l < SHA256SUMS.txt)"
O=$N/evidence___VER__; mkdir -p $O
{ declare -p N V PY O | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
E="env -i PATH=/usr/bin:/bin HOME=$O OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4"
L="nice -n 19 ionice -c2 -n7"
date -Iseconds > $O/started
$E CUDA_VISIBLE_DEVICES= $L $PY -B -m unittest -v tests.test_cl449 tests.test_cl449_supp02 < /dev/null > $O/unittest.log 2>&1; echo $? > $O/unittest.rc
$E $L $PY -B tests/static_audit.py $V $O/STATIC_AUDIT.json < /dev/null > $O/static.log 2>&1; echo $? > $O/static.rc
$E $L $PY -B tests/strace_audit.py $V $O/strace < /dev/null > $O/strace.log 2>&1; echo $? > $O/strace.rc
$E $L $PY -B tests/obs_driver.py $V $O/fixtures < /dev/null > $O/obs.log 2>&1; echo $? > $O/obs.rc
date -Iseconds > $O/done
RUN
} > $O/run.sh
nohup setsid bash $O/run.sh > /dev/null 2>&1 < /dev/null &
echo launched-evidence-chain
