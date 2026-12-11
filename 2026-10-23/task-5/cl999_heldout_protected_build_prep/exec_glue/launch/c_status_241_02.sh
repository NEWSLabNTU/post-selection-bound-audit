set -u
umask 077
# CL999A status (read-only), version 02: c_status_241.sh stopped under set -e when PUBLIC.json did not exist yet.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r1 || exit 1
for f in STAGED_UTC START_UTC END_UTC RC PASS; do printf '%s: ' "$f"; cat "$f" 2>/dev/null || echo -; done
if test -f PUBLIC.json; then cat PUBLIC.json; echo; fi
pgrep -f 'apply_heldout.py' -a | head -3
ls -la private
if test -f private/apply_error.txt; then tail -30 private/apply_error.txt; fi
