"""Transfer prepared Val100 to another /root/autodl-tmp without changing contracts."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
import tarfile

BASE = Path('/root/autodl-tmp')
PREPARED = BASE/'skill_future_selector_workspace_v1'
EXPORT = BASE/'skill_selector_transfer_export_v1'
RECEIVED = BASE/'skill_selector_transfer_received_v1'
MODEL = 'skillformer_seed_20261003'
PACKAGES = ('skill_future_selector_v1', 'val_r2_three_seed_v1',
            'new_log_seed_confirmation_v1', 'confirmation_experiment_v1')
ALLOWED = (*PACKAGES, 'skill_future_selector_workspace_v1',
           'val_r2_three_seed_workspace_v1', 'new_log_seed_workspace_v1',
           'confirmation_workspace_v1', 'confirmation_assets_v1')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix+'.partial')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    temp.replace(path)


def safe_relative(name):
    p = PurePosixPath(name)
    require(name and '\\' not in name and ':' not in name and not p.is_absolute()
            and p.as_posix() == name and all(x not in ('.', '..') for x in p.parts),
            'Unsafe bundle path: '+name)
    require(p.parts[0] in ALLOWED, 'Target outside experiment allowlist: '+name)
    require(not any(x in ('envs', '.git', '__pycache__') for x in p.parts)
            and p.suffix != '.db', 'Excluded database/environment/cache: '+name)
    return p


def target_path(base, name):
    p = safe_relative(name)
    target = Path(base).joinpath(*p.parts)
    # Reject existing symlink components: never follow them into other checkouts.
    current = Path(base)
    for part in p.parts:
        current = current/part
        require(not current.is_symlink(), 'Symlink target requires separate review: '+str(current))
    resolved = target.resolve()
    require(Path(base).resolve() in resolved.parents, 'Bundle target escapes base')
    return target


def same_layout(path, expected):
    require(Path(path).resolve() == Path(expected), 'Expected frozen location: '+str(expected))


def modules():
    sys.path.insert(0, str(BASE))
    sys.path.insert(0, str(BASE/'confirmation_experiment_v1'))
    data = importlib.import_module('skill_future_selector_v1.data')
    old = importlib.import_module('val_r2_three_seed_v1.workflow')
    for module, package in ((data, 'skill_future_selector_v1'), (old, 'val_r2_three_seed_v1')):
        require(Path(module.__file__).resolve().parent == BASE/package, 'Wrong experiment package imported')
    return data, old


def bound_inputs():
    data, old = modules()
    c = data.verified(PREPARED)
    same_layout(c['reference'], BASE/'val_r2_three_seed_workspace_v1')
    oc, panel, models = old.verify(c['reference'])
    require(c['model']['id'] == MODEL and len(c['entries']) == 100, 'Wrong selector model/panel')
    require(c['entries'] == panel['entries'] and c['panel_signature'] == panel['signature'],
            'Prepared/reference panels differ')
    require(c['model'] == next(s for s in models['models'] if s['id'] == MODEL),
            'Prepared model differs from frozen deployment')
    prepared = read(PREPARED/'prepared.json')
    scene_ids = [s['scene_id'] for s in prepared['scenes']]
    require(len(scene_ids) == len(set(scene_ids)) == 100
            and set(scene_ids) == {e['scene_id'] for e in panel['entries']},
            'Prepared scene identity/coverage differs')
    for scene in prepared['scenes']:
        require(read(PREPARED/'prepared'/scene['scene_id']/'complete.json') == scene,
                'Prepared completion record differs: '+scene['scene_id'])
    return c, oc, panel


def export_bundle():
    require(not EXPORT.exists(), 'Export directory exists; preserve it')
    c, oc, panel = bound_inputs()
    sources = {}

    def add(path):
        path = Path(path)
        require(path.is_file() and not path.is_symlink(), 'Missing/nonordinary source: '+str(path))
        resolved = path.resolve()
        require(BASE.resolve() in resolved.parents, 'Source outside frozen base: '+str(path))
        name = resolved.relative_to(BASE.resolve()).as_posix()
        safe_relative(name)
        if name not in sources:
            sources[name] = dict(sha256=sha(path), bytes=path.stat().st_size)

    def tree(path, sdk=False):
        path = Path(path)
        require(path.is_dir() and not path.is_symlink(), 'Missing/nonordinary source directory: '+str(path))
        for p in sorted(path.rglob('*')):
            if not p.is_file() or any(x in ('__pycache__', '.git') for x in p.relative_to(path).parts):
                continue
            if p.suffix == '.db':
                # SDKs can contain tiny database test fixtures; GPU prediction
                # does not need them, and no database belongs in this bundle.
                continue
            # Editable-install packaging records may differ between machines;
            # preserve the target records and retain SDK source/setup files.
            if sdk and any(x.endswith('.egg-info') for x in p.relative_to(path).parts):
                continue
            require(not p.is_symlink(), 'Source symlink needs separate review: '+str(p))
            add(p)

    for name in ('protocol.json', 'prepared.json'):
        add(PREPARED/name)
    prepared = read(PREPARED/'prepared.json')
    for scene in prepared['scenes']:
        folder = PREPARED/'prepared'/scene['scene_id']
        add(folder/'complete.json')
        for name in scene['files']:
            add(folder/name)
    # Do not transfer fitted models, smoke gates, logs or incomplete runs.
    require(not any((PREPARED/p).exists() for p in ('fit_complete.json', 'smoke/gate.json')),
            'Source already entered GPU stages; preserve this run and review migration separately')
    for package in PACKAGES:
        tree(BASE/package)
    reference = Path(c['reference'])
    for name in ('contract.json', 'models.json'):
        add(reference/name)
    ref = read(reference/'r1_reference/manifest.json')
    add(reference/'r1_reference/manifest.json')
    for name in ref['files']:
        add(reference/'r1_reference'/name)
    add(oc['panel'])
    for e in panel['entries']:
        pool = Path(oc['pools'])/(e['scene_id']+'.npz')
        add(pool)
        add(pool.with_suffix('.json'))
    newroot = Path(oc['new_logs'])
    same_layout(newroot, BASE/'new_log_seed_workspace_v1')
    nc = read(newroot/'contract.json')
    for name in ('contract.json', 'models.json', 'candidate_plan.json'):
        add(newroot/name)
    received = newroot/'received'
    nm = read(received/'export_manifest.json')
    add(received/'export_manifest.json')
    for name in nm['files']:
        add(received/name)
    same_layout(nc['previous'], BASE/'confirmation_workspace_v1')
    for name in nc['previous_files']:
        add(Path(nc['previous'])/name)
    for spec in read(newroot/'models.json')['models']:
        for field in ('checkpoint', 'vae_weights', 'z_stats', 'z_stats_source_file'):
            if spec.get(field):
                add(spec[field])
    same_layout(c['model']['project_root'], BASE/'confirmation_assets_v1/projects/skillformer')
    tree(c['model']['project_root'])
    # The SDK must import from the same existing editable-install path.
    tree(BASE/'confirmation_assets_v1/nuplan-devkit', sdk=True)
    total = sum(v['bytes'] for v in sources.values())
    require(total < 10*1024**3, 'Unexpected bundle >10 GiB; inspect before transferring')
    require(shutil.disk_usage(BASE).free > total+2*1024**3, 'Not enough export disk space')
    manifest = dict(schema=1, kind='same_path_prepared_val100_gpu_transfer_v1',
                    selector_protocol_signature=c['signature'], model=MODEL,
                    files=sources, unpacked_bytes=total, source_root=str(BASE),
                    omitted='Raw nuPlan DBs, maps, r2 matrices/partials, environments and earlier experiment logs',
                    preserved='Original selector protocol, splits, code, labels, weights, reference binding and replay gates')
    EXPORT.mkdir()
    archive = EXPORT/'selector_gpu_inputs.tar.gz'
    temp = EXPORT/'selector_gpu_inputs.tar.gz.partial'
    manifest_path = EXPORT/'transfer_manifest.json'
    write(manifest_path, manifest)
    with tarfile.open(temp, 'w:gz') as f:
        f.add(manifest_path, arcname='transfer_manifest.json', recursive=False)
        for index, (name, record) in enumerate(sorted(sources.items()), 1):
            source = BASE/name
            require(sha(source) == record['sha256'], 'Source changed during export: '+name)
            f.add(source, arcname='payload/'+name, recursive=False)
            require(sha(source) == record['sha256'], 'Source changed while reading: '+name)
            if index == 1 or index % 500 == 0:
                print('Export files %d/%d' % (index, len(sources)), flush=True)
    temp.replace(archive)
    receipt = dict(kind=manifest['kind'], archive_name=archive.name,
                   archive_sha256=sha(archive), manifest_sha256=sha(manifest_path),
                   files=len(sources), unpacked_bytes=total,
                   selector_protocol_signature=c['signature'])
    write(EXPORT/'transfer_receipt.json', receipt)
    print('CPU export complete; no GPU training or r2 inference.', flush=True)
    print('Archive:', archive, flush=True)
    print('Receipt:', EXPORT/'transfer_receipt.json', flush=True)
    print('Compressed MiB: %.2f | unpacked MiB: %.2f' %
          (archive.stat().st_size/1024**2, total/1024**2), flush=True)
    print('SHA256:', receipt['archive_sha256'], flush=True)


def validate_members(archive, manifest):
    records = manifest['files']
    require(manifest.get('schema') == 1 and manifest.get('kind') ==
            'same_path_prepared_val100_gpu_transfer_v1' and manifest.get('model') == MODEL,
            'Wrong transfer kind/model')
    members = archive.getmembers()
    names = [m.name for m in members]
    require(len(names) == len(set(names)) and all(m.isfile() for m in members),
            'Duplicate/nonordinary archive member')
    require(set(names) == {'transfer_manifest.json'} | {'payload/'+n for n in records},
            'Archive/file manifest mismatch')
    for name, record in records.items():
        safe_relative(name)
        require(record['bytes'] >= 0 and len(record['sha256']) == 64, 'Invalid file record')
        require(archive.getmember('payload/'+name).size == record['bytes'], 'Wrong declared file size')
    require(sum(r['bytes'] for r in records.values()) == manifest['unpacked_bytes']
            and manifest['unpacked_bytes'] < 10*1024**3, 'Invalid/unexpected unpacked size')


def preflight_targets(base, records):
    missing = []
    for name, record in records.items():
        target = target_path(base, name)
        require(not target.exists() or target.is_file(), 'Destination is not a file: '+str(target))
        if target.exists():
            require(target.stat().st_size == record['bytes'] and sha(target) == record['sha256'],
                    'Existing file differs; nothing overwritten: '+str(target))
        else:
            missing.append(name)
    return missing


def deploy_bundle(archive_path, receipt_path):
    archive_path, receipt_path = Path(archive_path), Path(receipt_path)
    receipt = read(receipt_path)
    require(sha(archive_path) == receipt['archive_sha256'], 'Transfer archive SHA256 mismatch')
    with tarfile.open(archive_path, 'r:gz') as archive:
        raw = archive.extractfile('transfer_manifest.json').read()
        require(hashlib.sha256(raw).hexdigest() == receipt['manifest_sha256'], 'Manifest SHA256 mismatch')
        manifest = json.loads(raw)
        validate_members(archive, manifest)
        require(receipt['selector_protocol_signature'] == manifest['selector_protocol_signature']
                and receipt['files'] == len(manifest['files'])
                and receipt['unpacked_bytes'] == manifest['unpacked_bytes'], 'Receipt binding differs')
        missing = preflight_targets(BASE, manifest['files'])
        require(not any((PREPARED/p).exists() for p in ('fit_complete.json', 'smoke/gate.json')),
                'GPU stages already exist; preserve that run and review separately')
        require(shutil.disk_usage(BASE).free > sum(manifest['files'][n]['bytes'] for n in missing)+2*1024**3,
                'Not enough receiving disk space')
        print('Identical files retained: %d; missing files to add: %d' %
              (len(manifest['files'])-len(missing), len(missing)), flush=True)
        # Validate every archive payload before adding any destination files.
        for index, (name, record) in enumerate(sorted(manifest['files'].items()), 1):
            h = hashlib.sha256()
            with archive.extractfile('payload/'+name) as stream:
                for block in iter(lambda: stream.read(1024*1024), b''):
                    h.update(block)
            require(h.hexdigest() == record['sha256'], 'Payload fingerprint differs: '+name)
            if index == 1 or index % 500 == 0:
                print('Verify payload %d/%d' % (index, len(manifest['files'])), flush=True)
        for name in missing:
            target = target_path(BASE, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation also guards against concurrent file creation.
            with archive.extractfile('payload/'+name) as src, target.open('xb') as dst:
                shutil.copyfileobj(src, dst, 1024*1024)
            require(sha(target) == manifest['files'][name]['sha256'], 'Copied fingerprint differs')
    c, _, _ = bound_inputs()
    require(c['signature'] == receipt['selector_protocol_signature'], 'Deployed selector signature differs')
    require(not (RECEIVED/'deployment.json').exists(), 'Deployment receipt exists; preserve it')
    write(RECEIVED/'deployment.json', dict(status='verified', files=len(manifest['files']),
          identical_files_retained=len(manifest['files'])-len(missing), added_files=len(missing),
          selector_protocol_signature=c['signature'], archive_sha256=receipt['archive_sha256'],
          original_protocol_changed=False, raw_database_needed_for_gpu_stages=False))
    print('Migration verified: same Val100 / frozen model / original protocol and references.', flush=True)
    print('No existing file overwritten. No raw Val DB required for subsequent GPU stages.', flush=True)
    print('Next: install frozen SDK with --no-deps, then smoke -> fit -> report -> replay.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('export')
    p = sub.add_parser('deploy')
    p.add_argument('--archive', default=str(BASE/'selector_gpu_inputs.tar.gz'))
    p.add_argument('--receipt', default=str(BASE/'transfer_receipt.json'))
    a = parser.parse_args()
    if a.command == 'export':
        export_bundle()
    else:
        deploy_bundle(a.archive, a.receipt)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print('Stopped; preserve files and do not bypass checks: '+str(exc), file=sys.stderr, flush=True)
        raise SystemExit(2)
