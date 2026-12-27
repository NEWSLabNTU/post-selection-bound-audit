nvidia-smi -i 0 --query-gpu=index,uuid,name,driver_version,memory.free,memory.used,utilization.gpu --format=csv,noheader || exit 11
set -eu
echo expected newslab-server-241 thsxw 1000090 GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
date -Is
hostname
id -un
id -u
test "$(hostname)" = newslab-server-241 && test "$(id -un)" = thsxw && test "$(id -u)" = 1000090 || exit 12
echo 'admission requires empty GPU0, current occupancy observation only'
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
grep -E '^Mem(Total|Available):' /proc/meminfo
df -B1 /home/thsxw /mnt/evo/thsxw
df -i /home/thsxw /mnt/evo/thsxw
echo 'expected 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 ad1f8ebe9d756245c3c0994f5dcf721dc937a1a3fdadf0ed2684660784bb1388'
sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/code/MANIFEST.sha256
date -Is
