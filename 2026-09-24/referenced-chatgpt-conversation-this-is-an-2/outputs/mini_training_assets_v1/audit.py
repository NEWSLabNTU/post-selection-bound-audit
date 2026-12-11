"""Inspect samples, native source text and read-only mini SQLite identities."""
import ast
from collections import Counter, defaultdict
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from .common import create_output, digest, exclusion_contract, load, parent, require, save, sha, signed, token
from .safe_cache import decode, inspect_row, read_rows


def native_snapshot(project, reference):
    print('Source text snapshot: ' + str(project), flush=True)
    paths = list(project.glob('*.py'))
    for directory in ('Wayformer', 'utils'):
        paths.extend((project / directory).rglob('*.py'))
    paths.extend((project / 'config').glob('*.json'))
    records = []
    for p in sorted(set(paths)):
        require(not p.is_symlink(), 'Source symlink not allowed: ' + str(p))
        records.append({'path': str(p), 'relative': p.relative_to(project).as_posix(),
                        'bytes': p.stat().st_size, 'sha256': sha(p)})
    expected = reference['skillformer_v3_source_sha256']
    by_relative = {x['relative']: x['sha256'] for x in records}
    # diagnostics modules need not be shipped for training; verify those too if present.
    mismatch = []
    for name, fingerprint in expected.items():
        path = project / name
        if not path.is_file() or sha(path) != fingerprint:
            mismatch.append(name)
    defaults = {}
    cp = project / 'Wayformer' / 'wayformer_config.py'
    if cp.is_file():
        tree = ast.parse(cp.read_text(encoding='utf-8-sig'))
        for item in tree.body:
            if isinstance(item, ast.ClassDef) and item.name == 'config':
                for node in item.body:
                    names = [t.id for t in node.targets if isinstance(t, ast.Name)] if isinstance(node, ast.Assign) else ([node.target.id] if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) else [])
                    for name in names:
                        try:
                            defaults[name] = ast.literal_eval(node.value)
                        except (ValueError, TypeError):
                            pass
    vae = project / 'pth' / 'trajectory_vae_8d_best.pth'
    stats = project / 'z_stats.pt'
    assets = {name: {'path': str(path), 'exists': path.is_file(),
                      'sha256': sha(path) if path.is_file() else None}
              for name, path in [('frozen_vae', vae), ('z_stats_current_file', stats)]}
    assets['frozen_vae']['matches_frozen_v3'] = assets['frozen_vae']['sha256'] == reference['frozen_vae_sha256']
    return {'project': str(project), 'files': records, 'literal_config_defaults': defaults,
            'frozen_v3_source_match': not mismatch, 'source_mismatch': mismatch,
            'assets': assets, 'native_modules_imported': False}


def locate(project, explicit):
    roots = [project, Path('/home/thsxw/real-Skillformer'),
             Path('/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master')]
    paths = set(Path(p).expanduser().resolve() for p in explicit)
    for root in roots:
        for directory in ('config', 'temp_config'):
            paths.update(p.resolve() for p in (root / directory).glob('ex_list_nuplan_*.pkl'))
    return sorted(paths)


def inspect_cache(path):
    report = {'path': str(path), 'rows': [], 'issues': [], 'historical_checkpoint_binding': 'unknown'}
    print('Cache hash/decode: ' + str(path), flush=True)
    if not path.is_file():
        report.update(status='missing', rows_count=0, sha256=None)
        return report
    before = sha(path)
    report.update(sha256=before, bytes=path.stat().st_size)
    try:
        values, discarded = read_rows(path)
        report['rows_count'] = len(values)
        for i, value in enumerate(values):
            if i == 0 or (i + 1) % 100 == 0:
                print('  samples %s/%s' % (i + 1, len(values)), flush=True)
            try:
                report['rows'].append(inspect_row(decode(value, discarded), i))
            except Exception as e:
                report['issues'].append({'index': i, 'error': type(e).__name__ + ': ' + str(e)})
        report['discarded_map_types'] = sorted(discarded)
        report['status'] = 'decoded' if not report['issues'] else 'invalid_samples'
    except Exception as e:
        report.update(status='unreadable', rows_count=0)
        report['issues'].append({'error': type(e).__name__ + ': ' + str(e)})
    require(sha(path) == before, 'Cache changed during audit: ' + str(path))
    return report


def scan_database(path, wanted):
    before = (path.stat().st_size, path.stat().st_mtime_ns)
    rec, found = {'path': str(path), 'bytes': before[0], 'status': 'read'}, {}
    with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)) as db:
        db.execute('PRAGMA query_only=ON')
        logs = db.execute('SELECT token,logfile FROM log').fetchall()
        require(len(logs) == 1, 'Expected one log per database')
        logtoken, logfile = logs[0]
        group = parent(logfile)
        rec.update(logfile=logfile, parent=group, log_token=token(logtoken))
        for start in range(0, len(wanted), 400):
            batch = wanted[start:start + 400]
            marks = ','.join('?' for _ in batch)
            for key, stamp in db.execute('SELECT token,timestamp FROM lidar_pc WHERE token IN (' + marks + ')',
                                        [bytes.fromhex(x) for x in batch]):
                found[token(key)] = {'parent': group, 'seed_timestamp_us': int(stamp),
                                     'database': str(path), 'logfile': logfile}
    require(before == (path.stat().st_size, path.stat().st_mtime_ns), 'Database changed during audit')
    rec['queried_identity_sha256'] = digest(found)
    return rec, found


def bind_samples(caches, mapping, allowed, excluded):
    for cache in caches:
        identities = defaultdict(list)
        conflicts = []
        for row in cache['rows']:
            key = row['scenario_token']
            match = mapping.get(key)
            row['parent'] = match['parent'] if match else None
            row['db_matches'] = match['matches'] if match else []
            row['seed_timestamp_us'] = match['seed_timestamp_us'] if match else None
            row['anchor_status'] = 'saved_not_equated_with_seed' if row['timestamp_us'] is not None else 'not_saved_unknown'
            row['sample_id'] = digest({'cache_sha256': cache['sha256'], 'index': row['index'],
                                       'token': key, 'iteration': row['iteration'], 'timestamp_us': row['timestamp_us'],
                                       'tensor_payload_sha256': row['tensor_payload_sha256']})
            identities[(key, row['iteration'], row['timestamp_us'])].append(row)
        exact_duplicates = 0
        for identity, rows in identities.items():
            if len(rows) > 1:
                if len({x['tensor_payload_sha256'] for x in rows}) > 1:
                    conflicts.append({'identity': list(identity), 'indices': [x['index'] for x in rows]})
                else:
                    exact_duplicates += len(rows) - 1
        groups = sorted({x['parent'] for x in cache['rows'] if x['parent']})
        s = {'decoded_samples': len(cache['rows']), 'parent_logs': len(groups), 'parents': groups,
             'unresolved_samples': sum(x['parent'] is None for x in cache['rows']),
             'non_mini_parents': sorted(set(groups) - allowed),
             'confirmation100_parent_overlap': sorted(set(groups) & excluded),
             'missing_iteration': sum(x['iteration'] is None for x in cache['rows']),
             'missing_anchor_timestamp': sum(x['timestamp_us'] is None for x in cache['rows']),
             'agents_shape_counts': dict(Counter(str(x['arrays']['agents']['shape']) for x in cache['rows'])),
             'labels_shape_counts': dict(Counter(str(x['arrays']['labels']['shape']) for x in cache['rows'])),
             'matrix_shape_counts': dict(Counter(str(x['arrays']['matrix']['shape']) for x in cache['rows'])),
             'exact_duplicate_rows_retained': exact_duplicates, 'conflicting_identity_rows': conflicts}
        ready = (cache['status'] == 'decoded' and len(cache['rows']) == cache['rows_count']
                 and not s['unresolved_samples'] and not s['non_mini_parents']
                 and not s['confirmation100_parent_overlap'] and not conflicts)
        cache.update(summary=s, portable_samples_ready=ready,
                     anchor_identity_complete=not s['missing_iteration'] and not s['missing_anchor_timestamp'],
                     training_ready=False)
        print('Cache audited: %s | %s samples | %s parents | numeric staging %s | missing anchors %s' %
              (cache['path'], len(cache['rows']), len(groups), ready, s['missing_anchor_timestamp']), flush=True)


def audit(args):
    project = Path(args.project).expanduser().resolve()
    root = Path(args.data_root).expanduser().resolve()
    require(project.is_dir() and root.is_dir(), 'Project/mini database directory missing')
    contract, reference = exclusion_contract()
    paths = locate(project, args.cache)
    require(paths, 'No cache found in configured directories; pass --cache explicitly')
    out = create_output(args.output, [project, root] + paths)
    print('Mini sample audit starting; no GPU, model inference, or training.', flush=True)
    source = native_snapshot(project, reference)
    caches = [inspect_cache(p) for p in paths]
    wanted = sorted({r['scenario_token'] for c in caches for r in c['rows']})
    files = sorted(root.rglob('*.db'))
    require(files, 'No mini .db files found')
    inventory, mapping, problems = [], {}, []
    for i, path in enumerate(files):
        print('Read-only mini DB %s/%s: %s' % (i + 1, len(files), path.name), flush=True)
        try:
            require(not path.is_symlink(), 'Database symlink not allowed')
            rec, found = scan_database(path, wanted)
        except Exception as e:
            problems.append({'path': str(path), 'error': type(e).__name__ + ': ' + str(e)})
            continue
        inventory.append(rec)
        for key, row in found.items():
            old = mapping.get(key)
            if old:
                require(old['parent'] == row['parent'] and old['seed_timestamp_us'] == row['seed_timestamp_us'],
                        'Scenario seed maps to conflicting parent/timestamp: ' + key)
                old['matches'].append(row)
            else:
                mapping[key] = {'parent': row['parent'], 'seed_timestamp_us': row['seed_timestamp_us'], 'matches': [row]}
    allowed = set(contract['known_mini_parents'])
    excluded = set(contract['excluded_parents'])
    observed = {x['parent'] for x in inventory}
    require(not (observed - allowed), 'Supplied mini DB root contains unexpected non-mini parents')
    bind_samples(caches, mapping, allowed, excluded)
    overlaps = []
    for i, a in enumerate(caches):
        for b in caches[i + 1:]:
            ag, bg = set(a.get('summary', {}).get('parents', [])), set(b.get('summary', {}).get('parents', []))
            at = {x['scenario_token'] for x in a['rows']}
            bt = {x['scenario_token'] for x in b['rows']}
            overlaps.append({'left': a['path'], 'right': b['path'], 'same_bytes': bool(a['sha256']) and a['sha256'] == b['sha256'],
                             'shared_parent_logs': len(ag & bg), 'shared_scene_tokens': len(at & bt)})
    summary = {'cache_files': len(caches), 'valid_numeric_staging_candidates': sum(c.get('portable_samples_ready', False) for c in caches),
               'database_files_scanned': len(inventory), 'mini_parent_logs_seen': len(observed),
               'database_inspection_issues': len(problems), 'confirmation_excluded_parents': 100,
               'frozen_v3_source_match': source['frozen_v3_source_match'],
               'frozen_vae_match': source['assets']['frozen_vae']['matches_frozen_v3'],
               'training_started': False, 'training_ready': False}
    record = signed({'schema': 1, 'protocol': 'controlled_seed_mini_sample_audit_v1',
              'created_utc': datetime.now(timezone.utc).isoformat(), 'summary': summary,
              'exclusion_contract': contract, 'source_snapshot': source,
              'caches': caches, 'cache_pair_overlap_counts': overlaps,
              'database_root': str(root), 'database_inventory': inventory, 'database_issues': problems,
              'identity_boundary': 'Numeric samples and scene-seed parent mapping are audited. Missing anchors stay unknown. Cache contents do not prove historical checkpoint exposure.',
              'training_gate': 'No native budget/loss/split/training contract has been approved or executed by this tool.'})
    save(out / 'audit.json', record)
    save(out / 'summary.json', summary)
    print('Audit: ' + str(out / 'audit.json'), flush=True)
    print('No cache merging, sample replacement, model inference, or training performed.', flush=True)
    return record
