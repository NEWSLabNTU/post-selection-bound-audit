date -Iseconds
nvidia-smi
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
ps -eo comm | grep -c "cuda-mp[s]"
N=/home/thsxw/cl131/policy_pipeline_v1_0
ls $N; ls $N/code_s2; ls $N/labels/heavy; ls $N/runs
sha256sum $N/code_s2/deploy_cl162_stage2.tar
cat $N/t8.rc
echo === end
