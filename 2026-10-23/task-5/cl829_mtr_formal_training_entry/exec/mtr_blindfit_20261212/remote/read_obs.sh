nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
date -Is
nvidia-smi -i 0 --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
R=/home/thsxw/cl829_mtr_policy/blindfit_r3
cat $R/obs.log; ls $R/obs/a/runs $R/obs/a/OBS_* 2>/dev/null
