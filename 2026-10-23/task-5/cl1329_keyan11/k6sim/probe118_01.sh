# Harness debugging on a small synthetic world (300 windows). Not a timing for the report.
set -o pipefail
cd /home/thsxw/k11_k6sim
/usr/bin/python3 -I -B mkprobe.py treeB probeB 300 54100 160
/usr/bin/python3 -I -B k6synth_01.py probeB runs/probeB_01.jsonl 300 160 1280 2100 46 2>&1 | cut -c1-1500 | tail -n 70
