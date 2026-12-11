# CL471 start: read-only look at 142 after the one send (also the look to use if the send is not confirmed).
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
W=/home/thsxw/wf_train; L=/tmp3/thsxw_wf/formal_logs
echo "NOW $(date -Iseconds)"
pids=$(pgrep -u thsxw -f '[t]ools/formal_daemon_v3_1[.]py' | tr '\n' ' ')
echo "daemon_pids [$pids]"
echo "formal_daemons_any $(pgrep -u thsxw -fc '[f]ormal_daemon[^ ]*[.]py')"
echo "train_or_launch $(pgrep -u thsxw -fc '[t]rain_entry[.]py|[e]ntry_launcher[.]py')"
for p in $pids; do
  ps -o pid,ppid,sid,etime,args -p "$p"
  echo "cwd $(readlink /proc/$p/cwd)"
  echo "fd1 $(readlink /proc/$p/fd/1)"
  echo "fd2 $(readlink /proc/$p/fd/2)"
done
echo "### placed"
cd $W && sha256sum tools/formal_daemon_v3_1.py tools/launch_preconditions_v1.py refs/autobot_formal-s20261007-v1.json frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json
echo "### formal_logs"
ls -la $L
cat $L/acceptance_0001.before.sha256
sha256sum $L/acceptance_0001.before.json
echo "### daemon log"
cat $L/formal_daemon_v3_1.log
echo "### state"
cat $W/daemon_state.json; echo
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "AVAIL /tmp3 $(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')"
echo "ok_markers $(ls /tmp3/thsxw_wf/repack/markers/*.ok | wc -l)"
echo "END_AFTER_START"
