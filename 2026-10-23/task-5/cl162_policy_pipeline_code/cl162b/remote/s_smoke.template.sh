date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N/cl162b && { echo "STOP: cl162b exists"; exit 3; }
echo "55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751  $N/code_s2/deploy_cl162_stage2.tar" | sha256sum -c - || { echo "STOP: code_s2 tar differs"; exit 4; }
mkdir -p $N/cl162b/code $N/cl162b/runs $N/cl162b/logs && cd $N/cl162b/code && echo '__B64__' | base64 -d > deploy_cl162b.tar && sha256sum deploy_cl162b.tar && tar -xf deploy_cl162b.tar < /dev/null && sha256sum *.py
$PY -c "import torch; print(torch.__version__, torch.version.cuda)"
cd $N/code_s2
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
for c in none 5.0; do
  nice -n 19 $PY -B $N/cl162b/code/cl162b_fit.py $N/code_s2 $N/features $N/labels/heavy $N/cl162b/runs/smoke_cpu_$c $c cpu 4 2,3,4 < /dev/null 2>&1 | tail -5
done
cat $N/cl162b/runs/smoke_cpu_5.0/SUMMARY.json | head -80
head -3 $N/cl162b/runs/smoke_cpu_none/fold0_top.csv
ls $N/cl162b/runs/smoke_cpu_none
$PY -c "import numpy as np; [print(np.load('$N/cl162b/runs/smoke_cpu_'+c+'/gradnorm_preclip_per_step.npy'), np.load('$N/cl162b/runs/smoke_cpu_'+c+'/gradnorm_at_step_per_step.npy'), np.load('$N/cl162b/runs/smoke_cpu_'+c+'/loss_per_step.npy')) for c in ('none','5.0')]"
find $N/code_s2 -newer $N/code_s2/deploy_cl162_stage2.tar -type f | head
echo === end
