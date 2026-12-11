nvidia-smi
# CL739 step 1: read-only server preconditions.  Writes nothing, starts nothing.
# The real-gain table directory named by the first-round --labels is NOT opened, listed, hashed or passed here.
date -Iseconds; uptime
R=/home/thsxw/cl131/planted_signal_cl739
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
K=/home/thsxw/cl131/formal_s20261007/cache_v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== target"
test -e $R && echo "TARGET_EXISTS" || echo "target_absent_ok"
echo "== gpu"
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-200; done
echo "mps_processes=$(ps -eo comm | grep -c 'cuda-mp[s]')"
echo "== disk"
df -B1 --output=target,avail,size /home/thsxw/cl131 | tail -1
df -h /home | tail -1
echo "== v1.2 deploy"
ls -la $C $C/..
sha256sum $C/deploy_v1_2_cl224.tar
( cd $C && sha256sum -c ../logs/v12_supp01_sha256.txt | sed 's/^/CHK /' ; echo "listed=$(wc -l < ../logs/v12_supp01_sha256.txt)" )
echo "== features"
ls -la $F
echo "-- MANIFEST.json"
cat $F/MANIFEST.json
echo
echo "-- sha256 of every file in features"
sha256sum $F/*
echo "-- CHECKS.json"
cat $F/CHECKS.json
echo
echo "-- windows_index head"
head -3 $F/windows_index.csv
echo "-- eval_windows head"
head -3 $F/eval_windows.csv
wc -l $F/windows_index.csv $F/eval_windows.csv
echo "== cache"
ls -la $K | head -40
echo "cache_entries=$(ls $K | wc -l)"
sha256sum $K/HEADER.json
cat $K/HEADER.json | cut -c1-3000
echo
wc -l $K/WINDOWS.jsonl
head -2 $K/WINDOWS.jsonl | cut -c1-1500
M1=$(head -1 $K/WINDOWS.jsonl | sed -n 's/.*"meta_file": *"\([^"]*\)".*/\1/p')
echo "first_meta_file=$M1"
cat "$K/$M1" | cut -c1-6000
echo
echo "== python"
ls -la $PY
$PY --version
date -Iseconds
echo === end
