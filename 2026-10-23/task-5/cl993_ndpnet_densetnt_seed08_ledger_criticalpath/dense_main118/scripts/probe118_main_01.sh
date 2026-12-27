nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only on 118: finished runs that hold main rows of entry r4, with their seed, model and windows
date -Is
for d in /home/thsxw/cl1147_118_abd/runs/*/ /home/thsxw/dense_x118_20261211/run/ ; do [ -e "$d/main_0.sqlite" ] && { echo "$d $(stat -c %s "$d/main_0.sqlite") windows $(grep -c window_setup "$d/timing.jsonl")"; /usr/bin/python3 - "$d/main_0.sqlite" <<'PY'
import sqlite3, sys, json
d = dict(sqlite3.connect(f'file:{sys.argv[1]}?mode=ro', uri=True).execute('SELECT key,value FROM metadata')); print('   ', {k: d.get(k, '')[:20] for k in ('model', 'seed', 'n0_sha256', 'product', 'checkpoint_sha256', 'amplitude', 'predictor')})
PY
}; done
wc -l /home/thsxw/dense_n1zero118_20261213/shards/cpu_two.txt; ls /home/thsxw/cl1147_118_abd/lists; grep -h "DRY\|dry" /home/thsxw/dense_n1zero118_20261213/job.log | head -5 | cut -c1-300
