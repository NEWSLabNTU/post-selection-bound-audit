nvidia-smi
echo "=== host/time"; date -Iseconds; hostname; uptime
echo "=== gpu compute apps with owners"
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | while IFS=, read bus pid mem name; do pid=$(echo $pid); echo "$bus|$pid|$mem|$name|owner=$(stat -c %U /proc/$pid 2>/dev/null || echo unknown)|etime=$(ps -o etime= -p $pid 2>/dev/null)"; done
echo "=== training H5 on 241"
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder 2>&1 | head
ls /mnt/evo/thsxw/unitraj_av2_v1/data 2>&1 | head
echo "=== space"
df -B1 /home /mnt/evo /mnt/toshiba 2>&1
echo "=== WOMD seed-3 end record (read-only)"
W=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
ls -la $W/job/terminal.json 2>&1; cat $W/job/terminal.json 2>&1 | head -c 1500; echo
L=$(ls $W/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl 2>/dev/null)
echo "lineage: $L"; [ -n "$L" ] && sha256sum $L && grep -c '"checkpoint_complete"' $L && tail -1 $L | head -c 600; echo
ls $W/runtime/womd-s20261008-v2/checkpoints/ 2>/dev/null | grep -c ckpt
sha256sum $W/runtime/womd-s20261008-v2/checkpoints/epoch=100-*.ckpt 2>&1
ls -d /proc/588710 2>&1
echo "=== formal seed-2/3 final ckpts on 241 (read-only)"
sha256sum /home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt /home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt 2>&1
stat -c '%A %s %n' /home/thsxw/cl131/formal_s2026100?/ckpt/epoch=100-*.ckpt 2>&1
for r in /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007 /home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008; do echo "-- $r"; find $r -name RUN_LINEAGE.jsonl -exec sha256sum {} \; 2>&1 | head -3; find $r -name 'epoch=100-*.ckpt' -exec sha256sum {} \; 2>&1 | head -3; done
echo "=== payloads for seeds 2/3"
sha256sum /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/job_payload.json /home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/job/job_payload.json 2>&1
echo "=== cl308 / cl286 dirs (names only)"
ls -ld /home/thsxw/cl131/cl308_* /home/thsxw/cl131/cl286* 2>&1 | head
date -Iseconds
