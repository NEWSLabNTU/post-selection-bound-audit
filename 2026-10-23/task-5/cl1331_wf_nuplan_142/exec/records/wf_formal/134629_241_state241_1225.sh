nvidia-smi -L >/dev/null
date '+NOW %F %T'; uptime
R=/home/thsxw/wf_nuplan_7b_241_a01
tmux ls
ls -la $R $R/service/ex | cut -c1-160 | tail -n 60
df -h /home | cat
findmnt -no FSTYPE,SOURCE /home/thsxw/labdrive_home; timeout 25 ls /home/thsxw/labdrive_home | grep -c CL1331_WF
