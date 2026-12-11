"""Bytes per row of the N0 SQLite layout under page sizes 4096 (default) and 65536, synthetic rows of the real sizes.

rows: key ~'N1b:1234', top int, xy30 2880 B, scores 48 B. landed: objects 31 x 8 B, dxy 31 x 21 x 2 x 4 B (N1b),
or 1 object (N1). Random bytes (incompressible, as float data). Writes only under the given scratch dir.
"""
import os, sqlite3, sys
from pathlib import Path
scratch = Path(sys.argv[1]); scratch.mkdir(parents=True, exist_ok=False)
N = 20000
for page in (4096, 65536):
    for case, m in (('main', 0), ('N1', 1), ('N1b', 31)):
        p = scratch / f'{case}_{page}.sqlite'
        db = sqlite3.connect(p)
        db.execute(f'PRAGMA page_size={page}')
        db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        db.execute('CREATE TABLE landed (window_id TEXT,key TEXT,objects BLOB,dxy BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        for i in range(N):
            w, k = f'{i // 500:016x}', f'N1b:{i}'
            db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w, k, 3, os.urandom(2880), os.urandom(48)))
            if m:
                db.execute('INSERT INTO landed VALUES (?,?,?,?)', (w, k, os.urandom(8 * m), os.urandom(m * 21 * 2 * 4)))
            if i % 500 == 499:
                db.commit()
        db.commit()
        got = db.execute('PRAGMA page_size').fetchone()[0]
        db.close()
        print(f'page {page} (set {got}) case {case} bytes_per_row {p.stat().st_size / N:.1f}')
