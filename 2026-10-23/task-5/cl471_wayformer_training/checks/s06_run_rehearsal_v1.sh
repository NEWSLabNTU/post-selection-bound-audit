# CL471 supplement 06 on 142, detached: the 49-case rerun, then (only if all 49 are as expected) the added case.
# usage: bash s06_run_rehearsal_v1.sh R
R=$1
PY=/home/thsxw/cl464/venv310/bin/python
export PYTHONDONTWRITEBYTECODE=1
set -C
"$PY" -B "$R/h/s06_rehearse_v1.py" "$R" > "$R/driver.log" 2>&1
rc=$?
echo "DRIVER_EXIT $rc $(date -Iseconds)"
if [ "$rc" = 0 ]; then
  "$PY" -B "$R/h/s06_added_case_v1.py" "$R" > "$R/added_case.log" 2>&1
  echo "ADDED_CASE_EXIT $? $(date -Iseconds)"
else
  echo "ADDED_CASE_NOT_RUN: the 49 were not all as expected"
fi
echo "RUN_END"
