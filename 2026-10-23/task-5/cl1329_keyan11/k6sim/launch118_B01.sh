# Full-size synthetic timing of the slim K6 (tree B) on 118. One process, CPU, synthetic rows only.
# Interpreter: the one on 118 whose numpy and torch equal the 241 production process (read 23:36).
cd /home/thsxw/k11_k6sim
test ! -e runs/B_full_01.jsonl
echo "free bytes on /: $(df -B1 --output=avail / | tail -n 1)"
grep -E 'MemAvailable|MemTotal' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_k6B_01 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runB01.sh"
sleep 12
tmux list-panes -t k11_k6B_01 -F 'pane #{pane_pid} dead=#{pane_dead}'
pgrep -u "$(id -u)" -af 'k6synth_01.py treeB' || echo "no process"
head -c 900 runs/B_full_01.term
echo
date +%Y-%m-%dT%H:%M:%S%z
