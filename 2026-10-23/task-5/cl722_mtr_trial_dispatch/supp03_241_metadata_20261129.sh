set -euo pipefail
nvidia-smi -L
date -Ins
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import json
from collections import Counter
from pathlib import Path

root = Path('/mnt/evo/thsxw/womd_train')
for name in ('raw', 'converted_v2', 'cache_v2'):
    selected = root / name
    data = {'path': str(selected), 'exists': selected.exists(), 'symlink': selected.is_symlink()}
    if data['symlink']:
        data['target'] = str(selected.readlink())
    elif selected.is_dir():
        entries = list(selected.iterdir())
        data['entry_types'] = dict(Counter('symlink' if a.is_symlink() else 'dir' if a.is_dir() else a.suffix
                                          for a in entries))
        if name == 'raw':
            data['training_regular_files'] = sum(a.is_file() and not a.is_symlink() and 'training' in a.name
                                                 for a in entries)
    print('CL722_WOMD_METADATA_PATH', json.dumps(data, sort_keys=True))
PY
date -Ins
