nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: the two-window trial, its audit, and who holds 7.7 GB on the card (CL1185 asks for user, start time, command line)
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; echo "NOW $(date -Is)"; ls -la $J/trial | cut -c1-120; grep -v '^{"window_id"' $J/trial/trial.log | cut -c1-1800; echo "== audit"; cat $J/trial/opened.json; echo; echo "== who"; for q in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid,ppid,user:20,lstart,etime,cmd -p $q | tail -1 | cut -c1-400; done
