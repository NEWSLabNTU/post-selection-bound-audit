set -u
# CL1138, started by wait_241.py in tmux: seed 06 on 241 GPU1. Check of this card (H-1), formal order ledger, check of this card (H-2), certificate twin,
# then arms V and R of the eight zero segments (zero_queue.py, the program of 133 and 139; its table here is TABLE_241.txt). One stream of output: the
# terminal, with a copy in run_s06/queue.log. No labels, no scoring; sends no signal, deletes nothing.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1
cd "$R/pkg" || exit 3
sha256sum -c --quiet --strict PACKAGE_SHA256.txt || { echo "RUN_REFUSED package digests"; exit 3; }
mkdir "$R/run_s06" "$R/out" || { echo "RUN_REFUSED the run folder exists"; exit 3; }
cp claim_row.py "$R/run_s06/claim_row.py"; cp TABLE_241.txt "$R/run_s06/TABLE.txt"
/usr/bin/python3 -I -B zero_queue.py 241 CONFIG_241.json 2>&1 | tee "$R/run_s06/queue.log"
echo "RUN_241_END rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$R/run_s06/queue.log"
