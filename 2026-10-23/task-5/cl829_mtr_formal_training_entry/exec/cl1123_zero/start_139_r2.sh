set -eu
# CL1123, CL1124, CL1132 on 139 (second version: seed 06 has its own preflight, the install log holds those of 07 and 08): the queue (waits for the 80 shared noise rows of this host to end) and check K (CPU, nice 19), each in its own tmux window with one stream on the
# terminal and a copy in a log. Starts after the install job passed. Sends no signal, deletes nothing.
umask 077
P=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg; cd "$P"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK $(date -Iseconds)"
grep -q '^JOB_DONE' install_job.log; [ "$(grep -c '^PREFLIGHT_OK' install_job.log)" = 2 ]; grep -q '^CARD_CHECK GPU-.* listed True' install_job.log; [ ! -e queue.log ]; [ ! -e k.log ]
! tmux has-session -t "=cl1123_t139" 2>/dev/null
tmux new-session -d -s cl1123_t139 -n zeroq -c "$P" "/usr/bin/python3 -I -B zero_queue.py 139 CONFIG_139.json 2>&1 | tee -a queue.log"
tmux new-window -d -t "=cl1123_t139:" -n k -c "$P" "nice -n 19 /usr/bin/python3 -I -B run_k.py CONFIG_139.json $P/../k 4 06 07 08 2>&1 | tee -a k.log"
for i in $(seq 1 20); do [ -s queue.log ] && [ -s k.log ] && break; read -t 1 < <(sleep 1) || true; done
tmux list-windows -t "=cl1123_t139:" -F '#{window_name} #{pane_pid} #{pane_current_command}'; head -n 3 queue.log; head -n 3 k.log
pgrep -u thsxw -af 'zero_queue.py 139|run_k.py CONFIG_139' | grep -v tmux; echo "START_END $(date -Iseconds)"
