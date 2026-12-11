date -Iseconds
D=@@DDIR@@
for p in $(pgrep -u thsxw -f "train_entry.py.*$D|entry_launcher.py.*$D"); do echo "TERM entry $p"; kill -TERM "$p"; done
sleep 45
for p in $(pgrep -u thsxw -f "job_formal_local.py $D"); do echo "TERM job $p"; kill -TERM "$p"; done
sleep 5; ps -o pid,cmd -u thsxw | grep -F "$D" | grep -v grep | cut -c1-140; echo "left=$(pgrep -u thsxw -f "$D" | wc -l)"
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
