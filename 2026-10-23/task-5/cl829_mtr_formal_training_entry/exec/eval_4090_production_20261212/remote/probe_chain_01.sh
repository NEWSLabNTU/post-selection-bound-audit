nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: what is on 118 for the two chains
date -Is
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
ls -la $P $P/tools $P/jobs $P/release 2>&1 | head -90
ls $P/log; ls $P/log/*/ | head -120
df -BG /home/thsxw /home/thsxw/labdrive_home | cat
tmux ls 2>&1 | head; ps -u thsxw -o pid,lstart,etime,args | grep -E "dense|chain|ledger|diag" | grep -v grep | cut -c1-220
which tmux setsid
