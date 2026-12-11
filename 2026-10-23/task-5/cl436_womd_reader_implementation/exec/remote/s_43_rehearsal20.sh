nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev_20; O=$R/rehearsal_20a
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -e $O && { echo "STOP: $O exists"; exit 3; }
test -d $D || { echo "STOP: no $D"; exit 4; }
cat > $R/rehearsal_20a.sh <<RUN
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
nice -n 19 ionice -c2 -n7 $PY -B -m standin.rehearse_real $O $D 30 < /dev/null > $O.out 2> $O.err; echo \$? > $O.rc
RUN
nohup setsid bash $R/rehearsal_20a.sh > /dev/null 2>&1 < /dev/null &
sleep 2; echo launched
