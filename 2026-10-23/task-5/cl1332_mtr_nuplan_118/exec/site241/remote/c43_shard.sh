nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
/usr/bin/python3 - <<'PY'
import json, zipfile, os
b = '/home/thsxw/cl829_mtr_scoring/site_20261225/chain/world/ledgers/apply_20261006/index/'
i = json.load(open(b + 'INDEX.json'))
r = i['windows'][5]
p = os.path.join(os.path.dirname(b.rstrip('/')), r['file'])
print(p, os.path.getsize(p), len(i['windows']))
for z in zipfile.ZipFile(p).infolist():
    print(z.filename, z.file_size, z.compress_type)
PY
tail -2 /home/thsxw/cl829_mtr_scoring/site_20261225/chain/chain.log
cat /home/thsxw/cl829_mtr_scoring/site_20261225/chain/world/runs/join_r1_good/events.jsonl | tail -5 | cut -c1-300
for p in $(pgrep -f join_mtr.py); do echo "$p $(ps -o etimes=,time= -p $p) $(awk '/^read_bytes/{printf "%.1f GB disk", $2/1e9}' /proc/$p/io) $(awk '/^rchar/{printf "%.1f GB all", $2/1e9}' /proc/$p/io)"; done
free -g | head -2
echo C43_END
