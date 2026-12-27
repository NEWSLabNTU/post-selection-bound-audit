nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: is anything of rehearsal 02 still alive before rehearsal 03 starts
date -Is; tmux ls; pgrep -u "$(id -u)" -af "ndp07_rehearsal_02" | cut -c1-160; ls -d /home/thsxw/dense_checks118_20261214/ndp07_rehearsal_0*
