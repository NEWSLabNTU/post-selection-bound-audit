# CL966 supplement 02 step 4: launch the one real read (detached).  Writes only under /home/thsxw/cl131/cl966_d2.
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv
free -g
date '+%F %T %z'
R=/home/thsxw/cl131/cl966_d2
[ -e "$R/b_real" ] && { echo "STOP: b_real exists"; exit 6; }
[ -e "$R/b_real.nohup" ] && { echo "STOP: b_real.nohup exists"; exit 6; }
echo "CL162_REAL_LABEL_UNLOCK set? [${CL162_REAL_LABEL_UNLOCK:-no}]"
sha256sum "$R/code/run_d2.sh"
cd "$R"
nohup setsid bash code/run_d2.sh full /home/thsxw/cl131/cl966_d2/b_real /home/thsxw/cl131/cl183_seed1/table_real /home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json /home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json < /dev/null > "$R/b_real.nohup" 2>&1 &
echo "launched pid $!"
date '+%F %T %z'
sleep 3
cat "$R/b_real/launcher.log" 2>/dev/null
ps -o pid,ppid,ni,etime,args -u thsxw | grep -E "run_d2|d2_dayseries" | grep -v grep
