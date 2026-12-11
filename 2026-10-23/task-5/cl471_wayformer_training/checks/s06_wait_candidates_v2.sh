# CL471 supplement 06: wait up to 9 minutes for the candidates' rehearsal, then show its logs (read-only).
# Reads the run log only until the run has ended: its own command line must not name what the rehearsal's pgrep looks for.
R=/tmp3/thsxw_wf/cl471/rehearsal_s06_candidates_20261122T201611
for i in $(seq 1 54); do
  grep -q '^RUN_END' $R/run.log && break
  sleep 10
done
nvidia-smi -L >/dev/null
date -Iseconds
cat $R/run.log
cat $R/start.log
[ -e $R/extra.log ] && cat $R/extra.log
echo END_WAIT
