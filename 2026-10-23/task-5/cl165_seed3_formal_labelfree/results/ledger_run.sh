export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=/home/thsxw/cl131/formal_s20261008/code MPLCONFIGDIR=/home/thsxw/cl131/formal_s20261008/work/mpl
cd /home/thsxw/cl131/formal_s20261008/code
for run in 1 2; do
  /usr/bin/time -v -o /home/thsxw/cl131/formal_s20261008/out/s5_ledger_run$run.time /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl131.ledger --cache /home/thsxw/cl131/formal_s20261007/cache_v2 --out /home/thsxw/cl131/formal_s20261008/ledger --unitraj-root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch --bound-json bound_seed2.json --checkpoint /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt --checkpoint-sha256 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 --device cuda:0 --matmul-precision highest --batch-size 128 --store full < /dev/null > /home/thsxw/cl131/formal_s20261008/out/s5_ledger_run$run.log 2>&1
  echo "run$run rc=$?" >> /home/thsxw/cl131/formal_s20261008/out/s5_ledger.rc
done
