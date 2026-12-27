# Stop my own tree B timing process (started 23:39:01, PID 825568) so that tree C is timed alone,
# then start the full-size tree C timing. Tree B is rerun afterwards under a new log name.
cd /home/thsxw/k11_k6sim
test ! -e runs/C_full_01.jsonl
P=825568
if test "$(ps -o user= -p $P | tr -d ' ')" = "$(id -un)" && ps -o args= -p $P | grep -q 'k6synth_01.py treeB runs/B_full_01.jsonl'; then
  ps -o etimes=,rss= -p $P
  kill $P
  sleep 3
  ps -p $P >/dev/null && echo "still present" || echo "tree B process $P stopped"
else
  echo "tree B process not found as expected"; exit 3
fi
tail -n 1 runs/B_full_01.term | cut -c1-200
echo "free bytes on /: $(df -B1 --output=avail / | tail -n 1)"
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_k6C_01 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runC01.sh"
sleep 12
tmux list-panes -t k11_k6C_01 -F 'pane #{pane_pid} dead=#{pane_dead}'
pgrep -u "$(id -u)" -af 'k6synth_01.py treeC' || echo "no process"
head -c 700 runs/C_full_01.term
echo
date +%Y-%m-%dT%H:%M:%S%z
