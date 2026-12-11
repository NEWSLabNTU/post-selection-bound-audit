set -u
# Read-only status of the MTR WOMD seed-06 certificate middle segment on 133 (12-11). No writes, no launches, no signals.
date -Iseconds
D=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
echo TOP
ls -la --time-style=+%m-%d_%H:%M "$D" 2>&1 | head -40
find "$D" -maxdepth 4 -type d -name w -printf '%p ' 2>/dev/null -exec sh -c 'find "$1" -maxdepth 1 -name "*.npz" -printf . | wc -c' _ {} \;
for f in $(find "$D" -maxdepth 3 \( -name '*.log' -o -name '*.out' -o -name '*.txt' -o -name '*.jsonl' \) -size -2M 2>/dev/null | head -10); do
  echo "== $f $(stat -c '%s %y' "$f")"; grep -vE 'UserWarning|IntTensor' "$f" | tail -8 | cut -c1-300
done
echo PROCS
ps -u thsxw -o pid=,etime=,args= | grep -E 'segment\.py|run_middle|mtr_womd06' | grep -v grep | cut -c1-600
ls /mnt/p5plus/thsxw | grep -i mtr_womd
echo CL829_133M_END
