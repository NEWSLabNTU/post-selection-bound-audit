set -eu
# CL1017-35. On 133 or 139 (argument): after every CPU check of the package passed, puts the new curve allotments in place (the old
# file is kept as ALLOT_r1.txt) and starts the registered-arithmetic queue, and on 133 the second pull, in new windows of the
# existing tmux session. The old queue, its hold files and the curve queue are left as they are.
HOST=$1; case "$HOST" in 139) B=/mnt/wd/thsxw; S=cl1017_t139;; 133) B=/var/tmp; S=cl1017_t133;; esac; P=$B/thsxw_mtr_womd_reg_pkg_20261212; cd "$P"
n() { grep -cE "$1" check_job.log || true; }
[ "$(n '^REG_DRIVER_REHEARSAL_ALL_PASS 0[678]$')" = 3 ]; [ "$(n '^REG_QUEUE_REHEARSAL_ALL_PASS$')" = 1 ]; [ "$(n '^T_CONTROL_ALL_PASS$')" = 1 ]; [ "$(n '^T_S0_ALL_PASS$')" = 1 ]
[ "$(n '^T_FULL PASS windows 5858 ')" = 1 ]; [ "$(n '^JOB_DONE ')" = 1 ]; [ "$(n 'FAIL|Traceback')" = 0 ]; [ "$HOST" = 139 ] || [ "$(n '^REG_PULL_REHEARSAL_ALL_PASS$')" = 1 ]
sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo CHECKS_OK
[ ! -e queue.log ]; tmux has-session -t "$S"; grep -q 'CQ_WAIT the 0.1 m noise' ../thsxw_mtr_womd_curves_pkg_20261212/queue.log; [ ! -e ../thsxw_mtr_womd_curves_pkg_20261212/NOISE_0P1M_DONE ]
for s in 06 08; do [ -s "$B/thsxw_mtr_womd${s}_${HOST}_noise_20261212/noise/HOLD_NEW_SEGMENTS" ]; done; echo OLD_QUEUE_HELD
for s in 07 06 08; do T=$B/thsxw_mtr_womd${s}_${HOST}_curves_20261212/tools; [ ! -e "$T/ALLOT_r1.txt" ]; mv "$T/ALLOT.txt" "$T/ALLOT_r1.txt"; cp "tables/ALLOT_${HOST}_curves_r2.txt" "$T/ALLOT.txt"; echo "ALLOT $s curves: $(tr '\n' ' ' < "$T/ALLOT.txt") 0.1 m: $(tr '\n' ' ' < "$T/ALLOT_reg_0p1m.txt") 0.01 m: $(tr '\n' ' ' < "$T/ALLOT_reg_n2_0p01m.txt")"; done
tmux new-window -d -t "$S" -n regq "umask 077; cd $P && bash reg_queue_r1.sh $HOST >> queue.log 2>&1"
if [ "$HOST" = 133 ]; then [ ! -e regpull.log ]; tmux new-window -d -t "$S" -n regpull "umask 077; cd $P && PN_TABLE=$P/tables/PULL_139.txt bash pull_139_reg_r1.sh >> regpull.log 2>&1"; fi
sleep 5; cat queue.log; cat regpull.log 2>/dev/null || true; tmux list-windows -t "$S" -F '#S:#W'; tail -n 1 ../thsxw_mtr_womd0608_noise_pkg_20261212/queue.log ../thsxw_mtr_womd_curves_pkg_20261212/queue.log; echo START_REG_END
