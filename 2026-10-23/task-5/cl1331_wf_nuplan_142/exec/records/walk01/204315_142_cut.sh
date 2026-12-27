nvidia-smi -L >/dev/null
for i in $(seq 600); do
  n=$(ls -d /home/thsxw/labdrive_home/CL1331_WF_walk01_*/from241/0000/000012.00.ok 2>/dev/null | wc -l)
  if [ "$n" -gt 1 ]; then touch /tmp3/thsxw_wf/wf1206_walk_01/service/ex/receive_history.cancel; echo CUT at $(date +%T); exit 0; fi
  sleep 0.1
done
echo NEVER
