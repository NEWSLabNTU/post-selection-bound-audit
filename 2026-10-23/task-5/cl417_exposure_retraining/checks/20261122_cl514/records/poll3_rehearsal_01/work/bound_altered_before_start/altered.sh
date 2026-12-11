# CL417 M_X poll while watcher v3 is paused. Read-only: creates, changes and signals nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
export LC_ALL=C
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
echo "time=$(date -Iseconds)"
now=$(date +%s)
if grep -qa "job_formal_local" /proc/3011940/cmdline 2>/dev/null; then echo job=alive; else echo job=gone; fi
if grep -qa "mx_r2/code/train_entry" /proc/3012027/cmdline 2>/dev/null; then echo entry=alive; else echo entry=gone; fi
if [ -e $X/code/job/terminal.json ]; then echo terminal=present; else echo terminal=absent; fi
SL=$(find $X/runtime -name step_log_rank0.jsonl | head -n 1)
echo "steps=$(wc -l < "$SL")"
a=$(( now - $(stat -c %Y "$SL") ))
if [ "$a" -gt 1800 ]; then echo "steps_stale=yes"; else echo "steps_stale=no"; fi
echo "step_log_age_s=$a"
echo "watchers=$(pgrep -u thsxw -f 'watch_241' | wc -l)"
if [ -e $H/my_r2/code ]; then echo my_deployed=yes; else echo my_deployed=no; fi
f=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
if [ "$f" -lt 50000000000 ]; then echo evo_low=yes; else echo evo_low=no; fi
echo "evo_free=$f"
echo probe_end
x