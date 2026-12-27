nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read-only: windows present in the 12-11 N1 zero rows
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'P'
import sqlite3
db = sqlite3.connect('file:/home/thsxw/dense_x118_20261211/run/N1_0.sqlite?mode=ro', uri=True)
for (w,) in db.execute('SELECT DISTINCT window_id FROM rows'):
    print('WINDOW', w)
P
