"""CL1017-06: rebuild the 06 main-ledger rows of the 95 first-hour windows on 118 from the stream fetched read-only on 133.

Usage: python -B build_ref.py <rows .gz> <windows file> <expected stream sha256> <expected rows> <out .sqlite (new)>
The stream (written by fetch133_rows.sh on 133): per window in file order, per action in ORDER BY action, one record
struct('<III', len(header), len(xy60), len(scores)) + header + xy60 + scores, header = JSON list of the other 11 columns
(model, seed, checkpoint_sha256, window_id, sdc_id, anchor, action, consumed_ids, outgoing, incoming, top_index).
The table has the schema of predict_ledger_133.py line 61. After the insert the rows are read back from the new file in
the same order and re-encoded; the digest of that re-encoding must equal the expected digest, and so must the digest of
the stream itself. Prints REF_BUILD PASS or FAIL. Reads no labels; writes only the new .sqlite.
"""
import gzip, hashlib, json, sqlite3, struct, sys
from pathlib import Path

gz, windows, want_sha, want_rows, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], int(sys.argv[4]), Path(sys.argv[5])
assert not out.exists(), f'{out} exists'
COLS = 'model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores'
wins = [w.strip() for w in windows.read_text().splitlines() if w.strip()]
db = sqlite3.connect(out)
db.execute('CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,'
           'anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,'
           'scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
h, n = hashlib.sha256(), 0
with gzip.open(gz, 'rb') as f:
    while True:
        lens = f.read(12)
        if not lens:
            break
        a, b, c = struct.unpack('<III', lens)
        head, xy, sc = f.read(a), f.read(b), f.read(c)
        assert len(head) == a and len(xy) == b and len(sc) == c, 'truncated record'
        h.update(lens + head + xy + sc)
        db.execute(f'INSERT INTO predictions ({COLS}) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)', json.loads(head) + [xy, sc])
        n += 1
db.commit()
stream_sha = h.hexdigest()
h2, n2, per = hashlib.sha256(), 0, {}
for w in wins:
    k = 0
    for row in db.execute(f'SELECT {COLS} FROM predictions WHERE window_id=? ORDER BY action', (w,)):
        head = json.dumps(list(row[:11])).encode()
        h2.update(struct.pack('<III', len(head), len(row[11]), len(row[12])) + head + row[11] + row[12])
        n2 += 1; k += 1
    per[w] = k
other = db.execute(f'SELECT COUNT(*) FROM predictions WHERE window_id NOT IN ({",".join("?" * len(wins))})', wins).fetchone()[0]
ckpts = [r[0] for r in db.execute('SELECT DISTINCT checkpoint_sha256 FROM predictions')]
db.close()
ok = stream_sha == want_sha == h2.hexdigest() and n == n2 == want_rows and other == 0 and min(per.values()) > 0
print(f'ROWS stream {n} readback {n2} expected {want_rows} windows {len(per)} zero_row_windows {sum(v == 0 for v in per.values())} '
      f'other_windows_rows {other}')
print(f'SHA256 stream {stream_sha} readback {h2.hexdigest()} expected {want_sha}')
print(f'CHECKPOINTS {ckpts}')
print(f'REF_SQLITE_SHA256 {hashlib.sha256(out.read_bytes()).hexdigest()} bytes {out.stat().st_size}')
print('REF_BUILD', 'PASS' if ok else 'FAIL', flush=True)
sys.exit(0 if ok else 1)
