set -eu
# CL1123, CL1124, CL1132, CL1133 on 133: the queue (waits for the 80 shared noise rows of this host to end), the 32 reference windows of the main certificates of seeds 07 and 08
# (08 waits for its merge on 139) and the copier of the finished folders of 139 to the NAS, each in its own tmux window with one stream on the terminal and a copy in a log.
umask 077
P=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg; cd "$P"; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK $(date -Iseconds)"
grep -q '^JOB_DONE' install_job.log; [ "$(grep -c '^PREFLIGHT_OK' install_job.log)" = 2 ]; grep -q '^CARD_CHECK GPU-.* listed True' install_job.log; [ ! -e queue.log ]; [ ! -e ref.log ]; [ ! -e pull.log ]
! tmux has-session -t "=cl1123_t133" 2>/dev/null
tmux new-session -d -s cl1123_t133 -n zeroq -c "$P" "/usr/bin/python3 -I -B zero_queue.py 133 CONFIG_133.json 2>&1 | tee -a queue.log"
tmux new-window -d -t "=cl1123_t133:" -n ref -c "$P" "nice -n 19 /usr/bin/python3 -I -B make_ref_cert.py CONFIG_133.json 07 08 2>&1 | tee -a ref.log"
tmux new-window -d -t "=cl1123_t133:" -n pull -c "$P" "nice -n 19 /usr/bin/python3 -I -B pull_139.py CONFIG_133.json 2>&1 | tee -a pull.log"
for i in $(seq 1 40); do [ -s queue.log ] && [ -s pull.log ] && [ -s ref.log ] && break; read -t 1 < <(sleep 1) || true; done
tmux list-windows -t "=cl1123_t133:" -F '#{window_name} #{pane_pid} #{pane_current_command}'; head -n 3 queue.log; head -n 3 ref.log; head -n 3 pull.log
pgrep -u thsxw -af 'zero_queue.py 133|make_ref_cert.py CONFIG_133|pull_139.py CONFIG_133' | grep -v tmux; echo "START_END $(date -Iseconds)"
