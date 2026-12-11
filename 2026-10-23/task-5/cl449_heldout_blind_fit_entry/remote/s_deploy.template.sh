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
mkdir -p $N/tests_out
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
date -Iseconds > $N/tests_out/__VER__.started
env -i PATH=/usr/bin:/bin HOME=$N/tests_out CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 \
  nice -n 19 ionice -c2 -n7 $PY -B -m unittest -v tests.test_cl449 < /dev/null > $N/tests_out/__VER__.log 2>&1; echo $? > $N/tests_out/__VER__.rc
date -Iseconds > $N/tests_out/__VER__.done
RUN
} > $N/tests_out/run___VER__.sh
nohup setsid bash $N/tests_out/run___VER__.sh > /dev/null 2>&1 < /dev/null &
echo launched-tests
