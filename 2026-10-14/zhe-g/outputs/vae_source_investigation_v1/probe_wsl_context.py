"""Read only narrow context around the two z_stats shell-history references."""
import hashlib
import json
from pathlib import Path
import re

path = Path('/home/thsxw/.bash_history')
data = path.read_bytes()
lines = data.decode('utf-8', errors='replace').splitlines()
redact = re.compile(r'password|passwd|secret|api[_-]?key|bearer|access[_-]?token', re.I)
focus = re.compile(r'z_stats|z_stats_path|use_z_norm', re.I)
selected = set()
for index, line in enumerate(lines):
    if focus.search(line):
        selected.update(range(max(0, index - 15), min(len(lines), index + 16)))
result = {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
          'scope': '15 lines before/after z_stats-related history entries only; commands never executed',
          'lines': [{'line': i + 1, 'text': '[sensitive text omitted]' if redact.search(lines[i]) else lines[i][:600]}
                    for i in sorted(selected)], 'file_writes': False, 'model_forward': False}
print(json.dumps(result, ensure_ascii=True, indent=2))
