set -eu
# CL1020-34 section B. On 139 first, then 133 (argument): after every check of the package passed, parks the two waiting queues of this
# host (HOLD_REG, HOLD_CURVES: they pause before any use of the card and never claim anything) and starts share_queue_r1.sh in a new
# window of the existing tmux session. The certificate run, the old float32 queue with its hold files and the pulls are not touched.
umask 077
HOST=$1; case "$HOST" in 139) B=/mnt/wd/thsxw; S=cl1017_t139;; 133) B=/var/tmp; S=cl1017_t133;; esac; P=$B/thsxw_mtr_womd_share_pkg_20261212; cd "$P"
n() { grep -cE "$1" check_job.log || true; }
sha256sum -c --quiet --strict PACKAGE_SHA256.txt
[ "$(grep -c '^QCASE Q[0-9ab]* PASS$' check_job_2.log)" = 14 ]; grep -q '^SHARE_QUEUE_REHEARSAL_ALL_PASS$' check_job_2.log; [ "$(n '^JOB_DONE ')" = 1 ]
# the first run of the queue rehearsal lacked the read-back file in Q2, Q4, Q13 (r2 has it); nothing else may have failed
[ "$(grep -E 'FAIL|Traceback' check_job.log | cut -d' ' -f1,2 | tr '\n' ';')" = 'QCASE Q2;QCASE Q4;QCASE Q13;SHARE_QUEUE_REHEARSAL_FAIL;' ]
if [ "$HOST" = 139 ]; then [ "$(n '^CLAIM_TEST rows 80 .* by 133 6 tokens 80$')" = 1 ]; [ ! -e claims ]
else [ "$(n '^SHARE_DRIVER_REHEARSAL_ALL_PASS 0[678]$')" = 3 ]; [ "$(n '^NAS_READBACK2 differing_shards 0 ledgers_equal True')" = 1 ]; fi
echo CHECKS_OK; [ ! -e queue.log ]; tmux has-session -t "$S"
R=$B/thsxw_mtr_womd_reg_pkg_20261212; C=$B/thsxw_mtr_womd_curves_pkg_20261212
[ "$(grep -c ' RQ_TURN ' $R/queue.log || true)" = 0 ]; [ "$(grep -c ' CQ_TURN ' $C/queue.log || true)" = 0 ]; [ ! -e $C/NOISE_0P1M_DONE ]; [ ! -e $R/REG_GO ]
for s in 06 08; do [ -s "$B/thsxw_mtr_womd${s}_${HOST}_noise_20261212/noise/HOLD_NEW_SEGMENTS" ]; done
for f in $R/HOLD_REG $C/HOLD_CURVES; do [ -e "$f" ] || echo "CL1020-34: replaced by share_queue_r1.sh in $P. Keep this file for good: without it this queue would compute the same segments a second time. $(date -Iseconds)" > "$f"; echo "PARKED $f: $(cut -c1-70 "$f")"; done
tmux new-window -d -t "$S" -n shareq "umask 077; cd $P && bash share_queue_r1.sh $HOST >> queue.log 2>&1"
sleep 4; cat queue.log; tmux list-windows -t "$S" -F '#S:#W' | tr '\n' ' '; echo; tail -n 1 $R/queue.log; tail -n 1 $C/queue.log; grep -hE 'PART_[AB]_|PART_END|GATE_A' /var/tmp/thsxw_mtr_womd08_${HOST}_20261212/trig/s08.log | tail -n 1 | cut -c1-200; echo START_SHARE_END
