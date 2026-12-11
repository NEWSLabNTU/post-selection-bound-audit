nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
# CL308 read-only load check (GPU 0 sharing, iowait, worker state).
T=/home/thsxw/cl131/cl308_womd_noise_w1
date -Ins; cat /proc/loadavg
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do echo "app $p $(ps -o user=,pcpu= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-100)"; done
WP=""; for p in $(pgrep -u thsxw -f "python -I -B $T/code/cl308_gpu.py pos"); do case "$(cat /proc/$p/comm)" in python*) WP=$p;; esac; done
echo "worker $WP $(ps -o stat=,pcpu=,ni= -p $WP) $(ionice -p $WP)"
vmstat 2 3 | tail -n 2
wc -l < $T/work/data/20261007/N1/a1/INDEX.jsonl
echo === end
