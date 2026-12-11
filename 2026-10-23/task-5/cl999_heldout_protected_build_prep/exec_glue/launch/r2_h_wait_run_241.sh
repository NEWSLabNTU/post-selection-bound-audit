set -eu
# CL999A supplement 01 r2: wait (read-only) for the driver run to finish, then print status.
# Limit 40 min: the r1 run (same inputs, LabelFree loader) took about 12 min (r1 START_UTC/END_UTC printed below);
# the held-out loader took 30-160 s per system in the controls; 40 min is about 3x the r1 time.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
for f in START_UTC END_UTC; do printf "r1 %s: " "$f"; cat /home/thsxw/cl999_glue_rehearsal/r1/$f 2>/dev/null || echo -; done
cd /home/thsxw/cl999_glue_rehearsal/r2
for i in $(seq 1 80); do test -f RC && break; sleep 30; done
for f in START_UTC END_UTC RC PASS; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done
cat PUBLIC.json 2>/dev/null; echo
pgrep -f "apply_heldout_r2.py" -a | head -3 || true
ls -la private
test -f private/apply_error.txt && tail -30 private/apply_error.txt || true
free -g | head -2
