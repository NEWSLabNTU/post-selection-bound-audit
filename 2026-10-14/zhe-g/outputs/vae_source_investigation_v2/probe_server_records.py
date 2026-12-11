"""Read-only VAE provenance probe sent over SSH stdin; stdlib only, no writes."""
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import sqlite3
import time

TERMS = re.compile(r'z_stats|compute_z|latent_(?:mean|std|stat)|z_mean|z_std|ego_trajs|trajectory_vae|train_VAE|\b(?:mu|z|latents)\.(?:mean|std)', re.I)
EXCLUDE = re.compile(r'\.git|nuplan-devkit|node_modules|site-packages|__pycache__|(?:^|_)(?:deps|venv|conda)|sealed|holdout|quality|diagnostic|pool|cache|dataset|results?|outputs?', re.I)
SENSITIVE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
ROOTS = [
    '/root/autodl-tmp/confirmation_assets_v1/projects/skillformer',
    '/root/autodl-tmp/skillformer-project',
    '/root/autodl-tmp/seed_training_transfer_received_v1/assets/projects/skillformer',
    '/root/autodl-tmp/selector_risk_veto_v1/assets',
    '/home/thsxw/real-Skillformer-master/real-Skillformer-master',
    '/home/thsxw/real-Skillformer',
]
report = {'host': socket.gethostname(), 'utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
          'roots': [], 'top_level_candidates': [], 'source_matches': [], 'artifact_identity': [],
          'training_logs': [], 'history_matches': [], 'files_read': [], 'errors': [],
          'source_files_considered': 0, 'project_imported': False,
          'model_forward': False, 'training': False, 'file_writes': False,
          'arrays_interpreted': False, 'model_objects_loaded': False,
          'scope_note': 'Explicit source roots and matching source/history records only; no sealed/quality/evaluation-result payloads.'}


def fact(path, data):
    result = {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    report['files_read'].append(result)
    return result


def lines(text):
    return [{'line': n, 'text': '[sensitive text omitted]' if SENSITIVE.search(line) else line[:800]}
            for n, line in enumerate(text.splitlines(), 1) if TERMS.search(line)][:120]


for top in (Path('/root/autodl-tmp'), Path('/root'), Path('/home')):
    if not top.is_dir():
        continue
    try:
        for path in sorted(top.iterdir()):
            if path.is_symlink() or not re.search(r'vae|skillformer|source|provenance|transfer', path.name, re.I):
                continue
            report['top_level_candidates'].append({'path': str(path), 'is_dir': path.is_dir(),
                                                     'bytes': path.stat().st_size if path.is_file() else None})
            if path.is_dir() and 'vae' in path.name.lower() and not EXCLUDE.search(path.name):
                ROOTS.append(str(path))
            if path.is_file() and path.suffix.lower() in ('.py', '.sh') and path.stat().st_size <= 2_000_000:
                data = path.read_bytes()
                matches = lines(data.decode('utf-8', errors='replace'))
                item = fact(path, data)
                if matches:
                    report['source_matches'].append({**item, 'matches': matches})
    except OSError as error:
        report['errors'].append({'path': str(top), 'error': type(error).__name__})

for root_name in dict.fromkeys(ROOTS):
    root = Path(root_name)
    report['roots'].append({'path': root_name, 'exists': root.is_dir()})
    if not root.is_dir():
        continue
    for base, dirs, filenames in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if not EXCLUDE.search(d) and not Path(base, d).is_symlink()]
        for filename in filenames:
            path = Path(base, filename)
            if path.is_symlink():
                continue
            try:
                identity = filename in ('z_stats.pt', 'vae_weights.pt', 'trajectory_vae_8d_best.pth', 'trajectory_vae_8d.pth', 'ego_trajs.npy')
                source = path.suffix.lower() in ('.py', '.sh', '.ipynb')
                log = 'vae' in filename.lower() and path.suffix.lower() in ('.csv', '.log', '.txt', '.json', '.out', '.err')
                if not (identity or source or log):
                    continue
                if path.stat().st_size > (10_000_000 if identity else 2_000_000):
                    continue
                data = path.read_bytes()
                item = fact(path, data)
                if identity:
                    report['artifact_identity'].append(item)
                    continue
                report['source_files_considered'] += int(source)
                text = data.decode('utf-8', errors='replace')
                if path.suffix.lower() == '.ipynb':
                    notebook = json.loads(text)
                    text = '\n'.join(''.join(c.get('source', [])) for c in notebook.get('cells', []) if c.get('cell_type') == 'code')
                matches = lines(text)
                if matches:
                    report['source_matches'].append({**item, 'matches': matches})
                if log:
                    report['training_logs'].append({**item, 'matches': matches,
                                                    'csv_header': text.splitlines()[0][:300] if path.suffix.lower() == '.csv' and text.splitlines() else None})
            except (OSError, ValueError) as error:
                report['errors'].append({'path': str(path), 'error': type(error).__name__})

for home in (Path('/root'), Path('/home/thsxw')):
    for name in ('.bash_history', '.python_history', '.zsh_history'):
        path = home / name
        try:
            if not path.is_file():
                continue
            data = path.read_bytes()
            report['history_matches'].append({**fact(path, data), 'matches': lines(data.decode('utf-8', errors='replace'))})
        except OSError as error:
            report['errors'].append({'path': str(path), 'error': type(error).__name__})
    try:
        history_files = list((home / '.ipython').glob('profile_*/history.sqlite'))
    except OSError as error:
        report['errors'].append({'path': str(home / '.ipython'), 'error': type(error).__name__})
        history_files = []
    for path in history_files:
        try:
            database = sqlite3.connect(path.as_uri() + '?mode=ro&immutable=1', uri=True)
            rows = database.execute("SELECT session,line,source_raw FROM history WHERE "
                                    "source_raw LIKE '%z_stats%' OR source_raw LIKE '%train_VAE%' OR "
                                    "source_raw LIKE '%ego_trajs%' OR source_raw LIKE '%trajectory_vae%' OR "
                                    "source_raw LIKE '%latent_mean%' OR source_raw LIKE '%latent_std%' LIMIT 100").fetchall()
            database.close()
            report['history_matches'].append({'path': str(path), 'readonly_sqlite': True,
                                               'matches': [{'session': s, 'line': n, 'matching_lines_only': lines(t)} for s, n, t in rows]})
        except (OSError, sqlite3.Error) as error:
            report['errors'].append({'path': str(path), 'error': type(error).__name__})

print(json.dumps(report, ensure_ascii=True, indent=2))
