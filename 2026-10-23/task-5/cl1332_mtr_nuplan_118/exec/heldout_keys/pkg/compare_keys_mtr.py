"""Two-way key comparison of built MTR nuPlan inputs with label-free lists.  Independent of the builder: it reads the written files itself.
Standard output and the receipt carry counts and digests only.  Exit 0 all counts zero, 3 something differs, 2 refused before any window was read.
usage: python -B compare_keys_mtr.py CONFIG.json CONFIG_SHA256 RECEIPT_OUT.json [WORKERS]
CONFIG: schema, split (dev|heldout), inputs{dir, windows_jsonl_sha256}, manifest{path, sha256}, serializer{path, sha256},
        references[{name, kind (safe_keys|cache_windows|window_table), path, sha256}], windows, recordings, release{path, sha256} (heldout only)"""
import csv
import hashlib
import importlib.util
import io
import json
import re
import sys
import zipfile
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HISTORY = 21
FORBIDDEN = re.compile(r'future|_gt|gt_|label|truth', re.I)
sha = lambda b: hashlib.sha256(b).hexdigest()


class Refused(Exception):
    pass


def bound(ref):
    data = Path(ref['path']).read_bytes()
    if sha(data) != ref['sha256']:
        raise Refused('a source digest differs')
    return data


def window_id(recording, anchor):
    text = json.dumps({'recording_id': recording, 'anchor_us': anchor, 'center_id': 'ego'}, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',', ':'))
    return sha(text.encode('utf-8'))


def one(task):
    """faults of one window folder, and its identity as written in the file"""
    folder, row = task
    faults = dict(input_digest=0, history_digest=0, window_id=0, frames=0, arrays=0)
    data = (folder / 'INPUT.json').read_bytes()
    faults['input_digest'] = int(sha(data) != row['input_sha256'])
    doc = json.loads(data)
    if len(doc['windows']) != 1:
        raise ValueError('more than one window in a file')
    w = doc['windows'][0]
    history = (folder / w['file']).read_bytes()
    faults['history_digest'] = int(not sha(history) == w['sha256'] == row['history_sha256'])
    meta = w['meta']
    key = meta['window_key']
    faults['window_id'] = int(not (set(key) == {'recording_id', 'anchor_us', 'center_id'} and key['center_id'] == 'ego'
                                   and window_id(key['recording_id'], key['anchor_us']) == folder.name == meta['window_id'] == row['window_id']))
    shapes = {}
    try:
        with zipfile.ZipFile(io.BytesIO(history)) as z:
            for n in z.namelist():
                with z.open(n) as f:
                    version = np.lib.format.read_magic(f)
                    shapes[n[:-4]] = (np.lib.format.read_array_header_1_0 if version == (1, 0) else np.lib.format.read_array_header_2_0)(f)[0]
        timed = [shapes[k] for k in ('s0_obj_trajs', 'cand_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs_mask')]
        faults['frames'] = int(any(s[1] != HISTORY for s in timed))
        faults['arrays'] = int(any(FORBIDDEN.search(k) or k.split('_')[0] not in ('s0', 'cand', 'w') for k in shapes))
    except Exception:
        faults['arrays'] = 1
    return faults, (key['recording_id'], key['anchor_us'], meta['scenario_id'], meta['source_scene_sha256'])


def two_way(mine, theirs):
    a, b = set(mine), set(theirs)
    return dict(rows=len(theirs), missing=len(b - a), unexpected=len(a - b), duplicates=len(theirs) - len(b))


def reference(ref, data, serial, rows):
    text = data.decode('utf-8')
    if ref['kind'] == 'safe_keys':
        items = json.loads(text)
        if any(set(x) != {'key', 'qualified'} for x in items):
            raise ValueError('fields of the key list')
        return dict(two_way([serial(r, t, 'ego') for r, t, _, _ in rows], [x['key'] for x in items]), not_qualified=sum(x['qualified'] is not True for x in items))
    if ref['kind'] == 'cache_windows':
        return two_way(['%s|%d|ego' % (r, t) for r, t, _, _ in rows], [json.loads(x)['window_id'] for x in text.splitlines()])
    if ref['kind'] == 'window_table':
        return two_way([window_id(r, t) for r, t, _, _ in rows], [x['window_id'] for x in csv.DictReader(io.StringIO(text, newline=''))])
    raise ValueError('reference kind')


def main(config, config_sha, out, workers=6):
    out = Path(out)
    try:
        cfg = json.loads(bound(dict(path=config, sha256=config_sha)))
        if cfg['schema'] != 'cl1332-mtr-key-comparison-v1' or cfg['split'] not in ('dev', 'heldout') or out.exists():
            raise Refused('config or receipt path')
        manifest = bound(cfg['manifest'])
        if cfg['split'] == 'heldout':
            rel = cfg.get('release')
            if not rel or not Path(rel['path']).is_file():
                raise Refused('no held-out release')
            text = bound(rel).decode('utf-8')
            if cfg['manifest']['sha256'] not in text or cfg['inputs']['windows_jsonl_sha256'] not in text:
                raise Refused('the release does not name this scene manifest and these inputs')
        module = bound(cfg['serializer'])
        refs = [(r, bound(r)) for r in cfg['references']]
        listing = bound(dict(path=Path(cfg['inputs']['dir']) / 'WINDOWS.jsonl', sha256=cfg['inputs']['windows_jsonl_sha256']))
        if not refs or len({r['name'] for r, _ in refs}) != len(refs):
            raise Refused('references')
    except Refused as e:
        print('REFUSED: %s' % e)
        return 2
    spec = importlib.util.spec_from_loader('anchor_keys', loader=None)
    keys = importlib.util.module_from_spec(spec)
    exec(compile(module, 'anchor_keys', 'exec'), keys.__dict__)
    listed = [json.loads(x) for x in listing.decode('utf-8').splitlines()]
    root = Path(cfg['inputs']['dir']) / 'windows'
    names = {p.name for p in root.iterdir()}
    counts = dict(windows=dict(listed=len(listed), duplicates=len(listed) - len({r['window_id'] for r in listed}), folder_without_row=len(names - {r['window_id'] for r in listed}),
                               row_without_folder=len({r['window_id'] for r in listed} - names), number_differs=int(len(listed) != cfg['windows'])))
    with Pool(int(workers)) as pool:
        got = pool.map(one, [(root / r['window_id'], r) for r in listed if r['window_id'] in names], chunksize=16)
    for k in ('input_digest', 'history_digest', 'window_id', 'frames', 'arrays'):
        counts['windows'][k] = sum(f[k] for f, _ in got)
    rows = [r for _, r in got]
    counts['windows']['recordings_differ'] = int(len({r[0] for r in rows}) != cfg['recordings'])
    scenes = [(s['recording_id'], int(s['actual_anchor_timestamp_us']), s['scenario_id'], s['sha256']) for s in json.loads(manifest)['scenes']]
    counts['scene_manifest'] = dict(two_way([r[:2] for r in rows], [s[:2] for s in scenes]), scene_differs=len(set(rows) - set(scenes)), order_differs=int([r[:2] for r in rows] != [s[:2] for s in scenes]))
    for ref, data in refs:
        counts['reference ' + ref['name']] = reference(ref, data, keys.key, rows)
    total = sum(v for part in counts.values() for k, v in part.items() if k not in ('listed', 'rows'))
    body = dict(schema='cl1332-mtr-key-comparison-receipt-v1', verdict='SAME' if total == 0 else 'DIFFERS', split=cfg['split'], counts=counts, config_sha256=config_sha, program_sha256=sha(Path(__file__).read_bytes()),
                sources={r['name']: r['sha256'] for r, _ in refs}, scene_manifest_sha256=cfg['manifest']['sha256'], windows_jsonl_sha256=cfg['inputs']['windows_jsonl_sha256'], labels_read=False)
    text = json.dumps(body, indent=1, sort_keys=True) + '\n'
    with out.open('x', encoding='utf-8') as f:
        f.write(text)
    print(json.dumps(counts, sort_keys=True))
    print('KEYS', body['verdict'], 'nonzero', total, 'receipt', sha(text.encode('utf-8')))
    return 0 if total == 0 else 3


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:5]))
