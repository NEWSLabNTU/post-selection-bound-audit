"""Print the input, label and inputs-related entries of the release draft: names, paths and digests only."""
import json
from pathlib import Path

Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
d = json.loads((Q / 'RELEASE_DRAFT_MTR_WOMD_20261223.json').read_bytes())
for k in ('inputs', 'labels', 'interpreter', 'science', 'counts', 'access_log', 'owner_ruling'):
    print(k, json.dumps(d.get(k), ensure_ascii=False, indent=1))
print('F of 06', json.dumps(d['ledgers']['20261006'], indent=1)[:1500])
