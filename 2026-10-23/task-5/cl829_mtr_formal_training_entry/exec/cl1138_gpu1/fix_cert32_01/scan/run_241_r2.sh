set -u
# CL1166 section 2 item 1, on 241 in tmux: the queue of seed 06 goes on from the step that stopped (zero_queue.py unchanged, same table, same claims; finished steps are skipped by their receipts).
# usage: bash run_241_r2.sh gpu1 | gpu0      gpu1: the run of 06:32 in its own work folder. gpu0: a second instance on GPU0 (item 3: one process, at most 12,288 MiB), same table,
# own work folder; it pauses before its next step as long as a process of the multi-object WOMD run is alive. No labels, no scoring; sends no signal, deletes nothing.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; F=$R/fix_cert32_r2
cd "$R/pkg" || exit 3
sha256sum -c --quiet --strict "$F/PACKAGE_SHA256_R2.txt" || { echo "RUN_REFUSED package digests"; exit 3; }
case "${1:-}" in
  gpu1) H=241; C=CONFIG_241.json; W=$R/run_s06; T=RUN_241_END ;;
  gpu0) H=241g0; C=$F/CONFIG_241_GPU0.json; W=$R/run_s06_gpu0; T=RUN_241_GPU0_END ;;
  *) echo "usage"; exit 3 ;;
esac
/usr/bin/python3 -I -B zero_queue.py $H $C 2>&1 | tee -a "$W/queue.log"
echo "$T rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$W/queue.log"
