nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; df -B1 --output=avail,target / /home/thsxw/labdrive_home; J=/home/thsxw/ndp_n1zero118_20261214
echo "shards done $(ls $J/done | grep -c _s) of 48 processes per card [$(cat $J/PROCS)]"; tail -14 $J/job.log | cut -c1-330; grep -c " GATE_R_HIT " $J/job.log; for f in $(grep -l NAS_WAIT $J/runs/*.log 2>/dev/null | tail -4); do echo "NAS_WAIT $f"; grep NAS_WAIT $f | sed -n '1p;$p' | cut -c1-260; done; ls -la $J/runs/*/HOLDING 2>/dev/null; tmux ls
