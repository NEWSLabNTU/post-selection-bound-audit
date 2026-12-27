nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
export LC_ALL=C
date -Is
hostname
nproc
free -g | sed -n 2p
echo "== compute processes per GPU with owner"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-200; done
echo "== tmux sessions"
tmux ls 2>&1 | head
echo "== disks"
df -B1 / /mnt/renegade /home 2>/dev/null
echo "== NAS seed-06 epoch-40 replica"
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040-bbb2dada56e554676.ckpt.replica 2>&1
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040-bbb2dada56e554676.ckpt.replica.tensor_digests.json 2>&1
echo "== mtr_formal_118 tree"
find /home/thsxw/mtr_formal_118 -maxdepth 3 -not -name '*.pyc' 2>/dev/null | head -60
echo "== configs naming required env"
grep -rl "required_process_env" /home/thsxw/mtr_formal_118 2>/dev/null | head
echo "== python candidates"
ls -d /home/thsxw/cl820/*/bin/python* /home/thsxw/cl820/cl823/*/bin/python* /home/thsxw/mtr_formal_118/*/bin/python* 2>/dev/null
echo "== MetaDrive / ScenarioNet sources"
ls -d /home/thsxw/cl820/*MetaDrive* /home/thsxw/cl820/cl823/*MetaDrive* /home/thsxw/cl820/cl823/*/MetaDrive /home/thsxw/cl464/src/MetaDrive 2>/dev/null
ls /home/thsxw/cl820/cl823 2>/dev/null | head -40
echo PROBE_118_DONE
