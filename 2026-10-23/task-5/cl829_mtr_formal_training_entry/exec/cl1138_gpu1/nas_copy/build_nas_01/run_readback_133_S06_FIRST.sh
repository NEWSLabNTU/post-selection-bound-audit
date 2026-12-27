set -eu
# CL1163 part B on 133: readback of S06_FIRST, once, in tmux.
umask 077
cd /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/nas_readback_cl1163; sha256sum -c --quiet --strict SUMS.txt; [ -s SENT_S06_FIRST.json ]; [ ! -e readback_S06_FIRST.log ]; ! tmux has-session -t "=cl1163_nas_readback" 2>/dev/null
tmux new-session -d -s cl1163_nas_readback -c "$PWD" "/usr/bin/python3 -I -B nas_copy.py readback LIST_S06_FIRST.json SENT_S06_FIRST.json READ_S06_FIRST.jsonl 2>&1 | tee readback_S06_FIRST.log"
for i in $(seq 1 30); do [ -s readback_S06_FIRST.log ] && break; sleep 1; done; cat readback_S06_FIRST.log; tmux list-panes -t "=cl1163_nas_readback" -F '#{pane_pid}' || true; echo "SENT_RUN $(date -Iseconds)"
