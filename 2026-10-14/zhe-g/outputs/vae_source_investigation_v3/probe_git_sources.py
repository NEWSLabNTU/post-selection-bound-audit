"""Read-only local Git source history. No fetch, checkout, hooks, or lost-found."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master')
ENV = os.environ.copy()
ENV['GIT_OPTIONAL_LOCKS'] = '0'
BASE = ['git', '-c', 'gc.auto=0', '-c', 'maintenance.auto=false', '-C', str(ROOT)]
TERMS = re.compile(r'z_stats|compute_z|ego_trajs|trajectory_vae|train_VAE|z_mean|z_std|latent_(?:mean|std|stat)', re.I)
PRUNE = re.compile(r'(^|/)(?:nuplan-devkit|node_modules|site-packages|[^/]*deps|sealed[^/]*|quality[^/]*|holdout[^/]*|diagnostic[^/]*|pool[^/]*|cache[^/]*|dataset[^/]*)(/|$)', re.I)
PRIVATE = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
report = {'root': str(ROOT), 'commands': [], 'history_matches': [], 'source_blobs': [],
          'generator_candidates': [], 'skipped_blobs': [], 'errors': [],
          'git_network_commands': False, 'checkout_or_reset': False,
          'project_imported': False, 'training': False, 'model_forward': False,
          'research_file_writes': False, 'git_optional_locks': False,
          'maximum_source_blobs': 500}


def git(*args):
    process = subprocess.run(BASE + list(args), env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=40)
    report['commands'].append({'argv': BASE + list(args), 'exit_code': process.returncode,
                               'stderr': process.stderr.decode('utf-8', errors='replace')[:800]})
    return process.stdout if process.returncode == 0 else b''


def lines(text):
    return [{'line': n, 'text': '[sensitive text omitted]' if PRIVATE.search(line) else line[:900]}
            for n, line in enumerate(text.splitlines(), 1) if TERMS.search(line)][:120]


report['commit_count'] = git('rev-list', '--all', '--count').decode('ascii', errors='replace').strip()
report['refs'] = git('for-each-ref', '--format=%(refname) %(objectname)').decode('utf-8', errors='replace').splitlines()
log = git('log', '--all', '--format=%H%x09%aI%x09%s', '--name-status', '--', '*VAE*', '*vae*', '*z_stats*', '*ego_trajs*', '*latent*').decode('utf-8', errors='replace')
report['relevant_commit_history'] = ['[sensitive text omitted]' if PRIVATE.search(line) else line[:1200] for line in log.splitlines()][:1000]
reflog = git('reflog', 'show', '--all', '--date=iso', '--format=%H%x09%gD%x09%gs').decode('utf-8', errors='replace')
report['reflog_metadata'] = ['[sensitive text omitted]' if PRIVATE.search(line) else line[:1200] for line in reflog.splitlines()][:100]
objects = git('rev-list', '--objects', '--all').decode('utf-8', errors='replace').splitlines()
selected = {}
for entry in objects:
    parts = entry.split(' ', 1)
    if len(parts) != 2:
        continue
    oid, name = parts
    if PRUNE.search(name):
        continue
    if Path(name).suffix.lower() not in ('.py', '.sh', '.ipynb') and not re.search(r'(?:vae|z_stats|latent).*(?:\.bak|\.old|\.orig|\.txt)$', name, re.I):
        continue
    selected.setdefault(oid, []).append(name)
report['distinct_candidate_objects'] = len(selected)
for index, (oid, paths) in enumerate(selected.items()):
    if index >= 500:
        report['stopped_at_blob_limit'] = True
        break
    kind = git('cat-file', '-t', oid).strip()
    if kind != b'blob':
        continue
    size_text = git('cat-file', '-s', oid).strip()
    if not size_text:
        continue
    size = int(size_text)
    if size > 2_000_000:
        report['skipped_blobs'].append({'oid': oid, 'paths': paths, 'bytes': size, 'reason': 'over 2MB'})
        continue
    data = git('cat-file', 'blob', oid)
    text = data.decode('utf-8', errors='replace')
    if all(name.endswith('.ipynb') for name in paths):
        try:
            nb = json.loads(text)
            text = '\n'.join(''.join(c.get('source', [])) for c in nb.get('cells', []) if c.get('cell_type') == 'code')
        except ValueError:
            report['errors'].append({'oid': oid, 'paths': paths, 'error': 'notebook parse failed'})
            continue
    fact = {'oid': oid, 'paths': paths, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    report['source_blobs'].append(fact)
    matches = lines(text)
    if matches:
        report['history_matches'].append({**fact, 'lines': matches})
    if re.search(r'torch\.save|savez|pickle\.dump', text) and re.search(r'\bmean\b|\bstd\b', text):
        report['generator_candidates'].append({**fact, 'matching_lines': matches,
                                               'note': 'Lexical candidate, not a generating run.'})
else:
    report['complete_within_declared_blob_scope'] = True

idea = ROOT / '.idea/workspace.xml'
if idea.is_file():
    data = idea.read_bytes()
    tree = ET.fromstring(data)
    configurations = []
    for component in tree.findall('component'):
        if component.get('name') != 'RunManager':
            continue
        report['ide_selected_configuration'] = component.get('selected')
        for node in component.findall('configuration'):
            if node.get('name') == 'train_VAE':
                configurations.append({'name': node.get('name'), 'type': node.get('type'),
                                       'temporary': node.get('temporary'),
                                       'options': [{k:('[sensitive text omitted]' if PRIVATE.search(v) else v) for k,v in option.attrib.items()}
                                                   for option in node.findall('option')
                                                   if option.get('name') in ('SCRIPT_NAME','PARAMETERS','WORKING_DIRECTORY','MODULE_MODE')]})
    report['ide_runmanager'] = {'path': str(idea), 'sha256': hashlib.sha256(data).hexdigest(), 'configurations': configurations}

print(json.dumps(report, ensure_ascii=True, indent=2))
