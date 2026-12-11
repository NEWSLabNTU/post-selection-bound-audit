#!/usr/bin/env python3
"""CL v0.78 per-window 7a counts (INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md §6, SHA cdf34063...).  DRAFT_NOT_FROZEN.

Windows
  * train: window = one target of S (frozen anchors), S taken from a batch's expected_set.json (bound SHA): anchors[*]
    .s_ids.  Each window is marked whether H covers it (identity_count_table of the checker run that consumed S,
    actual >= 1); no checker output -> H coverage 'unknown'.
  * dev: two candidate populations enumerated and summarised separately:
      dev_h5_ego             egos with an H5 record (identity set bound by SHA; not available before the dev batch);
      dev_all_scoring_ego    every scoring-eligible ego of the dev list, FILTER_CONFIRMED missing ones included.
N (registered definition, v0.68 A3 / v0.79.1 §6): non-target objects with at least one valid frame in the history
window (21 frames incl. the anchor).  Computed from the stored scene by a native read (pickle; scene SHA checked
against the manifest), never through preprocess, with the same frame selection preprocess applies (base_dataset
c190bd89 L185-L187: front padding to past_len + future_len, slice [starting_frame, starting_frame + 81); valid flag =
state['valid']; trajectory_sample_interval 1 -> the frequency mask of L197 is all ones).  Every track type counts
(L174-L193 keep all tracks).  Objects valid somewhere in the history but invalid at the anchor stay candidates
(L623 sorts them last with distance 1e10) and are counted separately.  The per-target N is computed per window
(not inferred from the scene); whether N is equal for all targets of a scene is reported as a check.
L = max(N - K, 0), A = K x L, K: AutoBot 14, Wayformer 31 (applied by seven_a_tools.py b895a371, not here).
Output: window_manifest_<population>.csv with exactly the template columns (window_manifest_template.csv f4f7f0f5),
window_details_<population>.csv (H coverage, scene, track, anchor-invalid candidates), then seven_a_tools.py on each
manifest.  Read-only on every input; writes only into a new output directory.
argv: <config.json> <config-sha256> <output-dir>"""
import csv
import gzip
import hashlib
import json
import os
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

TEMPLATE_COLUMNS = ['model', 'window_id', 'vehicle_day', 'recording_id', 'city', 'split', 'eligible', 'N', 'exclusion_reason']
TEMPLATE_SHA256 = 'f4f7f0f5662554885ea0fca15c60e24f344c34bf5e6dad0758b9becc4bbb1bd1'
SEVEN_A_SHA256 = 'b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40'
MODELS = ('autobot', 'wayformer')
PAST_LEN, FUTURE_LEN, ANCHOR = 21, 60, 20
UNRESOLVED_CITY = 'UNRESOLVED'
VERSION = 'cl78-window-counts-draft-1'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bound(binding, label):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return Path(binding['path'])


def history_validity(scene, starting_frame=0):
    """{track_id: (valid_any_in_history, valid_at_anchor)} with preprocess's frame selection (front pad, slice)."""
    total = PAST_LEN + FUTURE_LEN
    ending = starting_frame + total
    out, padded = {}, False
    for tid, track in scene['tracks'].items():
        valid = np.asarray(track['state']['valid']).reshape(-1)
        if valid.shape[0] < ending:
            valid = np.pad(valid, (ending - valid.shape[0], 0))
            padded = True
        valid = valid[starting_frame:ending]
        past = valid[:PAST_LEN] != 0
        out[str(tid)] = (bool(past.any()), bool(past[ANCHOR]))
    return out, padded


def window_counts(hv, target):
    others = [(t, v) for t, v in hv.items() if t != str(target)]
    n = sum(1 for _, v in others if v[0])
    return {'N': n, 'anchor_invalid_candidates': sum(1 for _, v in others if v[0] and not v[1]),
            'target_valid_history': bool(hv.get(str(target), (False, False))[0]),
            'target_valid_anchor': bool(hv.get(str(target), (False, False))[1])}


def read_scene(item):
    path = Path(item['path'])
    before = os.stat(path)
    digest = sha_file(path)
    if digest != item['sha256']:
        raise ValueError('scene SHA differs from manifest: %s' % item['export_name'])
    with open(path, 'rb') as f:
        scene = pickle.load(f)
    after = os.stat(path)
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError('scene changed during read: %s' % item['export_name'])
    if str(scene['metadata']['scenario_id']) != str(item['scenario_id']):
        raise ValueError('scenario_id differs from manifest: %s' % item['export_name'])
    return scene


def load_attributes(binding):
    """(recording_id, ts) -> {vehicle_day, city}; vehicle_day from the bound A / dev list, city from an optional
    column (absent -> UNRESOLVED, counted)."""
    out = {}
    if not binding:
        return out
    path = bound(binding, 'anchor attributes')
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path, 'rt', encoding='utf-8-sig', newline='') as h:
        for r in csv.DictReader(h):
            out[(r['recording_id'], int(r['actual_anchor_timestamp_us']))] = {
                'vehicle_day': r.get('vehicle_day') or None, 'city': r.get('city') or None}
    return out


def h_set_from_expected(es):
    out = ((es.get('checker') or {}).get('stdout_json')) or {}
    table = out.get('identity_count_table')
    if table is None:
        return None
    return {(r['identity'][0], int(r['identity'][1]), str(r['identity'][2])) for r in table if r.get('actual')}


def train_windows(batch, attrs, starting_frame):
    es_path = bound(batch['expected_set'], 'expected_set.json ' + batch['batch_id'])
    es = json.loads(es_path.read_text(encoding='utf-8'))
    if es.get('batch_id') != batch['batch_id'] or es.get('schema') != 'cl75-expected-set-v1':
        raise ValueError('expected_set.json schema/batch mismatch')
    if (es.get('inputs') or {}).get('scene_manifest', {}).get('sha256') != batch['scene_manifest']['sha256']:
        raise ValueError('scene manifest differs from the one expected_set.json was computed on')
    manifest = json.loads(bound(batch['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in manifest['scenes']}
    h = h_set_from_expected(es)
    rows, checks = [], {'scenes': 0, 'scenes_padded': 0, 'scenes_with_unequal_target_N': 0, 'targets_without_valid_history': 0}
    for a in es['anchors']:
        key = (a['recording_id'], int(a['actual_anchor_timestamp_us']))
        if not a['s_ids']:
            continue
        scene = read_scene(scenes[key])
        hv, padded = history_validity(scene, starting_frame)
        checks['scenes'] += 1
        checks['scenes_padded'] += int(padded)
        ns = set()
        for t in a['s_ids']:
            c = window_counts(hv, t)
            ns.add(c['N'])
            checks['targets_without_valid_history'] += int(not c['target_valid_history'])
            at = attrs.get(key) or {}
            rows.append({'window_id': '%s|%d|%s' % (key[0], key[1], t), 'vehicle_day': at.get('vehicle_day') or 'UNRESOLVED',
                         'recording_id': key[0], 'city': at.get('city') or UNRESOLVED_CITY, 'split': 'train',
                         'eligible': 1, 'N': c['N'], 'exclusion_reason': '',
                         'batch_id': batch['batch_id'], 'scenario_id': a.get('scenario_id'), 'track_id': t,
                         'h_covered': 'unknown' if h is None else int((key[0], key[1], str(t)) in h),
                         'anchor_invalid_candidates': c['anchor_invalid_candidates'],
                         'target_valid_history': int(c['target_valid_history']), 'scene_padded': int(padded)})
        checks['scenes_with_unequal_target_N'] += int(len(ns) > 1)
    return rows, checks, {'expected_set_sha256': batch['expected_set']['sha256'], 'h_available': h is not None}


def dev_windows(dev, attrs, starting_frame):
    manifest = json.loads(bound(dev['scene_manifest'], 'dev scene manifest').read_text(encoding='utf-8'))
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in manifest['scenes']}
    with gzip.open(bound(dev['ego_list'], 'dev ego list'), 'rt', encoding='utf-8-sig', newline='') as h:
        listed = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in csv.DictReader(h)]
    h5 = None
    if dev.get('h5_identities'):
        doc = json.loads(bound(dev['h5_identities'], 'dev H5 identities').read_text(encoding='utf-8'))
        h5 = {(r[0], int(r[1])) for r in doc['identities']}
    out = {'dev_all_scoring_ego': [], 'dev_h5_ego': [] if h5 is not None else None}
    checks = {'scenes': 0, 'scenes_padded': 0, 'listed': len(listed), 'h5_available': h5 is not None,
              'h5_ego_on_list': None if h5 is None else len(h5 & set(listed)),
              'h5_identities_not_on_list': None if h5 is None else len(h5 - set(listed))}
    for key in listed:
        scene = read_scene(scenes[key])
        hv, padded = history_validity(scene, starting_frame)
        checks['scenes'] += 1
        checks['scenes_padded'] += int(padded)
        sdc = str(scene['metadata']['sdc_id'])
        c = window_counts(hv, sdc)
        at = attrs.get(key) or {}
        row = {'window_id': '%s|%d|%s' % (key[0], key[1], sdc), 'vehicle_day': at.get('vehicle_day') or 'UNRESOLVED',
               'recording_id': key[0], 'city': at.get('city') or UNRESOLVED_CITY, 'split': 'development_v2_full',
               'eligible': 1, 'N': c['N'], 'exclusion_reason': '', 'batch_id': 'dev-v1',
               'scenario_id': scene['metadata']['scenario_id'], 'track_id': sdc,
               'h_covered': 'unknown' if h5 is None else int(key in h5),
               'anchor_invalid_candidates': c['anchor_invalid_candidates'],
               'target_valid_history': int(c['target_valid_history']), 'scene_padded': int(padded)}
        out['dev_all_scoring_ego'].append(row)
        if h5 is not None and key in h5:
            out['dev_h5_ego'].append(dict(row))
    return out, checks


def write_population(outdir, name, rows):
    manifest = outdir / ('window_manifest_%s.csv' % name)
    details = outdir / ('window_details_%s.csv' % name)
    with open(manifest, 'x', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=TEMPLATE_COLUMNS, lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        for model in MODELS:
            for r in rows:
                w.writerow({**r, 'model': model})
    extra = ['window_id', 'batch_id', 'scenario_id', 'track_id', 'h_covered', 'anchor_invalid_candidates',
             'target_valid_history', 'scene_padded', 'N']
    with open(details, 'x', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=extra, lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    return manifest, details


def run_seven_a(cfg, manifest, outdir):
    tool = bound(cfg['seven_a_tools'], 'seven_a_tools.py')
    if cfg['seven_a_tools']['sha256'] != SEVEN_A_SHA256:
        raise ValueError('seven_a_tools.py is not the bound b895a371')
    target = outdir / ('seven_a_' + manifest.stem.replace('window_manifest_', ''))
    cp = subprocess.run([sys.executable, '-B', '-I', str(tool), '--windows', str(manifest), '--output-dir', str(target)],
                        capture_output=True, text=True, timeout=3600)
    if cp.returncode != 0:
        raise RuntimeError('seven_a_tools failed: %s' % cp.stderr[-2000:])
    return json.loads((target / 'seven_a_summary.json').read_text(encoding='utf-8'))


def run(cfg, outdir):
    if cfg.get('template', {}).get('sha256') != TEMPLATE_SHA256:
        raise ValueError('window_manifest template is not the bound f4f7f0f5')
    header = bound(cfg['template'], 'window_manifest template').read_text(encoding='utf-8').strip().split(',')
    if header != TEMPLATE_COLUMNS:
        raise ValueError('template columns differ: %s' % header)
    outdir.mkdir(parents=True)
    attrs = load_attributes(cfg.get('anchor_attributes'))
    starting_frame = int(cfg.get('starting_frame', 0))
    report = {'version': VERSION, 'status': 'DRAFT_NOT_FROZEN', 'populations': {}, 'batches': {}}
    train_rows = []
    for b in cfg.get('train_batches', []):
        rows, checks, meta = train_windows(b, attrs, starting_frame)
        train_rows += rows
        report['batches'][b['batch_id']] = {**checks, **meta, 'windows': len(rows)}
    pops = {}
    if train_rows:
        pops['train'] = train_rows
    if cfg.get('dev'):
        dev, checks = dev_windows(cfg['dev'], attrs, starting_frame)
        report['batches']['dev-v1'] = checks
        pops['dev_all_scoring_ego'] = dev['dev_all_scoring_ego']
        if dev['dev_h5_ego'] is not None:
            pops['dev_h5_ego'] = dev['dev_h5_ego']
        else:
            report['populations']['dev_h5_ego'] = 'not enumerated: no dev H5 identity set bound (dev batch pending)'
    for name, rows in pops.items():
        manifest, details = write_population(outdir, name, rows)
        report['populations'][name] = {
            'windows': len(rows), 'manifest': {'path': str(manifest), 'sha256': sha_file(manifest)},
            'details': {'path': str(details), 'sha256': sha_file(details)},
            'h_covered': {str(k): sum(1 for r in rows if str(r['h_covered']) == str(k)) for k in (1, 0, 'unknown')},
            'city_unresolved': sum(1 for r in rows if r['city'] == UNRESOLVED_CITY),
            'vehicle_day_unresolved': sum(1 for r in rows if r['vehicle_day'] == 'UNRESOLVED'),
            'anchor_invalid_candidates_total': sum(int(r['anchor_invalid_candidates']) for r in rows),
            'seven_a_summary': run_seven_a(cfg, manifest, outdir)}
    return report


def main(argv):
    if len(argv) != 4:
        raise SystemExit(__doc__)
    raw = Path(argv[1]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != argv[2]:
        raise SystemExit('config SHA mismatch')
    report = run(json.loads(raw), Path(argv[3]))
    data = json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False, default=str).encode('utf-8')
    with open(Path(argv[3]) / 'CL78_COUNT_REPORT.json', 'xb') as f:
        f.write(data)
    print(json.dumps({'report_sha256': hashlib.sha256(data).hexdigest(), 'populations': {
        k: (v['windows'] if isinstance(v, dict) else v) for k, v in report['populations'].items()}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
