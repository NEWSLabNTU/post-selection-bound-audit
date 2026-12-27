set -eu
date -Is
nvidia-smi -i 0 --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
echo gpu_compute_begin
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
echo gpu_compute_end
ps -u "$(id -u)" -o pid=,ppid=,etimes=,stat=,comm= | grep -E 'python|tmux' || :
for w in /home/thsxw/cl1284_mtr06_gpu0 /home/thsxw/cl1286_mtr06_gpu0; do if test -f "$w/EXIT.txt" && test ! -L "$w/EXIT.txt"; then echo "$w"; cat "$w/EXIT.txt"; fi; done
date -Is
