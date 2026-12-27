set -u
# CL1154 section 2, started by wait_241_s08.py in tmux: zero segments of seed 08 on 241 GPU1. s08_run.py: the 32-window check of this card for 08 (H-1), then it
# waits for the rows reserved on 139, then arms V and R of these rows only (zero_queue.py, the program of 133 and 139). One stream of output: the
# terminal, with a copy in run_s08/queue.log. No labels, no scoring; sends no signal, deletes nothing.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08
cd "$R/pkg" || exit 3
sha256sum -c --quiet --strict PACKAGE_SHA256.txt || { echo "RUN_REFUSED package digests"; exit 3; }
mkdir "$R/run_s08" "$R/out" || { echo "RUN_REFUSED the run folder exists"; exit 3; }
cp claim_row.py "$R/run_s08/claim_row.py"
/usr/bin/python3 -I -B s08_run.py CONFIG_241_S08.json 2>&1 | tee "$R/run_s08/queue.log"
echo "RUN_241_S08_END rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$R/run_s08/queue.log"
