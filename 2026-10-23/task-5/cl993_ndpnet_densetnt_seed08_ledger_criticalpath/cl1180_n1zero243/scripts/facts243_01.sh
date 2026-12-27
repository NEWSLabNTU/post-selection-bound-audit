nvidia-smi --query-gpu=index,uuid,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only
echo "NOW $(date -Is)"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
nvidia-smi --query-compute-apps=pid --format=csv,noheader | while read p; do ps -o pid=,ppid=,user=,etimes=,rss=,args= -p $p | cut -c1-260; done
df -B1 --output=avail,size,target /mnt/disk1 /home /; nproc; free -g | head -2; cut -d' ' -f1-3 /proc/loadavg; lsblk -d -o NAME,ROTA,SIZE | head; findmnt -no SOURCE /mnt/disk1
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; tail -2 $J/job.log | cut -c1-300; cat $J/after/after.log; ls -la $J/after | head -20
for d in a_20261006_p1_t1 a_20261006_p2_t1 a_20261007_p1_t1; do ls -la $J/runs/$d | tail -n +2 | cut -c1-120; head -1 $J/runs/$d/timing.jsonl | cut -c1-400; done
ls $J $J/code $J/weights $J/lists; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; ls $A | head -40; $A/venv/bin/python -V
tmux ls
