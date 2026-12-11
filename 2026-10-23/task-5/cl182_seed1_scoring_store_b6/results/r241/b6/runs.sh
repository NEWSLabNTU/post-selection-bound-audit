cd /home/thsxw/cl131/formal_s20261006/cl182/b6
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code MPLCONFIGDIR=/home/thsxw/cl131/formal_s20261006/cl182/b6/mpl
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader > /home/thsxw/cl131/formal_s20261006/cl182/b6/apps_at_runs.txt
for r in 1 2; do
  echo "run${r}_start=$(date -Iseconds)" >> stage.rc
  /usr/bin/time -v -o run$r.time /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/formal_s20261006/cl182/b6/cl178_b6.py run $(cat /home/thsxw/cl131/formal_s20261006/cl182/b6/common.args) --window-table /home/thsxw/cl131/formal_s20261006/cl182/desc/out/window_quantities.csv --unlock-json /home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json --out /home/thsxw/cl131/formal_s20261006/cl182/b6/run$r < /dev/null > run$r.stdout 2> run$r.stderr
  echo "run${r}_rc=$?" >> stage.rc
  echo "run${r}_end=$(date -Iseconds)" >> stage.rc
done
cmp run1/records.csv run2/records.csv && cmp run1/SUMMARY.json run2/SUMMARY.json; echo "cmp_rc=$?" >> stage.rc
sha256sum run1/records.csv run2/records.csv run1/SUMMARY.json run2/SUMMARY.json > runs.sha256
