"""Scan retained task requests for risky command syntax and inventory explicit evidence sources."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
PATTERNS = {'shell_destructive_or_privileged': re.compile(r'(?<![A-Za-z0-9_])(?:sudo|rm|rmdir|Remove-Item|Move-Item|pkill|killall|umount|sshfs)(?![A-Za-z0-9_])'),
            'process_signal': re.compile(r'\b(?:send_signal|SIGTERM|SIGKILL|kill)\b'),
            'python_namespace_mutation': re.compile(r'\b(?:mkdir|rename|replace|unlink|link)\(')}


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for part in iter(lambda: handle.read(2**20), b''):
            digest.update(part)
    return digest.hexdigest()


def main():
    records = HERE / 'records'
    sources = sorted(path for path in records.rglob('*') if path.is_file()
                     and path.name.startswith(('request', 'program')) and path.suffix in ('.txt', '.sh', '.py'))
    observations, inventory = [], []
    for path in sources:
        raw = path.read_bytes()
        inventory.append({'file': str(path), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
                          'role': 'tooling/request; classify against report premises'})
        for number, row in enumerate(raw.decode('utf-8', errors='replace').splitlines(), 1):
            matched = [name for name, pattern in PATTERNS.items() if pattern.search(row)]
            if matched:
                observations.append({'file': str(path), 'line': number, 'kinds': matched, 'raw': row[:2000]})
    result = {'scope': 'This task records/**/request* and program* files only; no other chat or task was searched',
              'request_files': len(sources), 'inventory': inventory, 'lexical_candidates': observations,
              'not_covered': ['Local tool calls not saved as request files are described manually in the report.',
                              'Encoded Python bodies are not decoded by this lexical scan; their exact bound sources are report premises.',
                              'Indirect library writes require strace. The known .nv mkdir violation is established by that trace, independently of command syntax.',
                              'This is not a claim that every lexical candidate ran or was destructive.']}
    target = records / 'scope_request_scan_cl829.json'
    with target.open('x', encoding='utf-8') as handle:
        json.dump(result, handle, sort_keys=True, ensure_ascii=False, indent=2)
        handle.write('\n')
    print('CL829_REQUEST_SCAN', json.dumps({'request_files': len(sources), 'lexical_candidates': len(observations),
          'report': str(target), 'sha256': sha(target), 'uncovered_categories': result['not_covered']}, sort_keys=True))


if __name__ == '__main__':
    main()
