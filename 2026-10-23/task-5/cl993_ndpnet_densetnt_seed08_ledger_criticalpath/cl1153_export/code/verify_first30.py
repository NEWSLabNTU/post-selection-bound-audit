"""CL1153: independent check of one exported file against its source ledger. Shares no code with export_first30.py: the action order is
written out again here, the slices are taken with numpy from the whole [6,60,2] block, and the source is read again.

Usage: python -B verify_first30.py <config.json> <seed> <folder> <result.json, new> [--skip-source-hash]
T-1 file size = rows x 2,933, rows = the sum over the windows; T-2, T-4 each window's bytes rebuilt from the source equal the file's
bytes and the manifest's digest; T-3 running numbers 0, 1, 2 ... and each row equal to the source row of the key that stands at that
place; T-5 source size, whole-file digest, receipt and folder listing as before the export. Scores: finite, first maximum =
top_index; sums are not checked. Exit 0 all good, 1 something differs (listed)."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

cfg = json.loads(Path(sys.argv[1]).read_text()); seed, d, out = sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]); skip = '--skip-source-hash' in sys.argv
src = cfg['ledgers'][seed]; man = json.loads((d / f'densetnt_{seed}_manifest.json').read_text()); bad = []; n_bad = 0
ROW = np.dtype([('seq', '<u4'), ('top', 'u1'), ('xy', '<f8', (6, 30, 2)), ('sc', '<f8', (6,))]); assert ROW.itemsize == 2933


def wrong(what, *more):
    global n_bad
    n_bad += 1
    if len(bad) < 20: bad.append([what, *more])


def digest_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while True:
            b = f.read(1 << 23)
            if not b: return h.hexdigest()
            h.update(b)


def order(w):
    """S0; each occupied slot deleted; each slot replaced by each outside candidate; each slot moved to the end."""
    ids, ext = w['roster'], w['outside']; out_ = [('S0', list(ids), None, None)]; slots = list(range(1, len(ids)))
    out_ += [(f'D:{k}', [x for q, x in enumerate(ids) if q != k], ids[k], None) for k in slots]
    out_ += [(f'R:{k}:{c}', [x for q, x in enumerate(ids) if q != k] + [new], ids[k], new) for k in slots for c, new in enumerate(ext)]
    out_ += [(f'O:{k}', [x for q, x in enumerate(ids) if q != k] + [ids[k]], ids[k], ids[k]) for k in slots]
    return out_


f30 = d / f'densetnt_{seed}_first30.bin'; index = [json.loads(x) for x in (d / f'densetnt_{seed}_windows.jsonl').read_text().splitlines()]
if digest_file(d / f'densetnt_{seed}_windows.jsonl') != man['windows_index']['sha256']: wrong('T-3 windows index is not the one in the manifest')
table = [json.loads(x) for x in Path(cfg['windows']['path']).read_text().splitlines()]
if man['trial_first_windows']: table = table[:man['trial_first_windows']]
if [x['window_id'] for x in index] != [w['window_id'] for w in table]: wrong('T-3 window order')
total = sum(1 + (len(w['roster']) - 1) * (2 + len(w['outside'])) for w in table)
if f30.stat().st_size != total * 2933 or man['rows'] != total: wrong('T-1 rows', f30.stat().st_size / 2933, man['rows'], total)
if not man['trial_first_windows'] and total != cfg['rows']: wrong('T-1 rows differ from the receiving format', total, cfg['rows'])
con = sqlite3.connect(Path(src['path']).as_uri() + '?mode=ro&immutable=1', uri=True); stream = hashlib.sha256(); at = 0; lo, hi = np.inf, -np.inf
with f30.open('rb') as f:
    for w, ix in zip(table, index):
        want = order(w); n = len(want); a = np.zeros(n, ROW); place = {k[0]: q for q, k in enumerate(want)}; keys = [None] * n; seen = 0
        for action, c, o, i, sdc, anchor, model, sd, weight, top, x, s in con.execute('SELECT action, consumed_ids, outgoing, incoming, sdc_id, anchor, model, seed, checkpoint_sha256, top_index, xy60, scores FROM predictions WHERE window_id=? ORDER BY action', (w['window_id'],)):
            q = place.get(action); seen += 1
            if q is None or (json.loads(c), o, i) != want[q][1:] or (sdc, anchor, model, sd, weight) != (w['sdc_id'], 20, 'densetnt', int(seed), src['checkpoint_sha256']):
                wrong('T-3 source row differs from the action table', w['window_id'], action); continue
            full = np.frombuffer(x, '<f8').reshape(6, 60, 2); score = np.frombuffer(s, '<f8')
            if not (np.isfinite(full).all() and np.isfinite(score).all()): wrong('not finite', w['window_id'], action)
            if int(np.flatnonzero(score == score.max())[0]) != top: wrong('first maximum', w['window_id'], action)
            a[q] = (at + q, top, full[:, :30, :], score); lo, hi = min(lo, score.min()), max(hi, score.max())
            keys[q] = json.dumps([w['window_id'], sdc, anchor, action, json.loads(c), o, i], separators=(',', ':'), ensure_ascii=False) + '\n'
        if seen != n or None in keys: wrong('T-3 source rows missing', w['window_id'], seen, n); at += n; f.read(2933 * n); continue
        data = f.read(2933 * n); b = a.tobytes(); stream.update(data)
        if data != b:
            g = np.frombuffer(data[:len(data) // 2933 * 2933], ROW); m = min(len(g), n)
            col = [k for k in ROW.names if g[k][:m].tobytes() != a[k][:m].tobytes()]; wrong('T-1 T-2 T-3 T-4 bytes differ from the source', w['window_id'], 'fields', col, 'rows read', len(g), 'rows due', n)
        mine = dict(window_id=w['window_id'], start=at, rows=n, key_sha256=hashlib.sha256(''.join(keys).encode()).hexdigest(), bytes_sha256=hashlib.sha256(b).hexdigest())
        if ix != mine: wrong('window line of the manifest', w['window_id'], [k for k in mine if ix.get(k) != mine[k]])
        at += n
    if f.read(1): wrong('T-1 bytes after the last row')
con.close()
if stream.hexdigest() != man['stream_sha256']: wrong('stream digest', stream.hexdigest(), man['stream_sha256'])
p = Path(src['path']); after = sorted([q.name, q.stat().st_size, q.stat().st_mtime_ns] for q in p.parent.iterdir())
if after != man['source']['folder_before']: wrong('T-5 source folder listing changed', after)
if p.stat().st_size != src['bytes'] or digest_file(p.parent / 'receipt.json') != src['receipt_sha256']: wrong('T-5 source size or receipt')
h = 'skipped (must-fail cases only)' if skip else digest_file(p)
if not skip and h != src['sha256']: wrong('T-5 source digest after', h)
doc = dict(seed=int(seed), windows=len(table), rows=at, file_bytes=f30.stat().st_size, file_sha256=stream.hexdigest(), source_sha256_after=h, score_min=float(lo), score_max=float(hi), differences=n_bad, first=bad,
           script_sha256=digest_file(__file__), config_sha256=digest_file(sys.argv[1]))
with out.open('x') as f:
    f.write(json.dumps(doc, indent=1))
print('VERIFY', 'PASS' if not n_bad else 'FAIL', json.dumps(doc), flush=True); sys.exit(1 if n_bad else 0)
