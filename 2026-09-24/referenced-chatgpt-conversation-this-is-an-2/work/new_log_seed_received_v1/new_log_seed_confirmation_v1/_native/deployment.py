"""Verify and relocate the exact exported native assets, without loading a model."""
from pathlib import Path, PurePosixPath
import shutil
import tarfile

from .common import read_json, require, sha256, signed, verify_signature, write_json

MODEL_IDS = ('skillformer_v3', 'skillformer_v2', 'direct_wayformer')


def relative_path(root, relative):
    part = PurePosixPath(relative)
    require(not part.is_absolute() and '..' not in part.parts and '\\' not in relative,
            'Unsafe portable asset path: ' + relative)
    path = (Path(root) / Path(*part.parts)).resolve()
    require(Path(root).resolve() in path.parents, 'Asset path escapes the bundle')
    return path


def unpack(args):
    destination = Path(args.output).resolve()
    require(not destination.exists(), 'Use a new asset directory; existing assets are preserved')
    with tarfile.open(args.archive, 'r:gz') as archive:
        members = archive.getmembers()
        require(members and all(m.isdir() or m.isfile() for m in members),
                'Only ordinary files/directories are allowed in the portable archive')
        names = [m.name for m in members]
        require(len(set(names)) == len(names), 'Duplicate archive entries')
        for name in names:
            relative_path(destination, name.rstrip('/'))
        total = sum(m.size for m in members if m.isfile())
        destination.parent.mkdir(parents=True, exist_ok=True)
        require(shutil.disk_usage(destination.parent).free >= total + 2 * 1024**3,
                'Not enough free space for the native assets plus 2 GiB reserve')
        destination.mkdir()
        for member in members:
            path = relative_path(destination, member.name.rstrip('/'))
            if member.isdir():
                path.mkdir(parents=True, exist_ok=True)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(member) as source, path.open('xb') as target:
                    shutil.copyfileobj(source, target, 1024 * 1024)
    verify_bundle(destination)
    print('Portable assets unpacked and file hashes verified:', destination, flush=True)


def installation_metadata(relative):
    """Only SDK-generated packaging records may change during editable install."""
    parts = PurePosixPath(relative).parts
    return (len(parts) == 3 and parts[0] == 'nuplan-devkit'
            and parts[1] == 'nuplan_devkit.egg-info'
            and parts[2] in {'PKG-INFO', 'SOURCES.txt', 'dependency_links.txt',
                             'top_level.txt', 'requires.txt', 'entry_points.txt',
                             'not-zip-safe', 'zip-safe'})


def verify_bundle(root, allow_install_metadata=False):
    root = Path(root).resolve()
    manifest = verify_signature(read_json(root / 'asset_manifest.json'))
    require(manifest.get('filehashes'), 'Missing exported file fingerprints')
    metadata_changes = []
    for relative, fingerprint in manifest['filehashes'].items():
        path = relative_path(root, relative)
        if allow_install_metadata and installation_metadata(relative):
            if not path.is_file() or sha256(path) != fingerprint:
                metadata_changes.append(relative)
            continue
        require(path.is_file() and sha256(path) == fingerprint,
                'Exported asset is missing or changed: ' + relative)
    if metadata_changes:
        print('Editable-install metadata changes (not model/source assets): ' +
              ', '.join(metadata_changes), flush=True)
    require(tuple(m['spec']['id'] for m in manifest['models']) == MODEL_IDS,
            'Require exactly the three previously audited models in fixed order')
    return manifest


def configure(args):
    root = Path(args.assets).resolve()
    manifest = verify_bundle(root)
    models = []
    for record in manifest['models']:
        spec = dict(record['spec'])
        spec['project_root'] = str(relative_path(root, record['project_rel']))
        for field, relative_key in (('checkpoint', 'checkpoint_rel'),
                ('vae_weights', 'vae_rel'), ('z_stats', 'z_stats_rel'),
                ('z_stats_source_file', 'z_stats_source_rel')):
            relative = record.get(relative_key)
            spec[field] = str(relative_path(root, relative)) if relative else None
        spec.pop('reuse_results', None)
        models.append(spec)
    path = Path(args.output).resolve()
    config = signed(dict(schema=1, protocol='independent_recording_transfer_confirmation_v1',
        assets_root=str(root), asset_manifest_sha256=sha256(root/'asset_manifest.json'),
        asset_manifest_signature=manifest['signature'], models=models,
        expected_models={m['spec']['id']: m['expected'] for m in manifest['models']},
        maps_root=str(relative_path(root, manifest['map_root_rel'])),
        model_training=False, legacy_result_reuse=False))
    if path.exists():
        require(read_json(path) == config, 'Existing relocated config differs; use a new path')
    else:
        write_json(path, config)
    print('Frozen cloud model configuration:', path, flush=True)
    print('Map directory:', config['maps_root'], flush=True)


def verify_config(path):
    config = verify_signature(read_json(path))
    # unpack/configure verify every exported byte before SDK installation.
    # Editable installation regenerates egg-info; prediction never uses those
    # records as model inputs. All SDK source, setup files, maps and weights
    # remain covered by the original manifest fingerprints.
    manifest = verify_bundle(config['assets_root'], allow_install_metadata=True)
    require(config['asset_manifest_sha256'] == sha256(Path(config['assets_root'])/'asset_manifest.json')
            and config['asset_manifest_signature'] == manifest['signature'], 'Assets/config mismatch')
    require(tuple(m['id'] for m in config['models']) == MODEL_IDS,
            'Only the fixed three models are allowed')
    require(config['expected_models'] == {m['spec']['id']:m['expected'] for m in manifest['models']},
            'Config changed the frozen pilot identity references')
    require(config['maps_root'] == str(relative_path(config['assets_root'],manifest['map_root_rel'])),
            'Map relocation differs from the verified asset bundle')
    for spec, record in zip(config['models'], manifest['models']):
        relocated = dict(record['spec'])
        relocated['project_root'] = str(relative_path(config['assets_root'],record['project_rel']))
        for field,key in (('checkpoint','checkpoint_rel'),('vae_weights','vae_rel'),
                          ('z_stats','z_stats_rel'),('z_stats_source_file','z_stats_source_rel')):
            relocated[field] = str(relative_path(config['assets_root'],record[key])) if record.get(key) else None
        relocated.pop('reuse_results',None)
        require(spec == relocated,'Only deterministic native asset path relocation is allowed')
        require(spec.get('enabled') and not spec.get('reuse_results'),
                'All models need fresh inference on the new panel')
        expected = record['expected']
        require(sha256(spec['checkpoint']) == expected['checkpoint_sha256'], 'Checkpoint changed')
        for field, fingerprint in (('vae_weights', 'vae_sha256'), ('z_stats', 'z_stats_sha256')):
            actual = sha256(spec[field]) if spec.get(field) else None
            require(actual == expected.get(fingerprint), 'External weights/statistics changed: ' + field)
    return config, manifest
