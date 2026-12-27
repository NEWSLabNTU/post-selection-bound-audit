set -eu
date -Is
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
for f in p06.receipt p06.errors p06.exit 20261006_predict/START.json 20261006_predict/EXIT.json 20261006_predict/HOLD.json 20261006_predict/CLOSED.json 20261006_predict/RUNTIME.json; do
 if test -f "$f" && test ! -L "$f";then
 stat -c '%n %s %y' "$f"
 case "$f" in p06.errors) ;; *) sha256sum "$f";;esac
 case "$f" in p06.receipt|p06.exit|*/EXIT.json|*/HOLD.json|*/CLOSED.json) head -c 500 "$f";;esac
 else echo "$f absent";fi
done
if tmux has-session -t '=MT_CL1308_a02_p06' 2>/dev/null;then tmux list-panes -t '=MT_CL1308_a02_p06' -F '#{pane_pid} #{pane_dead}';fi
date -Is
