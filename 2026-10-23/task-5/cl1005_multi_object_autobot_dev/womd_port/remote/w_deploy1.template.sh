set -u
date -Iseconds; uptime; df -B1 /home | tail -1
W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v1
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V $W/tmp && chmod 700 $W && cd $V && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar && ls
D=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35
cat > $V/env.sh <<ENV
export PATH=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin:/usr/bin:/bin LANG=C.UTF-8
export PYTHONPATH=$D:$D/frozen:$D/cl298:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=$W/tmp
ENV
. $V/env.sh
nice -n 19 python -B -m unittest -v tests.test_wmo 2>&1 | tail -30
echo === end
