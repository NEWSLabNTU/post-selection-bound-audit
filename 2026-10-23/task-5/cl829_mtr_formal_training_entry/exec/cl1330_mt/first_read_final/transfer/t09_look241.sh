nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is; C=/home/thsxw/cl1341_transfer_code
tail -3 $C/receive.log | cut -c1-400; echo "-- r2"; tail -8 $C/receive_r2.log | cut -c1-600
tmux -L cl1341recv ls; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
timeout 9 ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/markers | tail -20
echo "count:"; cat /home/thsxw/cl1341_cv_rules_count/count.txt; ls /home/thsxw/cl1341_cv_rules_count
ps -u thsxw -o pid=,etimes=,cputimes=,args= | grep -a -E 'p01/code/entry5' | grep -v grep | cut -c1-60; uptime; df -B1G --output=avail,target /home; date -Is
