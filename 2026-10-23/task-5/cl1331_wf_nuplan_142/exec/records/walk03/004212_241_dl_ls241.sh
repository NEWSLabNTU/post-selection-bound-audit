nvidia-smi -L >/dev/null
date '+NOW %F %T'; for x in /home/thsxw/wf_nuplan_7b_walk_01/failed_0[1-4]; do echo "F $x $(timeout 10 ls -A $x | tr '\n' ' ' | cut -c1-240)"; done
ls -l /home/thsxw/wf_nuplan_7b_walk_0[123]/setup/key.bin | cut -c1-140; df -h /home | tail -n 1; ps -eo user:10,etime,stat,args | grep 'sha256su[m]' | grep -c walk_0
