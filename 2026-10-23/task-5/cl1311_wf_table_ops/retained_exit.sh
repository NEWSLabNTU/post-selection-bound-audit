set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
date -Is
state=$(tmux -L WFTABLE1308a01 display-message -p -t WF-TABLE-CL1308-a01 '#{session_name} #{pane_pid} dead=#{pane_dead} status=#{pane_dead_status}')
echo "$state"
tmux -L WFTABLE1308a01 list-panes -t WF-TABLE-CL1308-a01 -F 'pid=#{pane_pid} dead=#{pane_dead} rc=#{pane_dead_status} signal=#{pane_dead_signal} at=#{pane_dead_time}'
tmux -L WFTABLE1308a01 capture-pane -p -S - -t WF-TABLE-CL1308-a01 | grep '^Pane is dead' || true
case "$state" in
  *"dead=1"*) tmux -L WFTABLE1308a01 capture-pane -p -S - -t WF-TABLE-CL1308-a01 | grep -E '^\{"run":"WF-TABLE-CL1308-a01",' || true ;;
esac
if [[ "$state" == "WF-TABLE-CL1308-a01 157348 dead=1 status="* ]]; then
 tmux -L WFTABLE1308a01 capture-pane -p -S - -t WF-TABLE-CL1308-a01 | grep -Fq '"rc":0,"complete_sha256":"429fb0665a293cb740cd983bb6bfe06670105361d4ab4ef9c02968e465907844"'
 cd /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_control_a01
 test "$(pwd -P)" = /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_control_a01
 for n in start.json pid.json claim.json runtime.json close.json raw.json complete.json; do
  test ! -L "$n"
  test "$(stat -c '%U %a %h' "$n")" = "thsxw 600 1"
  printf '%s ' "$n"
  base64 -w0 "$n"
  printf '\n'
 done
fi
