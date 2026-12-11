"""Print retained wrapper status and partial output without reissuing a scan."""

import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
host, = sys.argv[1:]
if host not in ('241', '243'):
    raise ValueError('Unknown CPU scan')
name = 'womd_attribution_241' if host == '241' else 'nuplan_membership_243_r2'
root = HERE / 'records' / name / 'ssh_log' / ('0001_10.4.42.' + host)
print('RETAINED_FILES', json.dumps(sorted(path.name for path in root.iterdir())))
for name in ('meta.json', 'stdout.txt', 'stderr.txt'):
    path = root / name
    print('RETAINED_RAW', path)
    print(path.read_text(encoding='utf-8') if path.is_file() else 'NOT_YET_RECORDED')
