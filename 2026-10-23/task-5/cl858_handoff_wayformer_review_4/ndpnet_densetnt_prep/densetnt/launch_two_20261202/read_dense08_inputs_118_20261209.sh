set -eu
date -Is
b=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
p=/mnt/renegade/ndpnet_densetnt_dense_packs_20261202
o=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl
py=/home/thsxw/cl820/cl823/venv/bin/python
nvidia-smi --query-gpu=index,name,uuid,memory.used --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
"$py" -I -B -c 'import sys, torch; print("RUNTIME", sys.version.split()[0], torch.__version__, torch.version.cuda)'
sha256sum "$o" "$b/run03/densetnt/formal/womd_dense.py" "$b/run03/densetnt/formal/densetnt.yaml"
wc -l "$o"
find "$p" -maxdepth 1 -type f -name 'training-*.sqlite' -printf "%s\n" | awk '{s+=$1} END {printf "PACKS %d %d\n",NR,s}'
df -B1 --output=avail "$b" "$p"
find "$b" -maxdepth 2 -type d -iname '*20261008*' -print
