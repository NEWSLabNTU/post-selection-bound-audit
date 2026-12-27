set -eu
umask 077
date -Is
cd /home/thsxw/ndp_n1zero118_20261214
test "$(pwd -P)" = /home/thsxw/ndp_n1zero118_20261214
printf '%s  %s\n' 'cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897' code/ndp_job.sh | sha256sum -c -
test "$(tmux list-panes -t ndp_n1zero118 -F '#S #{pane_pid} #{pane_dead}')" = "ndp_n1zero118 696389 0"
test ! -e /home/thsxw/dense_n2zero118_20261214/FINISHED_36
test ! -e YIELD
test ! -L YIELD
test -z "$(find done -maxdepth 1 -type f -name '*_s*' -print -quit)"
tail -1 job.log | grep -F ' WAIT_CONDITIONS missing: n2_over'
python3 -IB - <<'PY'
import os
with open('YIELD','x') as f:
    f.write('CL1272 owner holds subsequent work on 118 pending criteria, 2026-12-15\n')
    f.flush()
    os.fsync(f.fileno())
PY
sha256sum YIELD
for tick in $(seq 1 16); do
  if tail -n 1 job.log | grep -qF ' JOB_END rc 9 before the conditions'; then
    tail -n 3 job.log
    date -Is
    exit 0
  fi
  sleep 5
done
tail -n 3 job.log
exit 2
