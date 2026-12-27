nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_02
tail -n 25 $R/service/ex/chain.*.log | cut -c1-900
cat $R/service/ex/s20261007.exit.json $R/service/ex/s20261007.time.json; ls -la --time-style=full-iso $R | grep s20261007 | cut -c20-140
ls $R/s20261007 2>/dev/null | wc -l; ls -t --time-style=full-iso -l $R/s20261007 2>/dev/null | head -4 | cut -c25-140
/usr/bin/python3 -I -B - <<'P'
import json,os
p='/tmp3/thsxw_wf/wf1206_walk_02/s20261007.controls.json'
if os.path.exists(p):
    d=json.load(open(p)); print('controls status',d['status'],'failure',d.get('failure'),'repeat',len(d['repeat']),'details',len(d['details']))
P
tmux ls; nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory,name --format=csv,noheader
nvidia-smi -q -i 0 | grep -A4 'FB Memory'; free -g | head -2; df -h /tmp3 | tail -1; uptime
date