date -Iseconds; uptime
R=/home/thsxw/cl131/policy_real_cl231
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
T=/home/thsxw/cl131/cl183_seed1/table_real
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
test -e $R && echo "TARGET_EXISTS" || echo "target_absent_ok"
nvidia-smi
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-200; done
echo "mps_processes=$(ps -eo comm | grep -c 'cuda-mp[s]')"
echo "== code"
sha256sum $C/deploy_v1_2_cl224.tar
( cd $C && sha256sum -c --quiet ../logs/v12_supp01_sha256.txt && echo "code_files_ok $(wc -l < ../logs/v12_supp01_sha256.txt)" )
sha256sum $C/cl162/core.py $C/cl162/run_pipeline.py $C/cl162/label_variants.py $C/cl162/labels.py $C/inputs/stat_inference.py $C/inputs/development_v2_matched_recordings.csv
ls -la $C/inputs
echo "== table"
ls -la $T
sha256sum $T/*
echo "== header"
cat $T/HEADER.json
echo
echo "== features"
ls -la $F
sha256sum $F/*
df -h /home | tail -1
echo === end
