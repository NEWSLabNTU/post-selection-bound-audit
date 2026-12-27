# Read-only wait on 241 for the end of the seed-06 certificate join job (one connection, one look a minute, up to 100 min).
L=/home/thsxw/mtr_formal_241/throughput06_20261206/s06_join_20261212/job.log
for i in $(seq 1 100); do grep -qE '^JOB_DONE|_EXIT [1-9]|JOIN_REFUSED|Traceback' "$L" && break; sleep 60; done
date -Iseconds; tail -n 30 "$L" | cut -c1-300; echo WAIT_JOIN_END
