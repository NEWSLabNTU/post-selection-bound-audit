nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
ls -la /home/thsxw/cl131/cl151_scoring/out/actions.csv /home/thsxw/cl131/cl151_scoring/out/windows.csv /home/thsxw/cl131/formal_s20261008/cl167/scoring/out/actions.csv /home/thsxw/cl131/formal_s20261008/cl167/scoring/out/windows.csv
ls -d /home/thsxw/cl131/formal_s20261007/*/ 2>/dev/null
find /home/thsxw/cl131/formal_s20261007 -maxdepth 3 -name actions.csv 2>/dev/null
test -e /home/thsxw/cl131/cl168_cross_seed && echo "cl168 dir EXISTS" || echo "cl168 dir absent"
df -h /home | tail -1
echo === end
