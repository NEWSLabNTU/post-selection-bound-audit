set -u
# Read-only: full run log and driver text of the seed-06 certificate middle segment on 133 (12-11). No writes.
date -Iseconds
D=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
echo RUN_LOG
cat "$D/run.log"
echo RUN_MIDDLE_PY
cat "$D/run_middle.py"
echo INPUT_READY
cat "$D/INPUT_READY.json"
echo
S=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210
echo STAGE
ls -la --time-style=+%m-%d_%H:%M "$S" "$S/computed" 2>&1 | head -30
echo CL829_133L_END
