cd /home/thsxw/cl131/policy_pipeline_v1_0/code
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/policy_pipeline_v1_0/tmp CL162_INPUTS=/home/thsxw/cl131/policy_pipeline_v1_0/code/inputs OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_cl162 < /dev/null > /home/thsxw/cl131/policy_pipeline_v1_0/logs/tests.log 2>&1
echo "tests_rc=$?" > /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc
grep -q "^tests_rc=0$" /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc || exit 0
/usr/bin/time -v -o /home/thsxw/cl131/policy_pipeline_v1_0/logs/features.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.features_v1 --cache /home/thsxw/cl131/formal_s20261007/cache_v2 --cache-header-sha256 b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 --folds-csv /home/thsxw/cl131/policy_pipeline_v1_0/code/inputs/folds.csv --folds-sha256 7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf --out /home/thsxw/cl131/policy_pipeline_v1_0/features < /dev/null > /home/thsxw/cl131/policy_pipeline_v1_0/logs/features.stdout 2> /home/thsxw/cl131/policy_pipeline_v1_0/logs/features.stderr
echo "features_rc=$?" >> /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc
grep -q "^features_rc=0$" /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc || exit 0
for k in noise planted heavy; do
  nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.labels --features /home/thsxw/cl131/policy_pipeline_v1_0/features --out /home/thsxw/cl131/policy_pipeline_v1_0/labels/$k --kind $k --seed 162000 < /dev/null > /home/thsxw/cl131/policy_pipeline_v1_0/logs/labels_$k.log 2>&1
  echo "labels_${k}_rc=$?" >> /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc
done
/usr/bin/time -v -o /home/thsxw/cl131/policy_pipeline_v1_0/logs/probe.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.probe /home/thsxw/cl131/policy_pipeline_v1_0/features /home/thsxw/cl131/policy_pipeline_v1_0/labels/planted /home/thsxw/cl131/policy_pipeline_v1_0/logs/probe.json cpu 8 200 < /dev/null > /home/thsxw/cl131/policy_pipeline_v1_0/logs/probe.log 2>&1
echo "probe_rc=$?" >> /home/thsxw/cl131/policy_pipeline_v1_0/stage1.rc
