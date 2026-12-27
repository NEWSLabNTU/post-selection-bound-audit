set -u
# CL1017-14: read-only look at the 133 driver r5 CPU smoke (smoke5) and the seed-06 process list (pids only).
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
grep -vE 'UserWarning|IntTensor|warnings.warn' "$D/smoke5_job.log" | cut -c1-300 | tail -n 40
echo "SEED06_PROCS $(pgrep -u thsxw -f 'certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py' | tr '\n' ' ')"
echo CL1017_14_READ_SMOKE5_END
