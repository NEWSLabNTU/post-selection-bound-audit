nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime | sed 's/.*load/load/'; df -BG /home/thsxw /mnt/evo | tail -2
R=/home/thsxw/cl436_womd_reader; C=$R/code_f0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007; V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -e $C && { echo "STOP: $C exists"; exit 3; }
mkdir -p $C $R/tmp
echo "__B64__" | base64 -d > $C/code_f0.tar
got=$(sha256sum $C/code_f0.tar | cut -c1-64); echo "$got code_f0.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar"; exit 4; }
cd $C && tar -xf code_f0.tar && sha256sum $(tar -tf code_f0.tar)
{ declare -p R C PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $C
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $R/f0.started
/usr/bin/time -v -o $R/f0.time nice -n 19 ionice -c3 $PY -B $C/f0_seed3.py --out $R/f0 < /dev/null > $R/f0.stdout 2> $R/f0.stderr; echo $? > $R/f0.rc
date -Ins > $R/f0.done
RUN
} > $R/f0.sh
nohup setsid bash $R/f0.sh > $R/f0.log 2>&1 < /dev/null &
sleep 3; echo launched; ls $R
