# CL286 s23: read-only listing of the WOMD seed-20261008 v2 runtime dir and its epoch records. Changes nothing.
D=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
date -Ins
find $D/runtime $D/control $D/job -maxdepth 3 -printf '%TY-%Tm-%Td %TH:%TM %10s %y %p -> %l\n' 2>/dev/null | sort | tail -n 80 | cut -c1-260
echo "=== stderr full (no tqdm)"; tr '\r' '\n' < $D/logs/womd-s20261008-v2.stderr | grep -av weights_only | cut -c1-260
echo "=== stderr weights_only count"; grep -c weights_only $D/logs/womd-s20261008-v2.stderr
cat $D/launch.json; echo
python3 -c "import json;c=json.load(open('$D/configs/womd-s20261008-v2.json'));print(list(c)[:80])" 2>&1 | cut -c1-1500
echo === end
