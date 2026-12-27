set -eu
date -Is
tmux -L WFTABLE1308a01 list-panes -t WF-TABLE-CL1308-a01 -F 'session=#{session_name} pid=#{pane_pid} pane=#{pane_id} dead=#{pane_dead} rc=[#{pane_dead_status}] signal=[#{pane_dead_signal}] time=[#{pane_dead_time}] remain=#{remain-on-exit}'
tmux -L WFTABLE1308a01 capture-pane -p -J -t WF-TABLE-CL1308-a01 | grep -iE 'pane is dead|exited with|exit status|returned|killed by|terminated by' || true
