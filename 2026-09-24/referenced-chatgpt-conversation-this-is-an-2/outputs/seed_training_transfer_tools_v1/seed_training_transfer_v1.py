"""Prepare a small immutable training-source subset and deploy to the old GPU host."""
import argparse
import json
from pathlib import Path, PurePosixPath
import shutil
import sys
import tarfile
from types import SimpleNamespace

from controlled_seed_training_v1.common import (checked, code_hashes, fresh_output, load,
                                               relative_path, require, save, sha, signed)

ASSET_SIGNATURE = '648dda3d05482434e5127f0ec48adf237e878f64b265591667fe5c84b9c26148'
ASSET_ARCHIVE_SHA256 = 'd9330b7cf38e4546b0559977a69c1168038f3b397865ae906a4f329865940f17'
RESULT_SHA256 = '17e82b8d2e8167467eb41c7f8c309c9192c6cc267100c17293956e2a989e1046'


def safe_members(archive):
    items = archive.getmembers()
    require(len(items) == len({x.name for x in items}), 'Duplicate archive names')
    for item in items:
        text = item.name.rstrip('/') if item.isdir() else item.name
        p = PurePosixPath(text)
        require(text and ':' not in text and '\\' not in text and not p.is_absolute()
                and p.as_posix() == text and all(x not in ('..', '.') for x in p.parts),
                'Unsafe archive name: ' + text)
        require(item.isfile() or item.isdir(), 'Archive links/devices are not allowed')
    return items


def extract(archive, target, selected=None):
    target = Path(target)
    items = safe_members(archive)
    for item in items:
        if selected is not None and not selected(item.name):
            continue
        path = relative_path(target, item.name.rstrip('/'))
        if item.isdir():
            path.mkdir(parents=True, exist_ok=True)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            with archive.extractfile(item) as stream, path.open('xb') as output:
                shutil.copyfileobj(stream, output)


def json_member(archive, name):
    require(archive.getmember(name).isfile(), 'Expected JSON file: ' + name)
    with archive.extractfile(name) as stream:
        return json.load(stream)


def selected_asset(name, vae_name, z_name):
    if name.startswith('nuplan-devkit/'):
        return True
    if name.startswith('projects/skillformer/') and name.endswith('.py'):
        return True
    return name in (vae_name, z_name)


def tool_files(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(Path(root).rglob('*'))
            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}


def local_package(args):
    source = Path(args.assets).expanduser().resolve()
    reference = load(Path(__file__).parent / 'controlled_seed_training_v1' / 'reference.json')
    source_archive = None
    if (source / 'asset_manifest.json').is_file():
        manifest = checked(load(source / 'asset_manifest.json'))
    else:
        source_archive = source.parent / 'portable.tar.gz'
        require(sha(source_archive) == ASSET_ARCHIVE_SHA256, 'Original portable archive SHA256 differs')
        with tarfile.open(source_archive, 'r:gz') as archive:
            safe_members(archive)
            manifest = checked(json_member(archive, 'asset_manifest.json'))
    require(manifest['signature'] == ASSET_SIGNATURE, 'Not the previously frozen portable source directory')
    v3 = next(x for x in manifest['models'] if x['spec']['id'] == 'skillformer_v3')
    require(v3['sourcefingerprints'] == reference['skillformer_v3_source_sha256'], 'Frozen SkillFormer source differs')
    vae_name, z_name = v3['vae_rel'], v3['z_stats_source_rel']
    selected = {name: fingerprint for name, fingerprint in manifest['filehashes'].items()
                if selected_asset(name, vae_name, z_name)}
    require(selected and any(x.startswith('nuplan-devkit/nuplan/') for x in selected), 'Missing frozen SDK')
    require(selected[vae_name] == reference['frozen_vae_sha256']
            and selected[z_name] == reference['frozen_z_stats_sha256'], 'VAE/z identity differs')
    samples = Path(args.samples).expanduser().resolve()
    results = Path(args.results).expanduser().resolve()
    require(sha(results) == RESULT_SHA256, 'Confirmation backup SHA256 differs')
    with tarfile.open(results, 'r:gz') as archive:
        safe_members(archive)
        panel = checked(json_member(archive, 'panel/panel.json'))
        require(panel['signature'] == reference['confirmation_panel_signature'], 'Wrong confirmation panel')
        checked(json_member(archive, 'models.json'))
    with tarfile.open(samples, 'r:gz') as archive:
        safe_members(archive)
        sample_manifest = checked(json_member(archive, 'package_manifest.json'))
        require(sample_manifest['audit_signature'] == reference['audit_signature']
                and sample_manifest['sample_count'] == 1195, 'Wrong mini sample archive')
    out = fresh_output(args.output, [source, samples.parent, results])
    stage = out / 'payload'
    stage.mkdir()
    if source_archive is not None:
        print('Portable folder absent; reading only selected files from the verified original archive.', flush=True)
        with tarfile.open(source_archive, 'r:gz') as archive:
            extract(archive, stage / 'assets', lambda name: name in selected)
        require(sha(source_archive) == ASSET_ARCHIVE_SHA256, 'Original archive changed during read')
    for i, (name, fingerprint) in enumerate(sorted(selected.items())):
        target = relative_path(stage / 'assets', name)
        if source_archive is None:
            path = relative_path(source, name)
            require(path.is_file() and not path.is_symlink() and sha(path) == fingerprint,
                    'Frozen exported source changed: ' + name)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            require(sha(path) == fingerprint, 'Asset changed during copy')
        require(sha(target) == fingerprint, 'Copied asset changed: ' + name)
        if i == 0 or (i + 1) % 200 == 0:
            print('Copy frozen training source %s/%s' % (i + 1, len(selected)), flush=True)
    save(stage / 'original_asset_manifest.json', manifest)
    for path, name in ((samples, 'mini_training_samples.tar.gz'),
                       (results, 'confirmation_results_backup_v1.tar.gz')):
        target = stage / 'archives' / name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(path, target)
        require(sha(path) == sha(target), 'Archive changed during copy')
    files = {p.relative_to(stage).as_posix(): sha(p) for p in sorted(stage.rglob('*')) if p.is_file()}
    transfer = signed({'protocol': 'controlled_seed_training_source_transfer_v1',
                       'original_asset_manifest_signature': manifest['signature'],
                       'subset_files': selected, 'vae_rel': vae_name, 'z_rel': z_name,
                       'sample_archive_sha256': sha(samples), 'confirmation_archive_sha256': sha(results),
                       'training_harness_sha256': code_hashes(), 'filehashes': files,
                       'maps_included': False, 'raw_DB_included': False,
                       'old_predictor_checkpoints_included': False})
    save(stage / 'transfer_manifest.json', transfer)
    bundle = out / 'training_transfer.tar.gz'
    with tarfile.open(bundle.with_suffix('.gz.partial'), 'w:gz', compresslevel=1) as archive:
        for p in sorted(stage.rglob('*')):
            if p.is_file():
                archive.add(p, arcname=p.relative_to(stage).as_posix(), recursive=False)
    bundle.with_suffix('.gz.partial').replace(bundle)
    receipt = signed({'protocol': transfer['protocol'], 'archive_sha256': sha(bundle),
                      'bytes': bundle.stat().st_size, 'manifest_signature': transfer['signature']})
    save(out / 'transfer_receipt.json', receipt)
    print('Lightweight package: ' + str(bundle), flush=True)
    print('Size: %.2f MiB' % (bundle.stat().st_size / 1024 ** 2), flush=True)
    print('SHA256: ' + receipt['archive_sha256'], flush=True)
    print('Receipt: ' + str(out / 'transfer_receipt.json'), flush=True)
    print('No training or model inference performed.', flush=True)


def deploy(args):
    base = Path('/root/autodl-tmp')
    receipt = checked(load(args.receipt))
    require(receipt['protocol'] == 'controlled_seed_training_source_transfer_v1'
            and sha(args.archive) == receipt['archive_sha256'], 'Transferred archive hash differs')
    old_env = base / 'envs' / 'skillformer'
    alias = base / 'envs' / 'confirmation'
    require((old_env / 'bin' / 'python').is_file(), 'Existing skillformer Python is missing')
    require(not (alias.exists() or alias.is_symlink()) or alias.resolve() == old_env.resolve(),
            'Existing confirmation environment points elsewhere; nothing has been overwritten')
    for name in ('controlled_seed_training_v1', 'mini_training_assets_v1'):
        source_tools = Path(__file__).parent / name
        target_tools = base / name
        require(not target_tools.exists() or tool_files(target_tools) == tool_files(source_tools),
                'Existing tool directory differs; preserve it and report: ' + name)
    destinations = [base / name for name in ('seed_training_transfer_received_v1', 'confirmation_assets_v1',
                                             'confirmation_workspace_v1', 'mini_training_samples_v1')]
    require(all(not p.exists() for p in destinations),
            'Migration target exists; preserve it and report this message rather than overwriting')
    require(shutil.disk_usage(base).free >= 8 * 1024 ** 3, 'Need at least8GiB free for deployment/training reserve')
    received, assets, workspace, samples_root = destinations
    received.mkdir()
    with tarfile.open(args.archive, 'r:gz') as archive:
        members = safe_members(archive)
        require(sum(x.size for x in members) < 4 * 1024 ** 3, 'Unexpected migration package size')
        extract(archive, received)
    transfer = checked(load(received / 'transfer_manifest.json'))
    require(transfer['signature'] == receipt['manifest_signature']
            and transfer['training_harness_sha256'] == code_hashes(), 'Transfer/tool version differs')
    require({p.relative_to(received).as_posix() for p in received.rglob('*') if p.is_file()}
            == set(transfer['filehashes']) | {'transfer_manifest.json'}, 'Transfer inventory differs')
    for name, fingerprint in transfer['filehashes'].items():
        require(sha(relative_path(received, name)) == fingerprint, 'Transfer file changed: ' + name)
    original = checked(load(received / 'original_asset_manifest.json'))
    require(original['signature'] == transfer['original_asset_manifest_signature'] == ASSET_SIGNATURE,
            'Original source asset manifest differs')
    for name, fingerprint in transfer['subset_files'].items():
        require(original['filehashes'][name] == fingerprint, 'Subset changed original source binding')
    shutil.copytree(received / 'assets', assets)
    workspace.mkdir()
    results_archive = received / 'archives' / 'confirmation_results_backup_v1.tar.gz'
    require(sha(results_archive) == RESULT_SHA256 == transfer['confirmation_archive_sha256'], 'Result backup differs')
    with tarfile.open(results_archive, 'r:gz') as archive:
        original_config = checked(json_member(archive, 'models.json'))
        extract(archive, workspace, lambda name: name in ('panel', 'pools')
                or name.startswith(('panel/', 'pools/')))
    save(workspace / 'historical_models_reference.json', original_config)
    cfg = signed({'schema': 1, 'protocol': 'controlled_seed_source_assets_v1',
                  'original_confirmation_config_sha256': sha(workspace / 'historical_models_reference.json'),
                  'original_asset_manifest_signature': original['signature'],
                  'models': [{'id': 'skillformer_v3', 'enabled': True, 'kind': 'skillformer',
                              'project_root': str(assets / 'projects' / 'skillformer'),
                              'vae_weights': str(assets / transfer['vae_rel']),
                              'z_stats_source_file': str(assets / transfer['z_rel']),
                              'purpose': 'Frozen source/VAE/z binding only; old predictor checkpoint not loaded'}]})
    save(workspace / 'models.json', cfg)
    mini_archive = received / 'archives' / 'mini_training_samples.tar.gz'
    from mini_training_assets_v1.package import verify
    verify(SimpleNamespace(archive=str(mini_archive), sha256=transfer['sample_archive_sha256'],
                           panel=str(workspace / 'panel' / 'panel.json'), output=str(samples_root)))
    for name in ('controlled_seed_training_v1', 'mini_training_assets_v1'):
        target_tools = base / name
        if not target_tools.exists():
            shutil.copytree(Path(__file__).parent / name, target_tools,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    # Keep the existing skillformer environment; only create an unoccupied directory alias.
    if alias.exists() or alias.is_symlink():
        require(alias.resolve() == old_env.resolve(), 'Existing confirmation environment points elsewhere')
    else:
        alias.symlink_to(old_env, target_is_directory=True)
    save(received / 'deployment.json', signed({'transfer_signature': transfer['signature'],
                                              'assets': str(assets), 'workspace': str(workspace),
                                              'samples': str(samples_root), 'environment_alias': str(alias),
                                              'training_started': False}))
    print('Lightweight migration verified; original project/results preserved.', flush=True)
    print('Environment reused: ' + str(old_env), flush=True)
    print('Next: install the frozen SDK editable with --no-deps, then prepare and GPU smoke.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('local-package')
    p.add_argument('--assets', default='/home/thsxw/confirmation_assets_export_v1/portable')
    p.add_argument('--samples', default='/home/thsxw/mini_training_export_v1/mini_training_samples.tar.gz')
    p.add_argument('--results', default='/home/thsxw/confirmation_results_backup_v1.tar.gz')
    p.add_argument('--output', default='/home/thsxw/seed_training_transfer_v1')
    p = sub.add_parser('deploy')
    p.add_argument('--archive', default='/root/autodl-tmp/training_transfer.tar.gz')
    p.add_argument('--receipt', default='/root/autodl-tmp/transfer_receipt.json')
    args = parser.parse_args()
    try:
        (local_package if args.command == 'local-package' else deploy)(args)
    except (ValueError, FileNotFoundError) as exc:
        print('Stopped: ' + str(exc), file=sys.stderr, flush=True)
        sys.exit(2)


if __name__ == '__main__':
    main()
