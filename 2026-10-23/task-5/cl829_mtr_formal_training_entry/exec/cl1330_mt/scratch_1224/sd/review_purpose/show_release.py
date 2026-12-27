"""Print the structure of the made-up release of plain_04: no label entry is followed."""
import json
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2/plain_04/root/admin/RELEASE.json')
d = json.loads(R.read_bytes())
for k, v in d.items():
    if k in ('manifest', 'programs', 'conditions', 'disclosures'):
        print(k, type(v).__name__, len(v))
        continue
    t = json.dumps(v, ensure_ascii=False)
    print(k, ':', t[:1500])
