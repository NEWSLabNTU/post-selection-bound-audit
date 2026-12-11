set -eu
umask 077
# CL999A status (read-only)
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r1
for f in STAGED_UTC START_UTC END_UTC RC PASS; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done
cat PUBLIC.json 2>/dev/null; echo
pgrep -f "apply_heldout.py" -a | head -3 || true
ls -la private
test -f private/apply_error.txt && tail -30 private/apply_error.txt || true
