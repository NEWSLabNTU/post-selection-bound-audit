nvidia-smi -L >/dev/null
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ls /proc/$q/task | wc -l
top -H -b -n 1 -p $q | sed -n '7,16p'
grep -E 'rchar|read_bytes|write_bytes' /proc/$q/io
R=/tmp3/thsxw_wf/wf1206_walk_02; ls -la $R | head -40; ls $R/s20261006 2>/dev/null | wc -l
nvidia-smi -i 0 --query-gpu=utilization.gpu,memory.used --format=csv,noheader; nproc; uptime
grep -E 'Cpus_allowed_list|Threads' /proc/$q/status; tr '\0' '\n' < /proc/$q/environ | grep -E 'THREADS|CUDA'