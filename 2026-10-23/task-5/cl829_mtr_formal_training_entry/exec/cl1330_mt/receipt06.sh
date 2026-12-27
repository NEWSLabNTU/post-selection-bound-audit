set -eu
date -Is
cd /home/thsxw/MT_CL1330_06
test "$(pwd -P)" = /home/thsxw/MT_CL1330_06
for f in receipt errors EXIT ../cl1286_mtr06_gpu0.CL1330/START ../cl1286_mtr06_gpu0.CL1330/HOLD ../cl1286_mtr06_gpu0.CL1330/CAUSE;do
if test -f "$f" && test ! -L "$f";then stat -c '%n %s %y' "$f"; case "$f" in errors) ;; *) sha256sum "$f";; esac;case "$f" in receipt|EXIT|*/HOLD) head -c 250 "$f";;esac;else echo "$f absent";fi
done
if tmux has-session -t '=MT_CL1330_06' 2>/dev/null;then tmux list-panes -t '=MT_CL1330_06' -F '#{pane_pid} #{pane_dead}';fi
date -Is
