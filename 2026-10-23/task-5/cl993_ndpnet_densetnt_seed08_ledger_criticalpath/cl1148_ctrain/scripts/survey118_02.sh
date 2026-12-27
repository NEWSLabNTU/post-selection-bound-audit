nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: training code of both models (names, sizes, digests), schema of one pack and one store, types and shapes of one
# training record of each (no values of futures printed). Writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202; C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202; P=/mnt/renegade/ndpnet_densetnt_dense_packs_20261202; N=/home/thsxw/ndpnet_womd_prep_20261202; S=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
date -Is; cat "$C/final/selection.json"; echo
echo "== code files, libraries left out"
find "$D" "$N" -type f \( -name '*.py' -o -name '*.sh' -o -name '*.pb' -o -name '*.yaml' -o -name '*.pyx' \) -not -path '*/deps/*' -not -path '*/site-packages/*' -not -path '*/graph_deps/*' -printf '%s %p\n' | sort -k2
echo "== store dir"; ls -la "$S/.." ; ls "$S" | grep -v training- | head
nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import sqlite3, io, zlib, json, pickle
for f in ('/mnt/renegade/ndpnet_densetnt_dense_packs_20261202/training-00008.sqlite', '/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store/training-00008.sqlite'):
    db = sqlite3.connect('file:' + f + '?mode=ro&immutable=1', uri=True); print(f)
    for n, q in db.execute("SELECT name, sql FROM sqlite_master"):
        print(' ', n, q)
        if q and q.startswith('CREATE TABLE'):
            print('   rows', db.execute(f'SELECT COUNT(*) FROM "{n}"').fetchone()[0])
            r = db.execute(f'SELECT * FROM "{n}" LIMIT 1').fetchone(); print('   first', [x if isinstance(x, (int, float)) else (x[:400] if isinstance(x, str) else f'bytes {len(x)} head {x[:8].hex()}') for x in r])
PY
date -Is
