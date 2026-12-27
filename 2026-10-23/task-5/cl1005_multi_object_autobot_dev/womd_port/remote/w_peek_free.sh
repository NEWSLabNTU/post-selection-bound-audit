W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds; uptime; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "  pid=$p mem=$m $(ps -o user=,etime=,args= -p $p 2>/dev/null | cut -c1-120)"; done
tail -12 $W/run_free_v1.log; tail -2 $W/free_v1/child.err 2>/dev/null; ls -la $W/free_v1 2>/dev/null
