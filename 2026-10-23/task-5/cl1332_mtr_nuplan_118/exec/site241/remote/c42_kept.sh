nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
echo "--- December runs of the same self-test"
ls /home/thsxw/cl829_mtr_apply /home/thsxw/cl829_mtr_apply/run_04
grep -rn "kept position 0" /home/thsxw/cl829_mtr_apply/run_0*/*.log /home/thsxw/cl829_mtr_apply/run_0*/*.txt 2>/dev/null | cut -c1-400 | tail
echo "--- world: formal ledgers"
/usr/bin/python3 - <<'PY'
import json
w = json.load(open('/home/thsxw/cl829_mtr_scoring/site_20261225/chain/world/standins.json'))
for s, r in w['formal'].items():
    print(s, r['index_dir'])
print(sorted(w['cases']))
PY
ls $W/chain/world $W/chain/world/runs; ls $W/chain/world/runs/*/ | head -60
tail -3 $W/chain/chain.log
ls /home/thsxw/cl829_mtr_scoring/ledgers_20261225
echo C42_END
