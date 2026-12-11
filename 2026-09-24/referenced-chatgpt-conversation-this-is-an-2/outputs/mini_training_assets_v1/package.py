"""Stage exact numeric cache contents and verify them again on the server."""
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
import shutil
import tarfile
import numpy as np
from .common import (array_record, check_panel, checked, create_output, digest,
                     exclusion_contract, load, require, save, sha, signed)
from .safe_cache import decode, inspect_row, read_rows


def stage(args):
    audit_path = Path(args.audit).expanduser().resolve()
    audit = checked(load(audit_path))
    contract, ref = exclusion_contract()
    require(audit['exclusion_contract'] == contract, 'Audit exclusion binding differs')
    path = Path(args.cache).expanduser().resolve()
    candidates = [c for c in audit['caches'] if Path(c['path']).resolve() == path]
    require(len(candidates) == 1, 'Choose one exact cache path from this audit')
    cache = candidates[0]
    require(cache['portable_samples_ready'], 'Cache failed numeric/identity/exclusion checks; inspect audit')
    require(sha(path) == cache['sha256'], 'Cache changed after audit')
    out = create_output(args.output, [audit_path.parent, path, audit['source_snapshot']['project']])
    bundle = out / 'bundle'
    bundle.mkdir()
    values, discarded = read_rows(path)
    require(len(values) == cache['rows_count'] == len(cache['rows']), 'Row count changed')
    rows = []
    for i, (value, saved) in enumerate(zip(values, cache['rows'])):
        if i == 0 or (i + 1) % 100 == 0:
            print('Stage exact numeric samples %s/%s' % (i + 1, len(values)), flush=True)
        value = decode(value, discarded)
        now = inspect_row(value, i)
        for key in ('index', 'scenario_token', 'iteration', 'timestamp_us', 'arrays', 'tensor_payload_sha256'):
            require(now[key] == saved[key], 'Cached sample changed: %s %s' % (i, key))
        require(saved['parent'] in contract['known_mini_parents'] and saved['parent'] not in contract['excluded_parents'],
                'Training sample parent is not eligible mini: ' + str(saved['parent']))
        rel = 'samples/%06d.npz' % i
        destination = bundle / rel
        destination.parent.mkdir(exist_ok=True)
        np.savez_compressed(destination, **{name: np.asarray(value[name]) for name in ('agents', 'matrix', 'labels')})
        rows.append(dict(saved, sample_file=rel, sample_file_sha256=sha(destination)))
    require(sha(path) == cache['sha256'], 'Cache changed while exporting')
    snapshot = audit['source_snapshot']
    for source in snapshot['files']:
        src = Path(source['path'])
        require(sha(src) == source['sha256'], 'Source/config changed after audit: ' + str(src))
        dst = bundle / 'source_snapshot' / source['relative']
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        require(sha(dst) == source['sha256'] and sha(src) == source['sha256'], 'Source changed during copy')
    # Weights already exist in confirmation_assets_v1; bind their identity here,
    # but do not ship an unreviewed optimizer or initialize a new model from them.
    for detail in snapshot['assets'].values():
        if detail['exists']:
            require(sha(detail['path']) == detail['sha256'], 'VAE/z asset changed after audit')
    shutil.copyfile(audit_path, bundle / 'audit.json')
    require(sha(audit_path) == sha(bundle / 'audit.json'), 'Audit changed during copy')
    save(bundle / 'samples.json', signed({'schema': 1, 'cache_path': str(path), 'cache_sha256': cache['sha256'],
                                         'samples': rows, 'cache_summary': cache['summary']}))
    filehashes = {p.relative_to(bundle).as_posix(): sha(p) for p in sorted(bundle.rglob('*')) if p.is_file()}
    manifest = signed({'schema': 1, 'protocol': 'controlled_seed_mini_numeric_assets_v1',
                'created_utc': datetime.now(timezone.utc).isoformat(),
                'sample_count': len(rows), 'parent_count': cache['summary']['parent_logs'],
                'exclusion_contract': contract, 'audit_signature': audit['signature'],
                'source_snapshot': snapshot, 'filehashes': filehashes,
                'iteration_and_anchor_complete': cache['anchor_identity_complete'],
                'selection_rule': 'One explicitly selected existing cache; all rows retained in original order.',
                'cache_identity_note': 'Missing iteration/timestamp stays null. Seed timestamp is not an extraction anchor.',
                'roles_assigned': False, 'training_ready': False,
                'training_gate': 'Review source/budget/cache semantics and fix a parent-disjoint training/development manifest before training.',
                'historical_checkpoint_sample_binding': 'unknown',
                'no_training_or_model_inference_performed': True})
    save(bundle / 'package_manifest.json', manifest)
    archive = out / 'mini_training_samples.tar.gz'
    temporary = archive.with_suffix('.gz.partial')
    with tarfile.open(temporary, 'w:gz') as tar:
        for p in sorted(bundle.rglob('*')):
            if p.is_file():
                tar.add(p, arcname=p.relative_to(bundle).as_posix(), recursive=False)
    temporary.replace(archive)
    summary = {'archive': str(archive), 'sha256': sha(archive), 'bytes': archive.stat().st_size,
               'samples': len(rows), 'parent_logs': cache['summary']['parent_logs'],
               'confirmation100_overlap': 0, 'missing_iteration': cache['summary']['missing_iteration'],
               'missing_anchor_timestamp': cache['summary']['missing_anchor_timestamp'],
               'training_ready': False, 'training_started': False}
    save(out / 'export_summary.json', summary)
    print('Archive: ' + str(archive), flush=True)
    print('SHA256: ' + summary['sha256'], flush=True)
    print('Samples staged; no split assigned and no training started.', flush=True)
    return summary


def member_path(value):
    require('\\' not in value and ':' not in value, 'Unsafe archive member name')
    p = PurePosixPath(value)
    require(not p.is_absolute() and value == p.as_posix() and all(x not in ('..', '.', '') for x in p.parts),
            'Unsafe archive member path: ' + value)
    require(bool(p.parts), 'Empty archive member name')
    return p


def verify(args):
    archive = Path(args.archive).expanduser().resolve()
    print('Verify archive SHA256: ' + str(archive), flush=True)
    require(sha(archive) == args.sha256.lower(), 'Downloaded/uploaded archive hash mismatch')
    panel = check_panel(args.panel)
    contract, ref = exclusion_contract()
    out = create_output(args.output, [archive, Path(args.panel).parent])
    with tarfile.open(archive, 'r:gz') as tar:
        members = tar.getmembers()
        require(len(members) == len({m.name for m in members}), 'Duplicate archive names')
        require(sum(m.size for m in members) <= 8 * 1024 ** 3, 'Unexpected sample archive size exceeds 8 GiB')
        for item in members:
            member_path(item.name)
            require(item.isfile(), 'Only regular files are permitted; links/directories rejected')
        for item in members:
            dest = out.joinpath(*member_path(item.name).parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(item) as stream, dest.open('xb') as target:
                shutil.copyfileobj(stream, target)
    manifest = checked(load(out / 'package_manifest.json'))
    require(manifest['protocol'] == 'controlled_seed_mini_numeric_assets_v1', 'Wrong sample protocol')
    require(manifest['exclusion_contract'] == contract, 'Export excluded parents differ')
    expected_files = set(manifest['filehashes']) | {'package_manifest.json'}
    require({p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()} == expected_files,
            'Export file inventory differs')
    for name, fingerprint in manifest['filehashes'].items():
        member_path(name)
        require(sha(out / name) == fingerprint, 'Export file missing or changed: ' + name)
    audit = checked(load(out / 'audit.json'))
    require(audit['signature'] == manifest['audit_signature'] and audit['exclusion_contract'] == contract,
            'Audit binding differs')
    samples = checked(load(out / 'samples.json'))
    matches = [c for c in audit['caches'] if c.get('sha256') == samples['cache_sha256']
               and c['path'] == samples['cache_path']]
    require(len(matches) == 1 and matches[0]['portable_samples_ready'], 'Selected cache audit not eligible')
    original = matches[0]['rows']
    require(len(samples['samples']) == len(original) == manifest['sample_count'], 'Sample count mismatch')
    sample_files = set()
    for i, (row, before) in enumerate(zip(samples['samples'], original)):
        if i == 0 or (i + 1) % 100 == 0:
            print('Server numeric verification %s/%s' % (i + 1, len(original)), flush=True)
        require({k: v for k, v in row.items() if k not in ('sample_file', 'sample_file_sha256')} == before,
                'Sample identity/audit record differs')
        group = row['parent']
        require(group in contract['known_mini_parents'] and group not in contract['excluded_parents'],
                'Excluded or non-mini training parent: ' + str(group))
        name = row['sample_file']
        member_path(name)
        require(name.startswith('samples/') and name not in sample_files, 'Duplicate/invalid sample file')
        sample_files.add(name)
        require(sha(out / name) == row['sample_file_sha256'], 'Sample file hash differs')
        with np.load(out / name, allow_pickle=False) as arr:
            require(set(arr.files) == {'agents', 'matrix', 'labels'}, 'Unexpected numeric payload keys')
            for field in arr.files:
                require(array_record(arr[field]) == row['arrays'][field], 'Numeric sample changed: ' + field)
    require(sample_files == {name for name in manifest['filehashes'] if name.startswith('samples/')},
            'Sample-file inventory differs')
    groups = {x['parent'] for x in samples['samples']}
    require(len(groups) == manifest['parent_count'], 'Parent count differs')
    require(manifest['training_ready'] is False and manifest['roles_assigned'] is False,
            'Sample staging must not claim an approved training contract')
    result = {'verified_samples': len(original), 'verified_mini_parents': len(groups),
              'confirmation_parent_overlap': len(groups & {x['group'] for x in panel['entries']}),
              'archive_sha256': args.sha256.lower(), 'manifest_signature': manifest['signature'],
              'missing_iteration': samples['cache_summary']['missing_iteration'],
              'missing_anchor_timestamp': samples['cache_summary']['missing_anchor_timestamp'],
              'training_ready': False, 'training_started': False}
    save(out / 'verification.json', signed(result))
    print('Server sample verification passed: %s samples / %s mini parents / zero confirmation-parent overlap.' %
          (len(original), len(groups)), flush=True)
    print('Verification: ' + str(out / 'verification.json'), flush=True)
    return result
