set -u
umask 077
# CL999F f_02 status of attempt a1 (read only)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
pgrep -f "apply_heldout_r3.py" -a | head -4 || echo "no apply_heldout_r3.py process"
if test -f "/home/thsxw/cl999_ho7b_decision/run_a1.exit"; then echo "exit file present, mtime $(stat -c %y "/home/thsxw/cl999_ho7b_decision/run_a1.exit")"; else echo "exit file absent"; fi
for f in seal_manifest.json PUBLIC.json apply_error.txt; do if test -e "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/$f"; then echo "$f: present"; else echo "$f: absent"; fi; done
