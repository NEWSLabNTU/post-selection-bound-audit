nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev___TAG__; O=$R/harness___TAG__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
for d in $D $O; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
mkdir -p $D $R/tmp
echo "__B64__" | base64 -d > $D/code.tar
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "__TARSHA__" ] || { echo "STOP: tar"; exit 4; }
cd $D && tar -xf code.tar
{ declare -p R D O PY V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
date -Ins > $O.started
/usr/bin/time -v -o $O.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.harness --root $O --code $D < /dev/null > $O.out 2> $O.err; echo $? > $O.rc
date -Ins > $O.done
RUN
} > $D/harness.sh
nohup setsid bash $D/harness.sh > $D/harness.log 2>&1 < /dev/null &
sleep 2; echo launched
