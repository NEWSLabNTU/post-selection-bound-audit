nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# the case that must pass: an S0 file made of b_0's own S0 rows; then the same file with one bit changed in one row. CPU; writes only under cl1148_ctrain/tmp_diag
set -u; export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
O=/home/thsxw/cl1148_ctrain/tmp_diag/checker_walk_02; mkdir $O || exit 1; C=/home/thsxw/cl1148_ctrain/tmp_diag/checker_walk_01/check_main.py; sha256sum $C
PY=/home/thsxw/cl820/cl823/venv/bin/python; B=/home/thsxw/cl1147_118_abd; T=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl
E=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461; W=acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b
cat > $O/make_s0.py <<'PY'
import sqlite3, sys
B, O = sys.argv[1:3]; m = sqlite3.connect(f'file:{B}/runs/b_0/main_0.sqlite?mode=ro', uri=True); s = sqlite3.connect(f'file:{B}/runs/a_20261006_p1/S0_0.sqlite?mode=ro', uri=True)
rows = m.execute("SELECT window_id,key,top_index,xy30,scores FROM rows WHERE key='S0' ORDER BY window_id").fetchall()
for name, change in (('same', 0), ('bit', 1)):
    d = sqlite3.connect(f'{O}/s0_{name}.sqlite'); d.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); d.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    d.executemany('INSERT INTO metadata VALUES (?,?)', s.execute('SELECT key,value FROM metadata').fetchall()); r = [list(x) for x in rows]
    if change: b = bytearray(r[5][3]); b[100] ^= 1; r[5][3] = bytes(b)
    d.executemany('INSERT INTO rows VALUES (?,?,?,?,?)', r); d.commit(); d.close()
PY
$PY -B $O/make_s0.py $B $O
for n in same bit; do $PY -B $C ndpnet 20261006 $B/runs/b_0 $B/lists/b_0.txt $O/s0_$n.sqlite $T $E $W $O/$n.json > $O/$n.txt 2>&1; echo "CASE $n exit $? $(tail -1 $O/$n.txt | cut -c1-260)"; done; date -Is
