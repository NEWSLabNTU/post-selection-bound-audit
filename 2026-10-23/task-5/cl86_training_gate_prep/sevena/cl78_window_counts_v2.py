#!/usr/bin/env python3
"""CL v0.78 per-window 7a counts, tool copy v2 (CL v0.86 P3).  DRAFT_NOT_FROZEN.

Copy of cl80_local_prep\\cl78_window_counts.py (affe4af4..., left unchanged).  Only three points differ (CL80 report
#21-#23 as restated in PROMPT_CL_v0_86 P3; the user's original ruling text is not on this machine, see
records\\SEVENA_REGISTRATION_v1_DRAFT.md):
  #21 eligible       = membership of the population's enumeration set only (train: S of expected_set.json;
                       dev: the bound dev ego list).  No other 7a rule is applied; exclusion_reason stays empty.
  #22 city           = taken from the bound split mapping files (split_registration_v2 splits\\*.csv, SHA pinned
                       below); a recording absent from its split file -> UNRESOLVED (counted); a recording found only
                       in the other split -> refused.
  #23 starting_frame = taken from the bound production read config autobot_read_config.json c9986209 (key
                       starting_frame); past_len / future_len of that file must equal the tool's 21 / 60; a config
                       that also carries its own starting_frame is refused (one source only).
Everything else (windows, N definition, H coverage, outputs, seven_a_tools call) is v1 unchanged:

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
window_details_<population>.csv (H coverage, scene, track, anchor-invalid candidates, city source), then
seven_a_tools.py on each manifest.  Read-only on every input; writes only into a new output directory.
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
READ_CONFIG_SHA256 = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
# split_registration_v2\splits, as bound in PR\dependency_audit.json (dfc371ae...) "inputs" and the registration's SHA256SUMS.txt
REGISTERED_SPLIT_SHA256 = {'train_pool_v2': 'ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b',
                           'development_v2_full': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'}
POPULATION_SPLIT = {'train': 'train_pool_v2', 'dev': 'development_v2_full'}
ELIGIBLE_SEMANTICS = 'membership of the population enumeration set only (train: S of expected_set.json; dev: bound dev ego list)'
MODELS = ('autobot', 'wayformer')
PAST_LEN, FUTURE_LEN, ANCHOR = 21, 60, 20
UNRESOLVED_CITY = 'UNRESOLVED'
VERSION = 'cl78-window-counts-draft-2'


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


def read_starting_frame(binding, expected_sha=READ_CONFIG_SHA256):
    """starting_frame from the bound production read config; its past_len / future_len must match the tool."""
    if not binding or binding.get('sha256') != expected_sha:
        raise ValueError('read config is not the bound %s' % expected_sha[:8])
    doc = json.loads(bound(binding, 'read config').read_text(encoding='utf-8'))
    if doc.get('past_len') != PAST_LEN or doc.get('future_len') != FUTURE_LEN:
        raise ValueError('read config past_len/future_len %r/%r differ from %d/%d'
                         % (doc.get('past_len'), doc.get('future_len'), PAST_LEN, FUTURE_LEN))
    value = doc.get('starting_frame')
    if type(value) is not int or value < 0:
        raise ValueError('read config starting_frame is not a non-negative integer: %r' % (value,))
    return value, {'path': binding['path'], 'sha256': binding['sha256'], 'key': 'starting_frame', 'value': value}


def load_split_mapping(bindings, expected=REGISTERED_SPLIT_SHA256):
    """{split: {recording_id: {city, city_status, vehicle_day}}} from the bound split_registration_v2 files."""
    if not bindings or set(bindings) != set(expected):
        raise ValueError('split mapping must bind exactly %s' % sorted(expected))
    out = {}
    for split, b in bindings.items():
        if b.get('sha256') != expected[split]:
            raise ValueError('split mapping %s is not the bound %s' % (split, expected[split][:8]))
        rows = {}
        with open(bound(b, 'split mapping ' + split), encoding='utf-8-sig', newline='') as h:
            for r in csv.DictReader(h):
                if r.get('split') != split:
                    raise ValueError('split mapping %s holds a row of split %r' % (split, r.get('split')))
                if r['recording_id'] in rows:
                    raise ValueError('split mapping %s repeats recording %s' % (split, r['recording_id']))
                rows[r['recording_id']] = {'city': r['city'], 'city_status': r.get('city_status') or '',
                                           'vehicle_day': r.get('vehicle_day') or ''}
        out[split] = rows
    return out


def city_for(mapping, split, recording_id):
    """(city, city_status, split vehicle_day) of a recording in its own split; another split -> refused."""
    hit = mapping[split].get(recording_id)
    if hit is not None:
        return hit['city'], hit['city_status'], hit['vehicle_day']
    others = [s for s in mapping if s != split and recording_id in mapping[s]]
    if others:
        raise ValueError('recording %s of population split %s is registered in %s' % (recording_id, split, others))
    return UNRESOLVED_CITY, 'not_in_split_mapping', ''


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
    """(recording_id, ts) -> {vehicle_day}; vehicle_day from the bound A / dev list (city no longer read here)."""
    out = {}
    if not binding:
        return out
    path = bound(binding, 'anchor attributes')
    opener = gzip.open if str(path).endswith('.gz') else open
    with opener(path, 'rt', encoding='utf-8-sig', newline='') as h:
        for r in csv.DictReader(h):
            out[(r['recording_id'], int(r['actual_anchor_timestamp_us']))] = {'vehicle_day': r.get('vehicle_day') or None}
    return out


def h_set_from_expected(es):
    out = ((es.get('checker') or {}).get('stdout_json')) or {}
    table = out.get('identity_count_table')
    if table is None:
        return None
    return {(r['identity'][0], int(r['identity'][1]), str(r['identity'][2])) for r in table if r.get('actual')}


def attribute_row(key, at, mapping, split):
    city, status, split_day = city_for(mapping, split, key[0])
    vehicle_day = at.get('vehicle_day') or 'UNRESOLVED'
    return {'vehicle_day': vehicle_day, 'recording_id': key[0], 'city': city, 'city_status': status,
            'vehicle_day_split_mapping': split_day,
            'vehicle_day_mismatch': int(bool(split_day) and vehicle_day != 'UNRESOLVED' and split_day != vehicle_day)}


def train_windows(batch, attrs, starting_frame, mapping):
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
        s_ids = {str(t) for t in a['s_ids']}
        ns = set()
        for t in a['s_ids']:
            c = window_counts(hv, t)
            ns.add(c['N'])
            checks['targets_without_valid_history'] += int(not c['target_valid_history'])
            rows.append({'window_id': '%s|%d|%s' % (key[0], key[1], t), **attribute_row(key, attrs.get(key) or {}, mapping, POPULATION_SPLIT['train']),
                         'split': 'train', 'eligible': int(str(t) in s_ids), 'N': c['N'], 'exclusion_reason': '',
                         'batch_id': batch['batch_id'], 'scenario_id': a.get('scenario_id'), 'track_id': t,
                         'h_covered': 'unknown' if h is None else int((key[0], key[1], str(t)) in h),
                         'anchor_invalid_candidates': c['anchor_invalid_candidates'],
                         'target_valid_history': int(c['target_valid_history']), 'scene_padded': int(padded)})
        checks['scenes_with_unequal_target_N'] += int(len(ns) > 1)
    return rows, checks, {'expected_set_sha256': batch['expected_set']['sha256'], 'h_available': h is not None}


def dev_windows(dev, attrs, starting_frame, mapping):
    manifest = json.loads(bound(dev['scene_manifest'], 'dev scene manifest').read_text(encoding='utf-8'))
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in manifest['scenes']}
    with gzip.open(bound(dev['ego_list'], 'dev ego list'), 'rt', encoding='utf-8-sig', newline='') as h:
        listed = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in csv.DictReader(h)]
    listed_set = set(listed)
    h5 = None
    if dev.get('h5_identities'):
        doc = json.loads(bound(dev['h5_identities'], 'dev H5 identities').read_text(encoding='utf-8'))
        h5 = {(r[0], int(r[1])) for r in doc['identities']}
    out = {'dev_all_scoring_ego': [], 'dev_h5_ego': [] if h5 is not None else None}
    checks = {'scenes': 0, 'scenes_padded': 0, 'listed': len(listed), 'h5_available': h5 is not None,
              'h5_ego_on_list': None if h5 is None else len(h5 & listed_set),
              'h5_identities_not_on_list': None if h5 is None else len(h5 - listed_set)}
    for key in listed:
        scene = read_scene(scenes[key])
        hv, padded = history_validity(scene, starting_frame)
        checks['scenes'] += 1
        checks['scenes_padded'] += int(padded)
        sdc = str(scene['metadata']['sdc_id'])
        c = window_counts(hv, sdc)
        row = {'window_id': '%s|%d|%s' % (key[0], key[1], sdc), **attribute_row(key, attrs.get(key) or {}, mapping, POPULATION_SPLIT['dev']),
               'split': 'development_v2_full', 'eligible': int(key in listed_set), 'N': c['N'], 'exclusion_reason': '',
               'batch_id': 'dev-v1', 'scenario_id': scene['metadata']['scenario_id'], 'track_id': sdc,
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
             'target_valid_history', 'scene_padded', 'N', 'city', 'city_status', 'vehicle_day', 'vehicle_day_split_mapping']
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


def population_summary(rows):
    cities = {}
    for r in rows:
        cities[r['city']] = cities.get(r['city'], 0) + 1
    return {'windows': len(rows),
            'h_covered': {str(k): sum(1 for r in rows if str(r['h_covered']) == str(k)) for k in (1, 0, 'unknown')},
            'eligible': {str(k): sum(1 for r in rows if int(r['eligible']) == k) for k in (1, 0)},
            'city_counts': dict(sorted(cities.items())),
            'city_unresolved': sum(1 for r in rows if r['city'] == UNRESOLVED_CITY),
            'vehicle_day_unresolved': sum(1 for r in rows if r['vehicle_day'] == 'UNRESOLVED'),
            'vehicle_day_mismatch_vs_split_mapping': sum(int(r['vehicle_day_mismatch']) for r in rows),
            'anchor_invalid_candidates_total': sum(int(r['anchor_invalid_candidates']) for r in rows)}


def run(cfg, outdir):
    if cfg.get('template', {}).get('sha256') != TEMPLATE_SHA256:
        raise ValueError('window_manifest template is not the bound f4f7f0f5')
    header = bound(cfg['template'], 'window_manifest template').read_text(encoding='utf-8').strip().split(',')
    if header != TEMPLATE_COLUMNS:
        raise ValueError('template columns differ: %s' % header)
    if 'starting_frame' in cfg:
        raise ValueError('starting_frame must come only from the bound read config, not from the run config')
    starting_frame, starting_frame_source = read_starting_frame(cfg.get('read_config'))
    mapping = load_split_mapping(cfg.get('split_mapping'))
    outdir.mkdir(parents=True)
    attrs = load_attributes(cfg.get('anchor_attributes'))
    report = {'version': VERSION, 'status': 'DRAFT_NOT_FROZEN', 'eligible_semantics': ELIGIBLE_SEMANTICS,
              'starting_frame': starting_frame_source,
              'split_mapping': {k: {'path': v['path'], 'sha256': v['sha256'], 'recordings': len(mapping[k])}
                                for k, v in cfg['split_mapping'].items()},
              'populations': {}, 'batches': {}}
    train_rows = []
    for b in cfg.get('train_batches', []):
        rows, checks, meta = train_windows(b, attrs, starting_frame, mapping)
        train_rows += rows
        report['batches'][b['batch_id']] = {**checks, **meta, 'windows': len(rows)}
    pops = {}
    if train_rows:
        pops['train'] = train_rows
    if cfg.get('dev'):
        dev, checks = dev_windows(cfg['dev'], attrs, starting_frame, mapping)
        report['batches']['dev-v1'] = checks
        pops['dev_all_scoring_ego'] = dev['dev_all_scoring_ego']
        if dev['dev_h5_ego'] is not None:
            pops['dev_h5_ego'] = dev['dev_h5_ego']
        else:
            report['populations']['dev_h5_ego'] = 'not enumerated: no dev H5 identity set bound (dev batch pending)'
    for name, rows in pops.items():
        manifest, details = write_population(outdir, name, rows)
        report['populations'][name] = {
            **population_summary(rows),
            'manifest': {'path': str(manifest), 'sha256': sha_file(manifest)},
            'details': {'path': str(details), 'sha256': sha_file(details)},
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
