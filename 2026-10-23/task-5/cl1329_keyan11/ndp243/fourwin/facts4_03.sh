# Research 11, read-only: cores, load, memory, card, done list of the four zero-amplitude ledgers, neighbour searches in the model source.
set -u
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is; nproc; cat /proc/loadavg; awk '/MemAvailable/{print "MEM_GIB",$2/1048576}' /proc/meminfo
nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader
ls $J; ls $J/done | sed 's/_s[0-9]*$//' | sort | uniq -c; head -c 300 $J/done/N2_20261006_s17; echo; ls $J/totals* 2>/dev/null | head; ls $J/*.json $J/*total* 2>/dev/null | head -20
$E/venv/bin/python -I -B - $J <<'PY'
import json, sys
s = json.load(open(sys.argv[1] + '/shards/SHARDS.json')); print('SHARDS', len(s['shards']), {k: (v if not isinstance(v, (list, dict)) else '...') for k, v in s['shards'][17].items()})
PY
echo "#### neighbour searches"; grep -rnE "radius_graph|radius\(|knn|max_num_neighbors|torch_cluster" $E/sources/ndpnet --include=*.py | cut -c1-260 | head -60
echo "#### settings of cudnn or determinism in the sources"; grep -rnE "cudnn|deterministic|CUBLAS" $E/sources/ndpnet $E/entry --include=*.py | cut -c1-200 | head
ls -la /mnt/disk1/thsxw/k11_ndp_fourwin_20261219 2>&1 | head -3
df -B1 --output=avail /mnt/disk1
