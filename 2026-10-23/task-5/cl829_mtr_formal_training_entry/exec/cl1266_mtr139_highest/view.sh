set -eu
cd /home/thsxw/cl1266_mtr139_highest
date -Is
if test -f EXIT.txt; then cat EXIT.txt; sha256sum gpu.log; cat gpu.log; else tmux has-session -t =cl1266hi; tail -4 gpu.log; fi
