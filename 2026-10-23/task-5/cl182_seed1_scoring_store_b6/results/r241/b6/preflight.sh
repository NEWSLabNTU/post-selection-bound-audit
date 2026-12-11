cd /home/thsxw/cl131/formal_s20261006/cl182/b6
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code MPLCONFIGDIR=/home/thsxw/cl131/formal_s20261006/cl182/b6/mpl
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader > /home/thsxw/cl131/formal_s20261006/cl182/b6/apps_at_preflight.txt
/usr/bin/time -v -o preflight.time /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/formal_s20261006/cl182/b6/cl178_b6.py preflight $(cat /home/thsxw/cl131/formal_s20261006/cl182/b6/common.args) < /dev/null > PREFLIGHT.json 2> preflight.stderr
echo "preflight_rc=$?" > stage.rc
