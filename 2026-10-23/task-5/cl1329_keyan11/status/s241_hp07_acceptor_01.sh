# Research 11, read-only. Who is actually waiting to accept HP07-a01 on 241.
# Lists tmux sessions, own-account interpreter processes and the two installed
# acceptance folders by name. Opens no study file, writes nothing, signals nothing.
set -u
date -Is
hostname
echo '== tmux sessions'
tmux ls 2>&1 | head -40
echo '== tmux panes'
tmux list-panes -a -F '#{session_name} #{pane_id} pid=#{pane_pid} cmd=#{pane_current_command} dead=#{pane_dead}' 2>&1 | head -60
echo '== own-account interpreters and shells, oldest first'
ps -u "$(id -un)" -o pid,ppid,stat,etimes,rss,tty,args --sort=start_time | grep -E 'python|tmux' | grep -v 'grep -E' | cut -c1-200 | head -80
echo '== installed folders'
ls -d /home/thsxw/KEYAN10_* 2>&1 | head -40
for d in /home/thsxw/KEYAN10_CL1324_coord_hp_33b11c2d7ee13271 /home/thsxw/KEYAN10_CL1327_HP_9713d3dd26d2b7c9; do
  echo "-- $d"
  ls -la --time-style=full-iso "$d" 2>&1 | head -30
done
date -Is
