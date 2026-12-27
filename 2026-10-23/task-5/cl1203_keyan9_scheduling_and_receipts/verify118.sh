set -eu
date -Is
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}'
for j in /home/thsxw/dense_subset118_20261214 /home/thsxw/ndp_n1zero118_20261214; do
  echo "$j"
  if [ ! -d "$j" ]; then echo ABSENT; continue; fi
  cd "$j"
  sha256sum code/*job.sh
  head -3 job.log
  pid=$(awk '/ JOB_START /{print $6;exit}' job.log)
  ps -p "$pid" -o pid,ppid,etime,args | cut -c1-180
  if [ -e BASELINE ]; then echo BASELINE_EXISTS; else echo BASELINE_ABSENT; fi
done
cd /home/thsxw/dense_checks118_20261214
if [ -e MISMATCH ]; then echo CHECK_MISMATCH_EXISTS; else echo CHECK_MISMATCH_ABSENT; fi
printf 'PTU_PASS '; grep -c ' ptu rc=0 PASS' job.log || :
printf 'CHECK_LOG_BAD '; grep -Ec 'MISMATCH|SHARD_FAIL|STOPPED' job.log || :
tail -n 2 job.log | cut -c1-160
cd /home/thsxw/dense_main118_20261214
printf 'MAIN_DONE '; ls done | grep -c '_s'
tail -n 2 job.log | cut -c1-160
date -Is
