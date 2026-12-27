nvidia-smi -L >/dev/null
df -h /home/thsxw/labdrive_home | cat; findmnt -T /home/thsxw/labdrive_home | cat
ls /home/thsxw/labdrive_home | grep CL1331_WF_
ls -la /tmp3/thsxw_wf/wf1206_walk_02/ 2>/dev/null | grep s2026; tail -n 2 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log 2>/dev/null