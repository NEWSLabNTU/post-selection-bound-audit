set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
date -Is
state=$(tmux -L WFTABLE1308a01 display-message -p -t WF-TABLE-CL1308-a01 '#{session_name} #{pane_pid} dead=#{pane_dead} status=#{pane_dead_status}')
echo "$state"
case "$state" in
  *"dead=1"*) tmux -L WFTABLE1308a01 capture-pane -p -S - -t WF-TABLE-CL1308-a01 | grep -E '^\{"run":"WF-TABLE-CL1308-a01",' || true ;;
esac
if [[ "$state" == *"dead=1 status=0" ]]; then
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
