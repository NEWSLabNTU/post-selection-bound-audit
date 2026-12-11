nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
T=/home/thsxw/cl131/cl308_womd_noise_w1
date -Ins; ls $T/work/status | grep -E "STOP|YIELD"; for d in $(find $T/work/data/20261006/N2 -name INDEX.jsonl); do echo "$d $(wc -l < $d)"; done; tail -n 2 $T/work/status/H5GUARD.jsonl | cut -c1-200
echo === end
