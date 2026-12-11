"""Inventory named CL784 local roots, pruning protected and SSH paths."""
import argparse
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
IDS = (131, 137, 143, 152, 155, 158, 160, 162, 168, 169, 172, 173, 176,
       240, 244, 253, 259, 286, 290)
BASE = ('cl471_wayformer_training', 'cl443_wayformer_plan_v0_3',
        'cl447_wayformer_train_h5_build', 'cl491_wayformer_dev_h5_host',
        'cl704_wayformer_line_roadmap')
DENIED = re.compile(r'dev_truth|truth|sealed|heldout|confirmation|judgement', re.I)
TOPIC = re.compile(r'wayformer|ledger|pack|action|score|count|permut|compress|cache|checkpoint|s0|7a|speed|bench|seed|accept', re.I)
DOC = re.compile(r'^(report|handoff|readme|manifest|sha|frozen|gate|dispatch|progress|status)|checkpoint|code.*lock', re.I)
CODE_EXT = {'.py', '.sh', '.ps1', '.bash'}
REF_EXT = {'.md', '.json', '.txt', '.sha256', '.yaml', '.yml'}
OMIT = {'ssh142_log', 'ssh_log', 'ssh_logs', 'records_archive', '.git', '__pycache__',
        'node_modules', '.venv', 'venv', '.claude', '.codex', 'verify', 'rehearsal',
        'rehearsals', 'testdata', 'synthetic', 'simulation', 'cl784_ledger_walk'}

def allowed(path):
    return not any(DENIED.search(p) for p in path.parts)

def walk(directory, depth):
    if depth < 0:
        return
    for item in sorted(directory.iterdir()):
        if not allowed(item) or item.name.lower() in OMIT or item.is_symlink():
            continue
        if item.is_dir():
            yield from walk(item, depth - 1)
        elif item.is_file():
            yield item

def active_roots():
    for name in BASE:
        path = ROOT / name
        if path.is_dir():
            yield 'base', path
        else:
            print('MISSING_BASE', name)
    for number in IDS:
        found = False
        for path in sorted(ROOT.glob(f'cl{number}_*')):
            if allowed(path) and path.is_dir() and not path.is_symlink():
                found = True
                yield str(number), path
        if not found:
            print('NO_PERMITTED_ROOT', number)

def inventory():
    for kind, root in active_roots():
        print('ROOT', kind, root.relative_to(ROOT).as_posix())
        depth = 4 if root.name.startswith('cl131_') else 2
        for file in walk(root, depth):
            suffix = file.suffix.lower()
            if kind == 'base':
                if (suffix not in CODE_EXT or not TOPIC.search(file.name)) and (
                        suffix not in REF_EXT or not DOC.search(file.name)):
                    continue
            elif suffix not in CODE_EXT and (suffix not in REF_EXT or not DOC.search(file.name)):
                continue
            print('FILE', kind, file.relative_to(ROOT).as_posix())

def evidence(list_path):
    for line in list_path.read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        rel, selector = line.split('|', 1)
        file = ROOT / rel
        resolved = file.resolve()
        if not allowed(file) or not allowed(resolved) or not resolved.is_relative_to(ROOT):
            raise ValueError('path excluded')
        exact_additional = (
            len(file.relative_to(ROOT).parts) == 2 and file.parent.name in
            {'cl779_wayformer_amendment_03_packing', 'cl134_registration_amendment'})
        named = set(BASE)
        permitted = resolved.relative_to(ROOT).parts[0]
        if not (exact_additional or permitted in named
                or any(permitted.startswith(f'cl{number}_') for number in IDS)):
            raise ValueError('root outside CL784 scope')
        data = file.read_bytes()
        rows = data.decode('utf-8-sig', errors='replace').splitlines()
        print(f'FILE {rel} SHA256 {hashlib.sha256(data).hexdigest()} LINES {len(rows)}')
        chosen = set()
        for group in selector.split(','):
            if group == '*':
                chosen.update(range(1, len(rows) + 1))
            else:
                start, _, stop = group.partition('-')
                a, b = int(start), int(stop or start)
                chosen.update(range(a, min(b, len(rows)) + 1))
        for n in sorted(chosen):
            print(f'{n}: {rows[n-1]}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['inventory', 'evidence'])
    parser.add_argument('input', nargs='?', type=Path)
    a = parser.parse_args()
    if a.mode == 'inventory':
        inventory()
    else:
        evidence(a.input)
