nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
date -Ins; cat $S/STOP_cl417card; ps -o pid,etimes,args -p 3634792 --no-headers | cut -c1-200
wc -l < $T/work/data/20261006/N1/a0/INDEX.jsonl
echo === end
