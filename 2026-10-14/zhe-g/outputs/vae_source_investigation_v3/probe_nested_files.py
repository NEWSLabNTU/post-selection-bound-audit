"""Dedicated nested-directory check. Read-only stdlib; no model/project imports."""
import hashlib
import json
import os
from pathlib import Path
import re
import time
import xml.etree.ElementTree as ET

ROOT = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master')
TERMS = re.compile(r'z_stats|compute_z|ego_trajs|trajectory_vae|train_VAE|z_mean|z_std|latent', re.I)
PRUNE = re.compile(r'^(?:\.git|\.ssh|\.cache|__pycache__|node_modules|site-packages|nuplan-devkit|[^/]*deps|[^/]*venv|[^/]*conda|sealed[^/]*|quality[^/]*|holdout[^/]*|diagnostic[^/]*|pool[^/]*|cache[^/]*|dataset[^/]*|nuplan_data)$', re.I)
EVALUATION = re.compile(r'(^|/)(?:outputs?|results?|eval(?:uation)?[^/]*|reports?[^/]*)(/|$)', re.I)
EVAL_FILE = re.compile(r'^(?:result|results|summary|metrics|report|complete|gains|bootstrap)', re.I)
PRIVATE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
CODE = {'.py', '.sh', '.bash', '.ipynb'}
TEXT = {'.txt', '.log', '.out', '.err', '.md', '.rst', '.json', '.yaml', '.yml', '.xml', '.toml', '.ini', '.cfg', '.bak', '.old', '.orig', '.save'}
report = {'root': str(ROOT), 'exists': ROOT.is_dir(), 'top_level': [], 'inventory': [],
          'pruned_directories': [], 'skipped_content': [], 'read_files': [],
          'matches': [], 'generator_candidates': [], 'ide_configs': [], 'errors': [],
          'file_writes': False, 'training': False, 'model_forward': False,
          'array_or_model_objects_loaded': False, 'project_imported': False,
          'git_directory_present': (ROOT / '.git').exists(), 'time_limit_seconds': 90}


def matching(text):
    return [{'line': number, 'text': '[sensitive text omitted]' if PRIVATE.search(line) else line[:900]}
            for number, line in enumerate(text.splitlines(), 1) if TERMS.search(line)][:150]


def configurations(data):
    try:
        tree = ET.fromstring(data)
    except ET.ParseError:
        return []
    found = []
    for node in tree.iter('configuration'):
        if not TERMS.search(ET.tostring(node, encoding='unicode')):
            continue
        options = []
        for option in node.iter('option'):
            if option.get('name') in ('SCRIPT_NAME', 'PARAMETERS', 'WORKING_DIRECTORY', 'MODULE_MODE', 'MODULE_NAME', 'INTERPRETER_OPTIONS', 'SDK_HOME'):
                value = option.get('value', '')
                options.append({'name': option.get('name'), 'value': '[sensitive text omitted]' if PRIVATE.search(value) else value[:1000]})
        found.append({'name': node.get('name'), 'type': node.get('type'), 'options': options})
    return found


if ROOT.is_dir():
    for path in sorted(ROOT.iterdir()):
        report['top_level'].append({'name': path.name, 'is_dir': path.is_dir(), 'is_symlink': path.is_symlink()})
    started = time.monotonic()
    for base, dirs, files in os.walk(ROOT, followlinks=False):
        if time.monotonic() - started > 90:
            report['stopped_at_time_limit'] = True
            break
        retained = []
        for name in dirs:
            path = Path(base, name)
            if PRUNE.search(name) or path.is_symlink():
                report['pruned_directories'].append(str(path.relative_to(ROOT)))
            else:
                retained.append(name)
        dirs[:] = retained
        for name in files:
            path = Path(base, name)
            relative = path.relative_to(ROOT).as_posix()
            try:
                if path.is_symlink():
                    report['inventory'].append({'path': relative, 'symlink': True})
                    continue
                stat_before = path.stat()
                report['inventory'].append({'path': relative, 'bytes': stat_before.st_size})
                suffix = path.suffix.lower()
                code = suffix in CODE or name.endswith('.py~')
                text_file = suffix in TEXT
                if not (code or text_file):
                    continue
                if not code and (EVALUATION.search(relative) or EVAL_FILE.search(name)):
                    if not re.search(r'vae|latent|z_stats', relative, re.I):
                        report['skipped_content'].append({'path': relative, 'reason': 'evaluation/result text; metadata only'})
                        continue
                if stat_before.st_size > 2_000_000:
                    report['skipped_content'].append({'path': relative, 'reason': 'text exceeds 2MB'})
                    continue
                data = path.read_bytes()
                fact = {'path': relative, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
                stat_after = path.stat()
                fact['size_mtime_unchanged'] = stat_before.st_size == stat_after.st_size and stat_before.st_mtime_ns == stat_after.st_mtime_ns
                report['read_files'].append(fact)
                text = data.decode('utf-8', errors='replace')
                if suffix == '.ipynb':
                    nb = json.loads(text)
                    text = '\n'.join(''.join(c.get('source', [])) for c in nb.get('cells', []) if c.get('cell_type') == 'code')
                hits = matching(text)
                if hits:
                    report['matches'].append({**fact, 'lines': hits})
                if code and re.search(r'torch\.save|savez|pickle\.dump', text) and re.search(r'\bmean\b|\bstd\b', text):
                    candidate_lines = [{'line': n, 'text': '[sensitive text omitted]' if PRIVATE.search(line) else line[:900]}
                                       for n, line in enumerate(text.splitlines(), 1)
                                       if re.search(r'torch\.save|savez|pickle\.dump|\bmean\b|\bstd\b', line)][:100]
                    report['generator_candidates'].append({**fact, 'lines': candidate_lines,
                                                           'note': 'Lexical candidate only, not a recovered generating run.'})
                if suffix == '.xml' and '/.idea/' in '/' + relative:
                    report['ide_configs'].append({**fact, 'matching_run_configurations': configurations(data)})
            except (OSError, ValueError) as error:
                report['errors'].append({'path': relative, 'error': type(error).__name__})
    else:
        report['complete_within_declared_scope'] = True

print(json.dumps(report, ensure_ascii=True, indent=2))
