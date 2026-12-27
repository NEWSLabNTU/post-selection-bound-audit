"""CL1180 section 3 item 2: the S0 rows (all 60 frames) of one formal NDPNet ledger of 243 as one small file, read once. CPU, the ledger is opened read-only, no labels.
Usage: python -B extract_s0.py <seed> <formal ledger folder> <receipt sha256> <windows.jsonl> <expected weight sha256> <out folder>
Writes formal_s0_<seed>.npz (windows <U16, top i1, xy <f8 [n,6,60,2], scores <f8 [n,6]; original bytes) and formal_s0_<seed>.json, both new. Exit 0 written; 2 the source is not the one named."""
import hashlib, json, sqlite3, sys, time
from pathlib import Path
import numpy as np

seed, formal, rsha, table, weight, out = int(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]), sys.argv[5], Path(sys.argv[6]); t0 = time.time()
db, receipt = formal / 'predictions.sqlite', (formal / 'receipt.json').read_bytes(); st = db.stat(); raw = table.read_bytes(); wins = [json.loads(x)['window_id'] for x in raw.decode().splitlines()]
con = sqlite3.connect(f'file:{db.as_posix()}?mode=ro', uri=True); m = {k: json.loads(v) for k, v in con.execute('SELECT key, value FROM metadata')}
want = dict(model='ndpnet', seed=seed, checkpoint_sha256=weight, action_table_sha256=hashlib.sha256(raw).hexdigest(), rehearsal=False); bad = [f'{k} {m.get(k)!r}' for k, v in want.items() if m.get(k) != v]
if hashlib.sha256(receipt).hexdigest() != rsha or bad or len(set(wins)) != 5858: print('EXTRACT_REFUSED', seed, hashlib.sha256(receipt).hexdigest(), bad, len(set(wins))); sys.exit(2)
top, xy, sc = np.empty(5858, 'i1'), np.empty((5858, 6, 60, 2), '<f8'), np.empty((5858, 6), '<f8')
for i, w in enumerate(wins):
    r = con.execute("SELECT top_index, xy60, scores FROM predictions WHERE window_id=? AND action='S0'", (w,)).fetchall(); assert len(r) == 1 and len(r[0][1]) == 5760 and len(r[0][2]) == 48, w
    top[i] = r[0][0]; xy[i] = np.frombuffer(r[0][1], '<f8').reshape(6, 60, 2); sc[i] = np.frombuffer(r[0][2], '<f8')
assert np.isfinite(xy).all() and np.isfinite(sc).all() and (sc.argmax(1) == top).all(); now = db.stat(); assert (st.st_size, st.st_mtime_ns) == (now.st_size, now.st_mtime_ns)
f = out / f'formal_s0_{seed}.npz'
with f.open('xb') as g: np.savez(g, windows=np.array(wins), top=top, xy=xy, scores=sc)
doc = dict(seed=seed, weight=weight, source=str(db), source_bytes=st.st_size, source_mtime_ns=st.st_mtime_ns, receipt_sha256=rsha, ledger_sha256_in_receipt=json.loads(receipt).get('prediction_sha256'), adapter=m.get('adapter_sha256'), windows=len(wins), npz_sha256=hashlib.sha256(f.read_bytes()).hexdigest(), seconds=round(time.time() - t0, 1))
(out / f'formal_s0_{seed}.json').open('x').write(json.dumps(doc, indent=1)); print('EXTRACTED', json.dumps(doc), flush=True)
