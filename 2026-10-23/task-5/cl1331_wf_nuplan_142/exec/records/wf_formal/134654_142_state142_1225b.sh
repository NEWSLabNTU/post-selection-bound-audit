nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206
for s in 06 07 08; do echo "== $s"; cat $R/s202610$s.access.json; echo; cat $R/s202610$s.done.json; echo; cat $R/service/ex/s202610$s.exit.json; echo; cat $R/service/ex/s202610$s.time.json; echo; ls $R/s202610$s | wc -l; du -sb $R/s202610$s; done
df -B1 /home/thsxw/labdrive_home | cat
ls -d /home/thsxw/labdrive_home/CL1331_WF_* 
ls /tmp3/thsxw_wf/wf1206_walk_02 /tmp3/thsxw_wf/wf1206_walk_02/service/ex | cat
