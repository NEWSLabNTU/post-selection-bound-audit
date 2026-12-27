# Read-only probe (research 11, 2026-12-24 r07 prep): which thsxw processes run now, their cores and allowed sets,
# so the r07 core rule (never 0 1 3, never a core an MTR process is on) matches today's MTR processes.  Writes nothing.
set -u
date '+PROBE %F %T %z'
for p in $(pgrep -u thsxw -f python); do
  echo "P pid=$p ni=$(awk '{print $19}' /proc/$p/stat 2>/dev/null) core=$(awk '{print $39}' /proc/$p/stat 2>/dev/null) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null) etime=$(ps -o etime= -p $p) args=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-200)"
done
echo "MATCH $(pgrep -f 'mtr_womd|receive241|cl1341|cl829_mtr' | paste -sd' ')"
tmux ls 2>&1 | head
free -g | head -2
df -Pk /home | tail -1
date '+DATE %F %T %z'
