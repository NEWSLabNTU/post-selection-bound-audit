nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_02
sed -n '140,230p' $R/code/control04.py
grep -n "def batch_for" -A 22 $R/code/prechecks_r2.py
/usr/bin/python3 -I -B - <<'E'
import json
d=json.load(open('/tmp3/thsxw_wf/wf1206_walk_02/B10_ORDERS.json'))
print('jobs',len(d['jobs']),'orders',sum(len(j[2]) for j in d['jobs']))
E
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
a=$(awk '{print $14+$15}' /proc/$q/stat); sleep 5; b=$(awk '{print $14+$15}' /proc/$q/stat); echo "cpu cores used $(( (b-a)/5 ))%"