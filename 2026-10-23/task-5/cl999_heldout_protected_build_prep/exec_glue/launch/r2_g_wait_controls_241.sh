set -eu
# CL999A supplement 01 r2: wait (read-only) for the loader controls to finish, then print their output.
# Limit 40 min: the dev feature build took 134 s per system; three systems, each built twice (LabelFree with the
# table, HeldoutInputs from the cache) plus comparisons, estimated ~15 min; 40 min is about 2.5x that.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r2
for i in $(seq 1 80); do test -f checks/LOADER_CONTROLS_RC && break; sleep 30; done
for f in checks/LOADER_CONTROLS_START_UTC checks/LOADER_CONTROLS_END_UTC checks/LOADER_CONTROLS_RC; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done
pgrep -f "loader_controls.py" -a | head -3 || true
cat checks/loader_controls.txt
free -g | head -2
