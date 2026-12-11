nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
ls -la /home/thsxw/cl131/cl155_posthoc/ /home/thsxw/cl131/cl155_posthoc/out /home/thsxw/cl131/cl155_posthoc/tmp 2>&1 | cut -c1-200
test -e /home/thsxw/cl131/cl158_posthoc2 && echo "cl158_posthoc2 EXISTS" || echo "cl158_posthoc2 absent"
echo === end
