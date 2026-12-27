# 118, own folder, synthetic only: full-size timing of tree A, the CL1327 slim overlay with
# every core file of the dev35 member table unchanged. It is the tree the real entry admits
# (newnum/CORE_GATE_CHECK_01.txt). One process, one thread. Two of my small probe sweeps
# (300 windows, one thread each) are still running beside it; the log records the load.
cd /home/thsxw/k11_k6sim
test ! -e runs/A_full_01.jsonl || { echo "log exists"; exit 2; }
test -d treeA || { echo "no treeA"; exit 2; }
(cd treeA && cut -f1 ../treeA.manifest.tsv | sha256sum -c --quiet) && echo "treeA verified $(wc -l < treeA.manifest.tsv) files"
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
pgrep -u "$(id -u)" -af 'k6groups_0' | cut -c1-110
echo "free bytes on /home: $(df -B1 --output=avail /home | tail -n 1)"
grep -E 'MemAvailable' /proc/meminfo
nproc
cat /proc/loadavg
chmod u+x runA01.sh
tmux new-session -d -s k11_k6A_01 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runA01.sh"
sleep 12
tmux list-panes -t k11_k6A_01 -F 'pane #{pane_pid} dead=#{pane_dead}'
pgrep -u "$(id -u)" -af 'k6synth_01.py treeA' || echo "no process"
head -c 400 runs/A_full_01.term
echo
date +%Y-%m-%dT%H:%M:%S%z
