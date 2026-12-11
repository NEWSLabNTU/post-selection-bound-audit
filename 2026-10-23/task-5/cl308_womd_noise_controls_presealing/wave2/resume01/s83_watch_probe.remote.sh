nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# Note 02 r2, A.1 / A.3: raw behaviour on 241 of the external commands the local watcher relies on.  Read-only, judges nothing.
T=/home/thsxw/cl131/cl308_womd_noise_w1; A=$T/ctl/w2_launcher/armed
echo "NOW $(date -Ins)"
echo "BASH $BASH_VERSION"
pgrep --version
echo "REAL_PATTERN [$(pgrep -u thsxw -f 'w2_launcher/cl308_w2_launcher.py real' | tr '\n' ' ')]"
echo "ABSENT_PATTERN [$(pgrep -u thsxw -f 'w2_launcher/cl308_w2_launcher.py no_such_mode' | tr '\n' ' ')]"
for p in $(pgrep -u thsxw -f 'w2_launcher/cl308_w2_launcher.py real'); do ps -o pid,ppid,etimes,stat,args -p "$p" --no-headers; done
echo "THIS_SHELL $(tr '\0' ' ' < /proc/$$/cmdline)"
echo "CHECKS_MTIME $(stat -c %Y "$A/CHECKS.jsonl") NOW_S $(date +%s)"
echo "=== end"
