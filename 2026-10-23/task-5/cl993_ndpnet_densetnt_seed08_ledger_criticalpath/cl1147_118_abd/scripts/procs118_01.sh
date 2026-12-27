nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147, read-only: which processes the waiter's condition 2 matches, and what the tmux server's command line is.
Z=/home/thsxw/dense_n1zero118_20261213
date -Is
echo "== matched by the waiter"; pgrep -u "$(id -u)" -af "$Z" | cut -c1-260
echo "== tmux processes of this account"; ps -u "$(id -u)" -o pid,ppid,lstart,args | grep "[t]mux" | cut -c1-300
echo "== sessions"; tmux ls
echo "== sockets"; ls -l /tmp/tmux-$(id -u)/ 2>/dev/null
