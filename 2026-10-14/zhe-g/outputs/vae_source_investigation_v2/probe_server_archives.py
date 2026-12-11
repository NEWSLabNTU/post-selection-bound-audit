"""Read-only original project parent/IDE/archive provenance probe; no project imports."""
import hashlib
import json
from pathlib import Path
import re
import tarfile
import time
import xml.etree.ElementTree as ET

ROOT = Path('/root/autodl-tmp')
TERMS = re.compile(r'z_stats|compute_z|latent_(?:mean|std|stat)|z_mean|z_std|ego_trajs|trajectory_vae|train_VAE|\b(?:mu|z|latents)\.(?:mean|std)', re.I)
EXCLUDED = re.compile(r'(^|/)(?:\.git|nuplan-devkit|site-packages|node_modules|__pycache__|[^/]*deps|(?:sealed|quality|holdout|diagnostic|pool|cache|dataset|result|output)[^/]*)(/|$)', re.I)
SENSITIVE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
report = {'root': str(ROOT), 'ide_files': [], 'archives': [], 'errors': [],
          'project_imported': False, 'history_commands_executed': False,
          'training': False, 'model_forward': False, 'file_writes': False,
          'array_or_model_objects_loaded': False}


def text_lines(text):
    return [{'line': n, 'text': '[sensitive text omitted]' if SENSITIVE.search(line) else line[:700]}
            for n, line in enumerate(text.splitlines(), 1) if TERMS.search(line)][:150]


def ide_configs(data):
    try:
        tree = ET.fromstring(data)
    except ET.ParseError:
        return {'xml_parse_failed': True}
    selected = []
    for node in tree.iter('configuration'):
        encoded = ET.tostring(node, encoding='unicode')
        if not TERMS.search(encoded):
            continue
        options = []
        for option in node.iter('option'):
            name = option.get('name', '')
            value = option.get('value', '')
            # Only execution-path/argument fields, never environment/credential values.
            if name in ('SCRIPT_NAME', 'PARAMETERS', 'WORKING_DIRECTORY', 'MODULE_MODE', 'MODULE_NAME', 'INTERPRETER_OPTIONS', 'SDK_HOME'):
                options.append({'name': name, 'value': '[sensitive text omitted]' if SENSITIVE.search(value) else value[:1200]})
        selected.append({'name': node.get('name'), 'type': node.get('type'), 'options': options})
    return {'matching_run_configurations': selected,
            'note': 'An IDE configuration is not proof that a run occurred or which weights it produced.'}


idea = ROOT / '.idea'
if idea.is_dir():
    for path in sorted(idea.rglob('*.xml')):
        if path.is_symlink() or path.stat().st_size > 2_000_000:
            continue
        data = path.read_bytes()
        report['ide_files'].append({'path': str(path), 'bytes': len(data),
                                    'sha256': hashlib.sha256(data).hexdigest(),
                                    'run_configuration_scan': ide_configs(data)})

for archive_name in ('skillformer_cloud_transfer.tar.gz', 'skillformer_r2_cloud_minimal.tar.gz', 'training_transfer.tar.gz'):
    path = ROOT / archive_name
    item = {'path': str(path), 'exists': path.is_file(), 'members_seen': 0,
            'source_files_read': 0, 'matches': [], 'identities': [], 'ide_configs': [],
            'vae_named_logs': [], 'excluded_payloads_not_interpreted': True,
            'time_limit_seconds': 60}
    report['archives'].append(item)
    if not path.is_file():
        continue
    stat_before = path.stat()
    item['bytes'] = stat_before.st_size
    item['mtime_ns_before'] = stat_before.st_mtime_ns
    started = time.monotonic()
    try:
        with tarfile.open(path, 'r|gz') as archive:
            for member in archive:
                item['members_seen'] += 1
                if time.monotonic() - started > 60:
                    item['stopped_at_time_limit'] = True
                    break
                if not member.isfile() or member.size > 10_000_000:
                    continue
                name = member.name.replace('\\', '/')
                basename = name.rsplit('/', 1)[-1]
                suffix = Path(basename).suffix.lower()
                if EXCLUDED.search(name):
                    continue
                identity = basename in ('z_stats.pt', 'ego_trajs.npy', 'trajectory_vae_8d_best.pth', 'trajectory_vae_8d.pth')
                ide = '/.idea/' in '/' + name and suffix == '.xml'
                source = suffix in ('.py', '.sh', '.ipynb')
                named_log = 'vae' in basename.lower() and suffix in ('.csv', '.log', '.txt', '.out', '.err', '.json', '.yaml', '.yml')
                if not (identity or ide or source or named_log):
                    continue
                if not identity and member.size > 2_000_000:
                    continue
                stream = archive.extractfile(member)
                if stream is None:
                    continue
                with stream:
                    data = stream.read()
                fact = {'member': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                        'member_mtime': member.mtime}
                if identity:
                    item['identities'].append(fact)
                    continue
                if ide:
                    item['ide_configs'].append({**fact, 'run_configuration_scan': ide_configs(data)})
                    continue
                text = data.decode('utf-8', errors='replace')
                if suffix == '.ipynb':
                    nb = json.loads(text)
                    text = '\n'.join(''.join(c.get('source', [])) for c in nb.get('cells', []) if c.get('cell_type') == 'code')
                item['source_files_read'] += int(source)
                lines = text_lines(text)
                if lines:
                    item['matches'].append({**fact, 'matching_lines': lines})
                if named_log:
                    # Do not print training loss values; just log identity and column names.
                    item['vae_named_logs'].append({**fact, 'first_line': text.splitlines()[0][:300] if suffix == '.csv' and text.splitlines() else None})
            else:
                item['complete_header_traversal'] = True
    except (OSError, tarfile.TarError, ValueError) as error:
        item['error'] = type(error).__name__
    stat_after = path.stat()
    item['archive_stat_unchanged'] = stat_before.st_size == stat_after.st_size and stat_before.st_mtime_ns == stat_after.st_mtime_ns
    item['elapsed_seconds'] = round(time.monotonic() - started, 3)

print(json.dumps(report, ensure_ascii=True, indent=2))
