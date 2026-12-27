set -eu
cd /mnt/p5plus/thsxw/cl1255_dense08_replay
date -Is
if tmux has-session -t =cl1255_dense08 2>/dev/null; then echo ACTIVE; else echo INACTIVE;fi
find . -maxdepth 1 -name 'started_*' -type f | wc -l
sha256sum job.log
cat job.log
date -Is
