set -eu
date -Is
cd /home/thsxw/cl1207_s07
sha256sum test07.py compare.py
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead}'
tail -n 32 console.log | cut -c1-320
date -Is
