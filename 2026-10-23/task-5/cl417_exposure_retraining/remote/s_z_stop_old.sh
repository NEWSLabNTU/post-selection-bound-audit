date -Iseconds
H=/home/thsxw/cl417_exposure; D=$H/mx/code
own() { [ "$(stat -c %U /proc/$1 2>/dev/null)" = thsxw ]; }
echo "=== 1 watcher v2"
for p in $(pgrep -u thsxw -f "watch_241_v2.py"); do if own $p; then echo "TERM watcher $p"; kill -TERM "$p"; fi; done
sleep 3; echo "watchers_left=$(pgrep -u thsxw -f watch_241 | wc -l)"
echo "=== 2 old M_X (cl417-mx-s20261007-v1)"
SL=$(find $H/mx/runtime -name step_log_rank0.jsonl | head -1)
echo "steps_before_stop=$(wc -l < $SL)"; tail -1 $SL | cut -c1-120; echo
for p in $(pgrep -u thsxw -f "train_entry.py.*$D|entry_launcher.py.*$D"); do if own $p; then echo "TERM entry $p"; kill -TERM "$p"; fi; done
sleep 60
for p in $(pgrep -u thsxw -f "job_formal_local.py $D"); do if own $p; then echo "TERM job $p"; kill -TERM "$p"; fi; done
sleep 15
echo "old_mx_processes_left=$(pgrep -u thsxw -f "$D" | wc -l)"
echo "steps_final=$(wc -l < $SL)"; date -Iseconds
ls $D/job/; head -c 600 $D/job/terminal.json 2>/dev/null; echo
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
