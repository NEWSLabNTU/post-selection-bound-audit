set -eu
date -Is
cd /home/thsxw/MT_CL1330_07
for n in receipt EXIT ../MT139-CL1311-07-a01.CL1330/{START,HOLD,SUPPLEMENT}; do
if test -f "$n" && test ! -L "$n";then sha256sum "$n";case "$n" in receipt|EXIT|*/HOLD) head -c 240 "$n";; esac;fi
done
if tmux has-session -t '=MT_CL1330_07' 2>/dev/null;then tmux list-panes -t '=MT_CL1330_07' -F '#{pane_pid} #{pane_dead}';fi
