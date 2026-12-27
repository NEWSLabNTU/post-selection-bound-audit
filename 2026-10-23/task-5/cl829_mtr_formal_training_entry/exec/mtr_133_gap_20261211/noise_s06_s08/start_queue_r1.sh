set -eu
# On 133 or 139 (argument): starts the waiting noise queue (and on 133 the pull of 139's segments, one look every 30 min) in
# new windows of the existing tmux session, after checking that the CPU checks of the package passed and nothing is started yet.
HOST=$1; case "$HOST" in 139) P=/mnt/wd/thsxw; S=cl1017_t139;; 133) P=/var/tmp; S=cl1017_t133;; esac; P=$P/thsxw_mtr_womd0608_noise_pkg_20261212; cd "$P"
[ "$(grep -c '^PFN_PASS zero_n2_s0[68] ' check_job.log)" = 2 ]; [ "$(grep -cE '^SMOKE_VERIFIED 0[68] 2$' check_job.log)" = 2 ]; [ "$(grep -c '^REHEARSAL_ALL_PASS$' check_job.log)" = 1 ]
[ "$(grep -c 'Refused: process environment differs' check_job.log)" = 2 ]; grep -q '^JOB_DONE ' check_job.log; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo CHECKS_OK
[ ! -e queue.log ]; tmux has-session -t "$S"
tmux new-window -d -t "$S" -n noiseq "umask 077; cd $P && bash noise_queue_r1.sh $HOST >> queue.log 2>&1"
if [ "$HOST" = 133 ]; then [ ! -e segpull.log ]; tmux new-window -d -t "$S" -n segpull "umask 077; cd $P && PN_INTERVAL=1800 bash pull_139_noise_segs_r1.sh >> segpull.log 2>&1"; fi
sleep 4; cat queue.log; cat segpull.log 2>/dev/null || true; tmux list-windows -t "$S" -F '#S:#W'; echo START_QUEUE_END
