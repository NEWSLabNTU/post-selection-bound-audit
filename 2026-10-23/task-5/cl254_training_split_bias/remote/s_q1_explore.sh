date -Iseconds; hostname; uptime; nproc; free -g | head -2
nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
df -h | grep -v -E 'tmpfs|loop|udev|efivar'
echo "--- training roots (names only)"
for r in /mnt /home/thsxw /data /mnt/disk1 /mnt/wd /mnt/evo; do test -d $r && nice -n 19 ionice -c2 -n7 find $r -maxdepth 7 -name 'train-s02-batch-0001*' -not -path '/proc/*' 2>/dev/null | head -20; done | sort -u
echo "--- job_payload"
nice -n 19 ionice -c2 -n7 find /home/thsxw -maxdepth 7 -name 'job_payload*.json' 2>/dev/null | head -20
echo "--- checkpoints epoch=100"
for r in /home/thsxw /mnt; do nice -n 19 ionice -c2 -n7 find $r -maxdepth 9 -name 'epoch=100-*.ckpt' 2>/dev/null | head -20; done | sort -u
echo "--- autobot.py"
for r in /home/thsxw /mnt; do nice -n 19 ionice -c2 -n7 find $r -maxdepth 9 -path '*models/autobot/autobot.py' 2>/dev/null | head -12; done | sort -u
echo "--- python envs"
ls -d /mnt/*/thsxw/unitraj_av2_v1/env/miniforge3/envs/* /home/thsxw/*/env/*/envs/* /home/thsxw/miniforge3/envs/* 2>/dev/null | head
ls -d /home/thsxw/cl131 /home/thsxw/cl131/cl254_trainbias /home/thsxw/cl254_trainbias 2>&1 | head
