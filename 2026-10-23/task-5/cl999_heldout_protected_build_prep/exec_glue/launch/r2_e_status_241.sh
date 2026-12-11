set -eu
umask 077
# CL999A supplement 01 r2 status (read-only)
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
for f in STAGED_UTC START_UTC END_UTC RC PASS checks/LOADER_CONTROLS_START_UTC checks/LOADER_CONTROLS_END_UTC checks/LOADER_CONTROLS_RC; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done
cat PUBLIC.json 2>/dev/null; echo
pgrep -f "apply_heldout_r2.py|loader_controls.py" -a | head -6 || true
ls -la private
test -f private/apply_error.txt && tail -30 private/apply_error.txt || true
test -f checks/loader_controls.txt && cat checks/loader_controls.txt || true
