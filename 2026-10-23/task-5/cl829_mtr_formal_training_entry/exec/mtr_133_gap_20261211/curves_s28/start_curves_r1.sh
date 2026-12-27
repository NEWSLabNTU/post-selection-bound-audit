set -eu
# On 133 or 139 (argument): starts the waiting curve queue (and on 133 the pull of 139's curve segments) in new windows of the
# existing tmux session, after checking that every CPU check of the package passed and nothing is started yet.
HOST=$1; case "$HOST" in 139) P=/mnt/wd/thsxw; S=cl1017_t139;; 133) P=/var/tmp; S=cl1017_t133;; esac; P=$P/thsxw_mtr_womd_curves_pkg_20261212; cd "$P"
n() { grep -cE "$1" check_job.log || true; }
[ "$(n '^PFC_ALL_PASS 0[678]$')" = 3 ]; [ "$(n '^DRIVER_REHEARSAL_ALL_PASS 0[678]$')" = 3 ]; [ "$(n '^QUEUE_REHEARSAL_ALL_PASS$')" = 1 ]; [ "$(n '^JOB_DONE ')" = 1 ]
[ "$(n 'FAIL')" = 0 ]; [ "$HOST" = 139 ] || [ "$(n '^PULL_REHEARSAL_ALL_PASS$')" = 1 ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo CHECKS_OK
[ ! -e queue.log ]; tmux has-session -t "$S"
tmux new-window -d -t "$S" -n curveq "umask 077; cd $P && bash curve_queue_r1.sh $HOST >> queue.log 2>&1"
if [ "$HOST" = 133 ]; then [ ! -e curvepull.log ]; tmux new-window -d -t "$S" -n curvepull "umask 077; cd $P && bash pull_139_curves_r1.sh >> curvepull.log 2>&1"; fi
sleep 5; cat queue.log; cat curvepull.log 2>/dev/null || true; tmux list-windows -t "$S" -F '#S:#W'; tail -n 1 ../thsxw_mtr_womd0608_noise_pkg_20261212/queue.log; echo START_CURVES_END
