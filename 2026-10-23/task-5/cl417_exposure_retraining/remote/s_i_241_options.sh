nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | while IFS=, read bus pid mem name; do pid=$(echo $pid); echo "$bus|$pid|$mem|$name|owner=$(stat -c %U /proc/$pid 2>/dev/null)|etime=$(ps -o etime= -p $pid 2>/dev/null)"; done
echo "=== disks"; df -B1 /mnt/evo /mnt/toshiba /home; lsblk -d -o NAME,ROTA,SIZE,MODEL 2>/dev/null; findmnt -o TARGET,SOURCE,FSTYPE /mnt/toshiba /mnt/evo /home
ls -ld /mnt/toshiba /mnt/toshiba/thsxw 2>&1; ls /mnt/toshiba 2>&1 | head
echo "=== pull key (ls only) and a no-op connection test 241 -> 243"
ls -l /home/thsxw/.ssh/id_pull243 2>&1
timeout 20 ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=10 thsxw@10.4.42.243 true < /dev/null; echo "pull_test_rc=$?"
echo "=== CL308 state (names and status files only)"
ls -la /home/thsxw/cl131/cl308_womd_noise_w1/work/status 2>&1 | tail -8
ls -lt /home/thsxw/cl131/cl308_womd_noise_w1/ctl 2>&1 | head -8
ps -u thsxw -o pid,etime,cmd --sort=start_time 2>/dev/null | grep -E "cl308|train_entry|bwrap" | grep -v grep | cut -c1-200 | head
echo "=== seed-2/3 runtime size (budget reference)"
du -sb /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007 /home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008 2>&1
