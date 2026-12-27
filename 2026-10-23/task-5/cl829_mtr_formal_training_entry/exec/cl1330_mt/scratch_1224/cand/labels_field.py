import json
from pathlib import Path
d = json.loads(Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/RELEASE_CANDIDATE_MTR_WOMD_20261224.json').read_bytes())
print(json.dumps(d['labels'], indent=1)); print(d['interpreter'], d['uid'], d['host'])
