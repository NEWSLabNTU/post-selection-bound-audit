nvidia-smi >&2
# CL1076 step 5, read-only on 133: the S0 rows of one finished main ledger, gzip on stdout; nothing written, no card used.
# The seed and ledger folder are the two assignments below (one copy of this script per seed). Windows are enumerated from
# the ledger's own primary key (next window_id greater than the last), so an extra or a missing window shows up.
set -eu
SEED=20261006
L=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006/predictions.sqlite
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
echo "NOW $(date -Is) HOST $(hostname) SEED $SEED" >&2
ls -l --time-style=full-iso "$(dirname "$L")" >&2
CUDA_VISIBLE_DEVICES= nice -n 19 "$W/venv/bin/python" -B - "$L" <<'PY'
import gzip, hashlib, json, sqlite3, struct, sys
db = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro&immutable=1', uri=True)
print('METADATA', json.dumps(dict(db.execute('SELECT key, value FROM metadata'))), file=sys.stderr)
cols = 'model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores'
h, n, per, last = hashlib.sha256(), 0, {}, ''
out = gzip.GzipFile(fileobj=sys.stdout.buffer, mode='wb', compresslevel=1, mtime=0)
while True:
    nxt = db.execute('SELECT window_id FROM predictions WHERE window_id>? ORDER BY window_id LIMIT 1', (last,)).fetchone()
    if nxt is None:
        break
    last = nxt[0]; k = 0
    for row in db.execute(f"SELECT {cols} FROM predictions WHERE window_id=? AND action='S0'", (last,)):
        head = json.dumps(list(row[:11])).encode()
        rec = struct.pack('<III', len(head), len(row[11]), len(row[12])) + head + row[11] + row[12]
        out.write(rec); h.update(rec); n += 1; k += 1
    per[last] = k
out.close(); sys.stdout.buffer.flush()
print('ROWS', n, 'STREAM_SHA256', h.hexdigest(), 'WINDOWS', len(per), 'ZERO_ROW_WINDOWS', sum(v == 0 for v in per.values()), file=sys.stderr, flush=True)
PY
echo "END $(date -Is)" >&2
