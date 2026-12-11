# CL471 supplement 06: wait up to 9 minutes for the rerun, then show its logs (read-only).
nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/cl471/rehearsal_s06_20261122T193953
for i in $(seq 1 54); do
  grep -q '^RUN_END' $R/run.log && break
  sleep 10
done
date -Iseconds
echo "driver processes: $(pgrep -u thsxw -fc '[s]06_rehearse_v1.py')"
echo "repack ok markers: $(ls /tmp3/thsxw_wf/repack/markers/*.ok | wc -l)"
cat $R/run.log
cat $R/driver.log
[ -e $R/added_case.log ] && cat $R/added_case.log
echo END_WAIT
