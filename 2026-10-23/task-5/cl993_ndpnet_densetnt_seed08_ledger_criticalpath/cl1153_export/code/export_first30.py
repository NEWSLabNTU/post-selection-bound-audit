"""CL1153: one DenseTNT ledger -> one headerless file with the first 30 frames of every mode. CPU, no labels, source opened read-only.

Usage: python -B export_first30.py <config.json> <seed> <output folder> [number of windows, trial only]
Row, 2,933 bytes, no padding: running action number u4 little endian from 0 over the whole ledger | top_index u1 | for modes 0..5 the
first 480 bytes of that mode's 960 (30 frames x 2 x f8, original bytes) | the six scores, 48 original bytes (native log scores:
not normalised, no exponential, only finiteness and the first maximum are checked).
Row order: windows in the order of windows.jsonl, actions in the order of the bound generator shared_actions.actions.
Nothing is written unless the source's size, whole-file digest and receipt digest equal the config (the values delivered in CL1118).
Writes, all new: densetnt_<seed>_first30.bin, _windows.jsonl (per window: start number, rows, key digest, byte digest),
_manifest.json, _source_receipt.json. The .bin is written as .part and renamed when complete."""
import datetime, hashlib, json, os, shutil, sqlite3, struct, sys
from pathlib import Path
import numpy as np

cfg_path, seed, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); limit = int(sys.argv[4]) if len(sys.argv) > 4 else None
cfg = json.loads(cfg_path.read_text()); src = cfg['ledgers'][seed]; db, receipt = Path(src['path']), Path(src['path']).parent / 'receipt.json'
now = lambda: datetime.datetime.now().astimezone().isoformat(timespec='seconds')
KEYS = ('key of a row = UTF-8 JSON array without spaces [window_id, sdc_id, anchor, action, [consumed ids in ledger order], outgoing, incoming] '
        'plus one line feed; key_sha256 of a window = SHA-256 of its keys in row order')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def listing(d):
    return sorted([p.name, p.stat().st_size, p.stat().st_mtime_ns] for p in Path(d).iterdir())


def stop(text):
    print('EXPORT_REFUSED', seed, text, flush=True); sys.exit(3)


start, before = now(), listing(db.parent)
if db.stat().st_size != src['bytes']: stop(f'source bytes {db.stat().st_size} expected {src["bytes"]}')
if sha(receipt) != src['receipt_sha256']: stop('receipt digest differs')
for k in ('windows', 'actions_code'):
    if sha(cfg[k]['path']) != cfg[k]['sha256']: stop(f'{k} digest differs')
source_sha = sha(db)
if source_sha != src['sha256']: stop(f'source digest {source_sha} expected {src["sha256"]}')
if json.loads(receipt.read_text())['prediction_sha256'] != source_sha: stop('the receipt names another digest')
print('SOURCE_OK', seed, source_sha, now(), flush=True)
sys.path.insert(0, str(Path(cfg['actions_code']['path']).parent)); from shared_actions import actions  # noqa: E402
table = [json.loads(x) for x in Path(cfg['windows']['path']).read_text().splitlines()][:limit]
name = f'densetnt_{seed}'; part, final = out / f'{name}_first30.bin.part', out / f'{name}_first30.bin'
for p in (part, final, out / f'{name}_windows.jsonl', out / f'{name}_manifest.json', out / f'{name}_source_receipt.json'):
    if p.exists(): stop(f'{p} exists')
con = sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True)
meta = {k: json.loads(v) for k, v in con.execute('SELECT key, value FROM metadata')}; weight = meta['checkpoint_sha256']
if (weight, meta['seed'], meta['model'], meta['action_table_sha256'], meta['action_code_sha256']) != (src['checkpoint_sha256'], int(seed), 'densetnt', cfg['windows']['sha256'], cfg['actions_code']['sha256']): stop('metadata differs')
seq = 0; stream = hashlib.sha256()
with part.open('xb') as f, (out / f'{name}_windows.jsonl').open('x') as index:
    for r in table:
        got = {x[0]: x[1:] for x in con.execute('SELECT action, consumed_ids, outgoing, incoming, sdc_id, anchor, model, seed, checkpoint_sha256, top_index, xy60, scores FROM predictions WHERE window_id=?', (r['window_id'],))}
        want = list(actions(r)); first, rows, keys, xy, sc, tops = seq, [], [], [], [], []
        assert len(got) == len(want) == r['actions'], (r['window_id'], len(got), len(want))
        for action, ids, o, i in want:
            c, go, gi, sdc, anchor, model, sd, w, top, x, s = got[action]
            assert json.loads(c) == ids and (go, gi, sdc, anchor, model, sd, w) == (o, i, r['sdc_id'], 20, 'densetnt', int(seed), weight), (r['window_id'], action)
            assert len(x) == 5760 and len(s) == 48
            rows.append(struct.pack('<IB', seq, top) + b''.join(x[960 * m:960 * m + 480] for m in range(6)) + s)
            keys.append(json.dumps([r['window_id'], sdc, anchor, action, ids, o, i], separators=(',', ':'), ensure_ascii=False) + '\n'); xy.append(x); sc.append(s); tops.append(top); seq += 1
        s = np.frombuffer(b''.join(sc), '<f8').reshape(-1, 6)
        assert np.isfinite(np.frombuffer(b''.join(xy), '<f8')).all() and np.isfinite(s).all(), r['window_id']   # all 60 frames
        assert (s.argmax(1) == np.array(tops)).all(), r['window_id']                                            # argmax = first maximum
        data = b''.join(rows); assert len(data) == 2933 * len(want); f.write(data); stream.update(data)
        index.write(json.dumps(dict(window_id=r['window_id'], start=first, rows=len(want), key_sha256=hashlib.sha256(''.join(keys).encode()).hexdigest(), bytes_sha256=hashlib.sha256(data).hexdigest())) + '\n')
    f.flush(); os.fsync(f.fileno())
con.close()
if limit is None: assert seq == cfg['rows'], seq
assert part.stat().st_size == 2933 * seq; part.rename(final); shutil.copyfile(receipt, out / f'{name}_source_receipt.json')
doc = dict(model='densetnt', seed=int(seed), file=final.name, rows=seq, row_bytes=2933, bytes=2933 * seq, stream_sha256=stream.hexdigest(), compressed=False, windows=len(table), trial_first_windows=limit,
           layout='u4le running action number | u1 top_index | f8le [6,30,2] first 30 frames of each mode, original bytes | f8le [6] scores, original bytes (native log scores, not normalised)',
           row_order='windows.jsonl order, then shared_actions.actions order', key_encoding=KEYS, windows_index=dict(file=f'{name}_windows.jsonl', sha256=sha(out / f'{name}_windows.jsonl')),
           source=dict(path=str(db), bytes=src['bytes'], sha256=source_sha, checkpoint_sha256=weight, receipt_sha256=src['receipt_sha256'], metadata=meta, folder_before=before), acceptance=src['acceptance'],
           window_table_sha256=cfg['windows']['sha256'], action_code_sha256=cfg['actions_code']['sha256'], script_sha256=sha(__file__), config_sha256=sha(cfg_path),
           python=sys.version.split()[0], numpy=np.__version__, sqlite=sqlite3.sqlite_version, started=start, ended=now())
with (out / f'{name}_manifest.json').open('x') as f:
    f.write(json.dumps(doc, indent=1, ensure_ascii=False))
print('EXPORT_DONE', json.dumps({k: doc[k] for k in ('seed', 'rows', 'bytes', 'stream_sha256', 'windows', 'started', 'ended')}), flush=True)
