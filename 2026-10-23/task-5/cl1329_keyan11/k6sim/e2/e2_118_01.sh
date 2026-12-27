# 118, own folder, synthetic only. Revised tree E (mainline ruling of 12-19, item 1): tree E with
# D3 withdrawn, that is k6r3/refit19.py taken back from tree A byte for byte. Builds treeE2 and
# its 300-window probe copy, then starts one tmux session k11_e2 that queues behind my running
# tree A sweep (runE2_01.sh, one CPU process at a time). Touches no other user's work, no GPU.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
test -e treeE2 && { echo "treeE2 exists already"; exit 3; }
test -e probeE2 && { echo "probeE2 exists already"; exit 3; }
for d in treeA treeE probeE probeA; do test -d $d || { echo "$d missing"; exit 4; }; done
echo "0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e  treeA/k6r3/refit19.py" | sha256sum -c || exit 5
cp -r treeE treeE2
cp treeA/k6r3/refit19.py treeE2/k6r3/refit19.py
echo "== treeE against treeE2"; diff -rq treeE treeE2
echo "== treeA against treeE2"; diff -rq treeA treeE2 | sed 's#cl436_womd_reader_implementation#cl436#g' | cut -c1-230
echo "sys.modules lines in treeE2 refit19.py: $(grep -c 'sys.modules' treeE2/k6r3/refit19.py)"
find treeE2 -name '__pycache__' | head -n 3
PY=/home/thsxw/cl820/venv/bin/python
$PY -I -B mkprobe.py treeE2 probeE2 300 54100 160
echo "mkprobe exit $?"
echo "== probeE against probeE2"; diff -rq probeE probeE2
echo "== probeA against probeE2 (refit19)"; cmp probeA/k6r3/refit19.py probeE2/k6r3/refit19.py && echo "refit19.py equal to probeA"
find treeE2 -name 'menu28.*' -exec sha256sum {} \;
sha256sum k6fault_01.py test_menuE2.py runE2_01.sh k6synth_01.py k6groups_03.py
tmux new-session -d -s k11_e2 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runE2_01.sh"
sleep 4
tmux ls 2>&1 | grep -E 'k11_e2|k11_eq3'
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01|k6fault_01' | cut -c1-140
grep -c '"event": "group"' runs/eq4_A_01.jsonl
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
date +%Y-%m-%dT%H:%M:%S%z
exit 0
