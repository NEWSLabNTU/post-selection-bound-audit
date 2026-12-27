set -eu
cd /home/thsxw/cl1254_mtr139
date -Is
if test -f GPU_EXIT.txt; then cat GPU_EXIT.txt; sha256sum GPU_EXIT.txt gpu.log; cat gpu.log; else tmux has-session -t =cl1254gpu; tail -5 gpu.log; fi
