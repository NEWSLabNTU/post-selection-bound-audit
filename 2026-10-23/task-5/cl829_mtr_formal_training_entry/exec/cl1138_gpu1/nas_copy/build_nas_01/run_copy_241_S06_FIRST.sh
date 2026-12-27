set -eu
# CL1163 part B on 241: copy of S06_FIRST, once, in tmux.
umask 077
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/nas_copy_cl1163; sha256sum -c --quiet --strict SUMS.txt; [ ! -e copy_S06_FIRST.log ]; ! tmux has-session -t "=cl1163_nas_copy" 2>/dev/null
tmux new-session -d -s cl1163_nas_copy -c "$PWD" "/usr/bin/python3 -I -B nas_copy.py copy LIST_S06_FIRST.json SENT_S06_FIRST.json 2>&1 | tee copy_S06_FIRST.log"
for i in $(seq 1 30); do [ -s copy_S06_FIRST.log ] && break; sleep 1; done; cat copy_S06_FIRST.log; tmux list-panes -t "=cl1163_nas_copy" -F '#{pane_pid}' || true; echo "SENT_RUN $(date -Iseconds)"
