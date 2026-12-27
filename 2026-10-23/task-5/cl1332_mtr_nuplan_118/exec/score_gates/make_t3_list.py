"""The 100 speed-list windows in file order as MTR window ids (window_id = digest of the canonical key).  usage: python -B make_t3_list.py OUT.json"""
import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scoring_prelaunch/bundle_s06_bound/candidate_01'))
from wfledger.storage import canonical, digest  # noqa: E402
src = Path(__file__).resolve().parents[3] / 'cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e'
rows = json.loads(raw)
out = []
for r in rows:
    rec, anchor, center = r['id'].split('|')
    out.append(digest(canonical(dict(recording_id=rec, anchor_us=int(anchor), center_id=center))))
assert len(set(out)) == len(out) == 100
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    json.dump(dict(source_sha256=hashlib.sha256(raw).hexdigest(), windows=out), f, indent=0)
print('ids', out[:2], rows[0])
