"""Development test of compare_keys_mtr.py: the whole development set once, then single faults on a small copy, each through the command line.
usage: python -B test_keys.py ROOT        (ROOT must not exist)"""
import csv
import hashlib
import io
import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

H, ROOT = Path(__file__).resolve().parent, Path(sys.argv[1])
ROOT.mkdir()
INPUTS = dict(dir='/home/thsxw/cl829_mtr_dev_input_20261212/all_01', windows_jsonl_sha256='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931')
MANIFEST = dict(path='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json', sha256='31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75')
CACHE = dict(name='autobot_cache', kind='cache_windows', path='/home/thsxw/cl131/formal_s20261007/cache_v2/WINDOWS.jsonl', sha256='0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57')
sha = lambda b: hashlib.sha256(b).hexdigest()
TABLE = dict(name='wayformer_table', kind='window_table', path='/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv')
TABLE['sha256'] = sha(Path(TABLE['path']).read_bytes())
SERIAL = dict(path=str(H / 'anchor_keys_v1.py'), sha256='4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e')
sys.path.insert(0, str(H))
import anchor_keys_v1 as AK  # noqa: E402
bad = []


def put(p, data):
    p.write_bytes(data if isinstance(data, bytes) else json.dumps(data, ensure_ascii=False).encode('utf-8'))
    return dict(path=str(p), sha256=sha(p.read_bytes()))


def split_key(x):
    rec, anchor, center = x.split('|')
    return rec, int(anchor), center


def call(name, cfg, workers=2):
    c = put(ROOT / (name + '.json'), cfg)
    p = subprocess.run([sys.executable, '-B', str(H / 'compare_keys_mtr.py'), c['path'], c['sha256'], str(ROOT / (name + '.receipt.json')), str(workers)], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def check(name, ok, detail=''):
    print('PASS' if ok else 'FAIL', name, detail, flush=True)
    if not ok:
        bad.append(name)


cached = [json.loads(x)['window_id'] for x in Path(CACHE['path']).read_text(encoding='utf-8').splitlines()]
safe_rows = lambda ids: sorted(({'key': AK.key(*split_key(x)), 'qualified': True} for x in ids), key=lambda d: d['key'].encode('utf-8'))
safe = put(ROOT / 'dev_safe_keys.json', safe_rows(cached))                              # the form of the held-out key list, made from the development cache list
full = dict(schema='cl1332-mtr-key-comparison-v1', split='dev', inputs=INPUTS, manifest=MANIFEST, serializer=SERIAL, windows=2915, recordings=len({x.split('|')[0] for x in cached}),
            references=[dict(safe, name='autobot_safe_keys', kind='safe_keys'), CACHE, TABLE])
rc, out, err = call('full', full, 6)
check('Q1-Q5 whole development set', rc == 0 and 'KEYS SAME nonzero 0' in out, out.strip()[-900:] + err[-300:])
names = {x.split('|')[0] for x in cached}
receipt = (ROOT / 'full.receipt.json').read_text(encoding='utf-8') if (ROOT / 'full.receipt.json').exists() else ''
check('Q6 no recording name and no path leaves the program', bool(receipt) and not any(n in out + receipt for n in names) and '/home' not in out + receipt)

# a small set, copied, with its own lists
scenes = json.loads(Path(MANIFEST['path']).read_bytes())['scenes']
pick = [scenes[i] for i in range(0, 2915, 121)]
listing = {json.loads(x)['window_id']: x for x in (Path(INPUTS['dir']) / 'WINDOWS.jsonl').read_text(encoding='utf-8').splitlines()}
sys.path.insert(0, str(H))
import compare_keys_mtr as C  # noqa: E402
ids = [C.window_id(s['recording_id'], int(s['actual_anchor_timestamp_us'])) for s in pick]
keys = ['%s|%d|ego' % (s['recording_id'], int(s['actual_anchor_timestamp_us'])) for s in pick]
table = {r['window_id']: r for r in csv.DictReader(io.StringIO(Path(TABLE['path']).read_text(encoding='utf-8'), newline=''))}


def small(name, change=None, lines=None):
    """config of a fresh small copy; change edits its files"""
    d = ROOT / ('set_' + name)
    (d / 'windows').mkdir(parents=True)
    for w in ids:
        shutil.copytree(Path(INPUTS['dir']) / 'windows' / w, d / 'windows' / w)
    rows = [json.loads(listing[w]) for w in ids]
    if change:
        change(d, rows)
    listed = put(d / 'WINDOWS.jsonl', ''.join(json.dumps(r) + '\n' for r in rows).encode('utf-8'))
    return dict(full, windows=len(ids), recordings=len({k.split('|')[0] for k in keys}), inputs=dict(dir=str(d), windows_jsonl_sha256=listed['sha256']), manifest=put(d / 'manifest.json', dict(scenes=pick)),
                references=[dict(put(d / 'safe.json', safe_rows(keys)), name='autobot_safe_keys', kind='safe_keys'), dict(put(d / 'cache.jsonl', ''.join(json.dumps(dict(window_id=k)) + '\n' for k in keys).encode('utf-8')), name='autobot_cache', kind='cache_windows'),
                            dict(put(d / 'table.csv', ('window_id\n' + ''.join(w + '\n' for w in ids)).encode('utf-8')), name='wayformer_table', kind='window_table')])


def byte(d, rows):
    p = d / 'windows' / ids[3] / 'history.npz'
    b = bytearray(p.read_bytes())
    b[len(b) // 2] ^= 1
    p.write_bytes(bytes(b))


def rewrite(d, rows, i, edit_meta=None, edit_arrays=None):
    f = d / 'windows' / ids[i]
    doc = json.loads((f / 'INPUT.json').read_bytes())
    if edit_arrays:
        with np.load(f / 'history.npz') as z:
            arrays = {k: z[k] for k in z.files}
        edit_arrays(arrays)
        np.savez(f / 'history.npz', **arrays)
        doc['windows'][0]['sha256'] = rows[i]['history_sha256'] = sha((f / 'history.npz').read_bytes())
    if edit_meta:
        edit_meta(doc['windows'][0]['meta'])
    data = json.dumps(doc).encode('utf-8')
    (f / 'INPUT.json').write_bytes(data)
    rows[i]['input_sha256'] = sha(data)


def frame(arrays):
    arrays['s0_obj_trajs'] = np.concatenate([arrays['s0_obj_trajs'], arrays['s0_obj_trajs'][:, -1:]], axis=1)


def later(meta):
    meta['window_key']['anchor_us'] += 1


def lists(cfg, which, edit):
    cfg = json.loads(json.dumps(cfg))
    ref = cfg['manifest'] if which == 'manifest' else cfg['references'][which]
    p = Path(ref['path'])
    doc = p.read_bytes()
    ref.update(put(p.with_name('edited_' + p.name), edit(json.loads(doc) if p.suffix == '.json' else doc.decode('utf-8').splitlines(keepends=True))))
    return cfg


flip = lambda m: (m['scenes'][2].update(sha256='0' * 64), m)[1]
other = dict(pick[0], actual_anchor_timestamp_us=int(pick[0]['actual_anchor_timestamp_us']) + 50000)
join = lambda x: ''.join(x).encode('utf-8')
CASES = [('small', None, None, 0, None),
         ('Q1 one byte of a history file', byte, None, 3, ('windows', 'history_digest')),
         ('Q1 key inside the file is another', lambda d, r: rewrite(d, r, 5, edit_meta=later), None, 3, ('windows', 'window_id')),
         ('Q1 a listed window has no folder', lambda d, r: shutil.move(str(d / 'windows' / ids[1]), str(d / 'aside')), None, 3, ('windows', 'row_without_folder')),
         ('Q2 one frame more than the history', lambda d, r: rewrite(d, r, 4, edit_arrays=frame), None, 3, ('windows', 'frames')),
         ('Q2 an array named future', lambda d, r: rewrite(d, r, 4, edit_arrays=lambda a: a.update(w_center_gt_trajs=np.zeros(3))), None, 3, ('windows', 'arrays')),
         ('Q3 manifest has one window more', None, ('manifest', lambda m: dict(m, scenes=m['scenes'] + [other])), 3, ('scene_manifest', 'missing')),
         ('Q3 manifest has one window less', None, ('manifest', lambda m: dict(m, scenes=m['scenes'][:-1])), 3, ('scene_manifest', 'unexpected')),
         ('Q3 scene digest', None, ('manifest', flip), 3, ('scene_manifest', 'scene_differs')),
         ('Q3 order', None, ('manifest', lambda m: dict(m, scenes=[m['scenes'][1], m['scenes'][0]] + m['scenes'][2:])), 3, ('scene_manifest', 'order_differs')),
         ('Q4 key list lacks one', None, (0, lambda s: s[1:]), 3, ('reference autobot_safe_keys', 'unexpected')),
         ('Q4 key list has one more', None, (0, lambda s: s + [dict(key=AK.key('x', 1, 'ego'), qualified=True)]), 3, ('reference autobot_safe_keys', 'missing')),
         ('Q4 one key not qualified', None, (0, lambda s: [dict(s[0], qualified=False)] + s[1:]), 3, ('reference autobot_safe_keys', 'not_qualified')),
         ('Q4 one key twice', None, (0, lambda s: s + s[:1]), 3, ('reference autobot_safe_keys', 'duplicates')),
         ('Q5 cache list lacks one', None, (1, lambda s: join(s[1:])), 3, ('reference autobot_cache', 'unexpected')),
         ('Q5 window table lacks one', None, (2, lambda s: join(s[:-1])), 3, ('reference wayformer_table', 'unexpected'))]


def trial(k):
    name, change, edit, want, field = CASES[k]
    cfg = small('%02d' % k, change)
    if edit:
        cfg = lists(cfg, *edit)
    rc, out, err = call('case_%02d' % k, cfg)
    p = ROOT / ('case_%02d.receipt.json' % k)
    counts = json.loads(p.read_bytes()) if p.exists() else {}
    hit = field is None or counts.get('counts', {}).get(field[0], {}).get(field[1], 0) > 0
    return name, rc == want and hit and counts.get('verdict') == ('SAME' if want == 0 else 'DIFFERS'), 'rc %d %s' % (rc, (out.splitlines() or [''])[-1][:120] + err[-200:])


with ThreadPoolExecutor(4) as pool:
    for r in pool.map(trial, range(len(CASES))):
        check(*r)
base = small('refusals')
drifted = json.loads(json.dumps(base))
drifted['references'][0]['sha256'] = '0' * 64
for name, cfg in (('Q7 a source digest', drifted), ('Q7 held-out mode without a release', dict(base, split='heldout')), ('Q7 held-out release that names something else', dict(base, split='heldout', release=put(ROOT / 'release.md', b'nothing\n')))):
    rc, out, err = call('refusal_' + str(len(name)), cfg)
    check(name, rc == 2 and 'REFUSED' in out and not (ROOT / ('refusal_%d.receipt.json' % len(name))).exists(), out.strip())
print('KEYS_TEST', 'PASS' if not bad else 'FAIL', bad)
