# CL471 supplement 05: wait up to 9 minutes for the rehearsal driver, then show its log (read-only).
nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/cl471/rehearsal_s05_20261122T190841
for i in $(seq 1 54); do
  grep -q '^END ' $R/driver.log && break
  [ "$(pgrep -u thsxw -fc '[s]05_rehearse_v1.py')" -gt 0 ] || break
  sleep 10
done
date -Iseconds
echo "driver processes: $(pgrep -u thsxw -fc '[s]05_rehearse_v1.py')"
cat $R/driver.log
