# 118, own folder, synthetic only: full-size timing of tree B (the CL1327 slim overlay with the
# CL1328 NumPy distance, both unchanged), alone, under a new log name. The first attempt
# (B_full_01) was stopped by me after 768 s so that tree C could be timed alone.
cd /home/thsxw/k11_k6sim
test ! -e runs/B_full_02.jsonl
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
echo "free bytes on /: $(df -B1 --output=avail / | tail -n 1)"
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_k6B_02 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runB02.sh"
sleep 12
tmux list-panes -t k11_k6B_02 -F 'pane #{pane_pid} dead=#{pane_dead}'
pgrep -u "$(id -u)" -af 'k6synth_01.py treeB' || echo "no process"
head -c 400 runs/B_full_02.term
echo
date +%Y-%m-%dT%H:%M:%S%z
