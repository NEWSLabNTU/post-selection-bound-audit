# Read-only wait on 241 for the read-back of the joined seed-06 certificate (one connection, one look a minute, up to 100 min).
# r2: also stops when the job has no process any more, and prints the process at the start.
L=/home/thsxw/mtr_formal_241/throughput06_20261206/s06_join_20261212/job.log
date -Iseconds; pgrep -af 'verify_certificate' | grep -v pgrep | cut -c1-220; echo START_LOOK_END
for i in $(seq 1 100); do
  grep -qE '^JOB_DONE|_EXIT [1-9]|JOIN_REFUSED|Traceback' "$L" && break
  pgrep -f 'verify_certificate' > /dev/null || { sleep 5; grep -q '^JOB_DONE' "$L" || echo NO_PROCESS; break; }
  sleep 60
done
date -Iseconds; tail -n 22 "$L" | cut -c1-300; echo WAIT_JOIN_END
