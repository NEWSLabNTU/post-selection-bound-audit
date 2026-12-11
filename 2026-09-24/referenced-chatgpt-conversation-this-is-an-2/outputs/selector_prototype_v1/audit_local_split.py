"""Read-only inventory of current caches; never constructs datasets or runs a model.

Run only on your own trusted project: Python pickle can execute code.
Current artifacts cannot establish which files a historical checkpoint used.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import pickle
import re
import sqlite3
import zlib
import numpy as np


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def recording(name):
    name = str(name).replace('\\', '/').rsplit('/', 1)[-1]
    if name.endswith('.db'):
        name = name[:-3]
    m = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?', name)
    if not m:
        raise ValueError('Unrecognized recording: ' + name)
    return m.group(1)


def tok(value):
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).hex()
    value = str(value).lower()
    bytes.fromhex(value)
    return value


def traj_hash(value):
    a = np.asarray(value, dtype='<f4')
    if a.ndim != 2 or a.shape[1] < 2 or not np.isfinite(a).all():
        raise ValueError('Invalid trajectory')
    a = np.ascontiguousarray(a[:, :2])
    return hashlib.sha256(str(a.shape).encode() + a.tobytes()).hexdigest()


def read_cache(path):
    # Do not call NuplanDataset: it can rebuild caches or replace corrupt entries.
    with path.open('rb') as f:
        data = pickle.load(f)
    if not isinstance(data, (list, tuple)):
        raise ValueError('Expected list of mappings/compressed mappings')
    rows = []
    for index, item in enumerate(data):
        if isinstance(item, (bytes, bytearray)):
            item = pickle.loads(zlib.decompress(item))
        if not isinstance(item, dict):
            raise ValueError('Invalid mapping at index ' + str(index))
        token = item.get('token', item.get('scenario_token'))
        if token is None:
            raise ValueError('Missing scenario token at index ' + str(index))
        rows.append(dict(index=index, scenario_token=tok(token),
                         iteration=None if item.get('iteration') is None else int(item['iteration']),
                         timestamp_us=None if item.get('timestamp_us') is None else int(item['timestamp_us']),
                         trajectory_sha256=traj_hash(item['labels'])))
    return rows


def scan_dbs(root, tokens):
    inventory, matches = [], {}
    files = sorted(root.rglob('*.db'))
    if not files:
        raise ValueError('No .db files found')
    for db in files:
        print('Read-only DB inventory:', db.name, flush=True)
        conn = sqlite3.connect(db.resolve().as_uri() + '?mode=ro', uri=True)
        try:
            conn.execute('PRAGMA query_only=ON')
            logs = list(conn.execute('SELECT logfile FROM log'))
            if len(logs) != 1:
                raise ValueError('Expected one log per DB: ' + str(db))
            name = str(logs[0][0]); group = recording(name)
            inventory.append(dict(database=str(db), logfile=name, recording=group))
            for start in range(0, len(tokens), 400):
                batch = tokens[start:start + 400]
                query = 'SELECT token FROM lidar_pc WHERE token IN (' + ','.join('?' for _ in batch) + ')'
                for (token,) in conn.execute(query, [bytes.fromhex(t) for t in batch]):
                    key = tok(token)
                    if key in matches and matches[key] != group:
                        raise ValueError('Token maps to multiple recordings: ' + key)
                    matches[key] = group
        finally:
            conn.close()
    return inventory, matches


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', default='.')
    p.add_argument('--data-root', required=True)
    p.add_argument('--audit', default='diagnostic_level3e_audit_v1_2/audit.json')
    p.add_argument('--output', default='diagnostic_split_audit_v1')
    args = p.parse_args()
    root = Path(args.project).resolve()
    def local(v):
        x = Path(v)
        return x if x.is_absolute() else root / x
    out = local(args.output)
    if out.exists():
        raise FileExistsError('Choose a new output directory: ' + str(out))
    auditpath = local(args.audit)
    audit = json.loads(auditpath.read_text(encoding='utf-8'))
    old = audit['scene_log_mapping']  # all 265, not only the 221 probe-eligible scenes
    oldgroups = {recording(v['logfile']) for v in old.values()}
    caches = []
    cachepaths = sorted(root.rglob('ex_list_nuplan_*.pkl'))
    if not cachepaths:
        print('WARNING: No caches found; absence is not evidence of non-use.', flush=True)
    tokens = set(old)
    for path in cachepaths:
        entry = dict(path=str(path.relative_to(root)), sha256=sha(path),
                     mode=path.stem.removeprefix('ex_list_nuplan_'),
                     mtime_ns=path.stat().st_mtime_ns)
        try:
            rows = read_cache(path)
            entry['rows'] = rows
            tokens.update(r['scenario_token'] for r in rows)
            entry['status'] = 'read'
        except Exception as e:
            entry.update(status='unreadable', error=f'{type(e).__name__}: {e}')
        caches.append(entry)
    inventory, matches = scan_dbs(Path(args.data_root), sorted(tokens))
    usedgroups = set(oldgroups)
    for c in caches:
        if c['status'] != 'read':
            continue
        for row in c['rows']:
            row['recording'] = matches.get(row['scenario_token'])
        ts = {r['scenario_token'] for r in c['rows']}
        gs = {r['recording'] for r in c['rows'] if r['recording'] is not None}
        usedgroups.update(gs)
        c.update(count=len(c['rows']), unique_scenario_tokens=len(ts),
                 recording_count=len(gs), unresolved_tokens=sorted(ts - matches.keys()),
                 old_diagnostic_token_overlap=len(ts & old.keys()),
                 old_diagnostic_recording_overlap=len(gs & oldgroups))
    comparisons = []
    good = [c for c in caches if c['status'] == 'read']
    for ai, a in enumerate(good):
        for b in good[ai + 1:]:
            ta = {r['scenario_token'] for r in a['rows']}
            tb = {r['scenario_token'] for r in b['rows']}
            ga = {r['recording'] for r in a['rows'] if r['recording']}
            gb = {r['recording'] for r in b['rows'] if r['recording']}
            comparisons.append(dict(a=a['path'], b=b['path'],
                                     shared_scenario_tokens=sorted(ta & tb),
                                     shared_recordings=sorted(ga & gb)))
    vae = []
    for path in sorted((root / 'traj_data').glob('*.npy')):
        entry = dict(path=str(path.relative_to(root)), sha256=sha(path))
        try:
            arr = np.load(path, mmap_mode='r', allow_pickle=False)
            entry['shape'] = list(arr.shape)
            if arr.ndim != 3 or arr.shape[2] < 2:
                entry['status'] = 'not_a_trajectory_array'
            else:
                hashes = {traj_hash(t) for t in arr}
                entry.update(status='trajectory_array', cache_label_matches={
                    c['path']: sum(r['trajectory_sha256'] in hashes for r in c['rows']) for c in good})
        except Exception as e:
            entry.update(status='unreadable', error=f'{type(e).__name__}: {e}')
        vae.append(entry)
    source_paths = ['train_wf.py', 'train_VAE.py', 'Wayformer/wf_dataset.py',
                    'Wayformer/wayformer_config.py', 'utils/common_utils.py']
    sources = {s: dict(sha256=sha(root / s), text=(root / s).read_text(encoding='utf-8'))
               for s in source_paths if (root / s).exists()}
    for path in list((root / 'config').glob('*.json')) + list((root / 'output/wayformer.skill_only/version_3').rglob('hparams.yaml')):
        sources[str(path.relative_to(root))] = dict(sha256=sha(path), text=path.read_text(encoding='utf-8'))
    artifacts = []
    paths = list((root / 'output/wayformer.skill_only/version_3').rglob('*.ckpt'))
    paths += list((root / 'output/wayformer.skill_only/version_3').rglob('hparams.yaml'))
    paths += list((root / 'pth').glob('*.pth'))
    paths += [root / 'z_stats.pt']
    for path in paths:
        if path.is_file():
            artifacts.append(dict(path=str(path.relative_to(root)), bytes=path.stat().st_size,
                                  sha256=sha(path)))
    unresolved = sorted(tokens - matches.keys())
    allgroups = {x['recording'] for x in inventory}
    candidates = sorted(allgroups - usedgroups)
    summary = dict(status='inventory_only_not_historical_provenance_certification',
                   existing_diagnostic_scenes=len(old), existing_diagnostic_recordings=len(oldgroups),
                   database_files=len(inventory), database_recordings=len(allgroups),
                   cache_files=len(caches), unreadable_cache_files=sum(c['status'] != 'read' for c in caches),
                   unresolved_token_count=len(unresolved),
                   candidate_recordings_absent_from_observed_caches_and_diagnostics=len(candidates),
                   certified_clean_test_recordings=None,
                   note='Candidates are NOT approved test data. Historical predictor/VAE/z_stats usage remains unknown; missing train cache is not a negative match.')
    payload = dict(summary=summary, script_sha256=sha(__file__), audit_sha256=sha(auditpath),
                   caches=caches, cache_pair_overlaps=comparisons, database_inventory=inventory,
                   old_diagnostic_recordings=sorted(oldgroups), unresolved_tokens=unresolved,
                   candidate_recordings_NOT_CERTIFIED=candidates, vae_trajectory_arrays=vae,
                   artifact_inventory=artifacts, source_snapshot=sources,
                   limitations=['Only current files inventoried, not reconstructed historical manifests.',
                                'Cache search is restricted to --project. External cache paths in config require a separate inventory.',
                                'Token overlap is scenario-seed overlap; iteration anchors can differ.',
                                'Trajectory equality can occur for different scenes (e.g. stationary ego); it does not prove sample identity or checkpoint training exposure.',
                                'No negative claim about VAE exposure if arrays lack token provenance.',
                                'Recording groups prevent same-recording cross-split; they do not certify disjoint routes, locations or backbone pretraining.'])
    out.mkdir(parents=True)
    (out / 'split_audit.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print('Saved:', out / 'split_audit.json')
    print('No dataset extraction, training or model inference performed.')


if __name__ == '__main__':
    main()
