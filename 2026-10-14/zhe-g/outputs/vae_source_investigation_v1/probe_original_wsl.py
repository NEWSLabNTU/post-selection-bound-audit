"""Scoped, read-only probe of original WSL source/history. Stdlib only, no writes.

No project imports, model operations, DB/array reads, shell-profile execution,
commands recovered from history, or archive extraction.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3

ROOTS = [
    '/home/thsxw/real-Skillformer-master/real-Skillformer-master',
    '/home/thsxw/real-Skillformer',
    '/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master',
]
TERMS = re.compile(r'z_stats|compute_z|latent_(?:mean|std|stat)|train_VAE|ego_trajs|trajectory_vae', re.I)
EXCLUDE = re.compile(r'dataset|nuplan|sealed|holdout|quality|diagnostic|pool|cache|output|result|\.git|venv|conda|node_modules|site-packages|__pycache__', re.I)
SENSITIVE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
report = {'roots': [], 'source_matches': [], 'vae_named_logs': [], 'artifact_identity': [],
          'history_matches': [], 'errors': [], 'files_read': [], 'source_files_considered': 0,
          'project_code_imported': False, 'history_commands_executed': False,
          'model_forward': False, 'training': False, 'raw_arrays_or_databases_opened': False,
          'file_writes': False}


def info(path, data):
    item = {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    report['files_read'].append(item)
    return item


def matching_lines(text):
    return [{'line': n, 'text': ('[sensitive text omitted]' if SENSITIVE.search(line) else line[:600])}
            for n, line in enumerate(text.splitlines(), 1) if TERMS.search(line)][:100]


for root_name in ROOTS:
    root = Path(root_name)
    report['roots'].append({'path': root_name, 'exists': root.is_dir()})
    if not root.is_dir():
        continue
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if not EXCLUDE.search(d) and not Path(base, d).is_symlink()]
        for filename in files:
            path = Path(base, filename)
            if path.is_symlink():
                continue
            try:
                if path.suffix.lower() in ('.pt', '.pth') and ('vae' in filename.lower() or filename == 'z_stats.pt'):
                    if path.stat().st_size <= 10_000_000:
                        report['artifact_identity'].append(info(path, path.read_bytes()))
                    continue
                source = path.suffix.lower() in ('.py', '.sh', '.ipynb')
                log = 'vae' in filename.lower() and path.suffix.lower() in ('.log', '.txt', '.csv', '.json', '.yaml', '.yml')
                if not source and not log:
                    continue
                if path.stat().st_size > 2_000_000:
                    continue
                data = path.read_bytes()
                item = info(path, data)
                report['source_files_considered'] += 1
                text = data.decode('utf-8', errors='replace')
                if path.suffix.lower() == '.ipynb':
                    nb = json.loads(text)
                    text = '\n'.join(''.join(cell.get('source', [])) for cell in nb.get('cells', []) if cell.get('cell_type') == 'code')
                lines = matching_lines(text)
                if lines:
                    report['source_matches'].append({**item, 'matches': lines})
                if log:
                    report['vae_named_logs'].append({**item, 'matching_lines': lines,
                                                    'note': 'Contents not treated as weight-to-run binding absent identifiers.'})
            except (OSError, ValueError) as error:
                report['errors'].append({'path': str(path), 'error': type(error).__name__})

for home in [Path('/home/thsxw'), Path('/root')]:
    for filename in ['.bash_history', '.python_history', '.zsh_history']:
        path = home / filename
        try:
            if not path.is_file():
                continue
            data = path.read_bytes()
            report['history_matches'].append({**info(path, data), 'matches': matching_lines(data.decode('utf-8', errors='replace'))})
        except OSError as error:
            report['errors'].append({'path': str(path), 'error': type(error).__name__})
    try:
        history_databases = list((home / '.ipython').glob('profile_*/history.sqlite'))
    except OSError as error:
        report['errors'].append({'path': str(home / '.ipython'), 'error': type(error).__name__})
        history_databases = []
    for path in history_databases:
        try:
            db = sqlite3.connect(path.as_uri() + '?mode=ro&immutable=1', uri=True)
            rows = db.execute("SELECT session,line,source_raw FROM history WHERE "
                              "source_raw LIKE '%z_stats%' OR source_raw LIKE '%train_VAE%' OR "
                              "source_raw LIKE '%ego_trajs%' OR source_raw LIKE '%trajectory_vae%' OR "
                              "source_raw LIKE '%latent_mean%' OR source_raw LIKE '%latent_std%' LIMIT 100").fetchall()
            db.close()
            kept = [{'session': s, 'line': n, 'matching_lines_only': matching_lines(text)} for s, n, text in rows]
            report['history_matches'].append({'path': str(path), 'readonly_sqlite': True, 'matches': kept})
        except (OSError, sqlite3.Error) as error:
            report['errors'].append({'path': str(path), 'error': type(error).__name__})

print(json.dumps(report, ensure_ascii=True, indent=2))
