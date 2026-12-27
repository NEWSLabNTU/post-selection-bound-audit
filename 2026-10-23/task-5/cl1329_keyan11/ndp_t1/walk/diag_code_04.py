"""Full digests: code.json file bytes and its compact form (json sort_keys, separators (',',':') + newline) for nl04
(p01) and pcl04 (PC build).  The T1 entry (entry30.version, training30.bind) hashes the compact form."""
import hashlib, json
from pathlib import Path

PORT = Path(__file__).resolve().parents[3] / 'cl1329_keyan11/ndp_s5_port'
for b in ('nl04', 'pcl04'):
    raw = (PORT / b / 'code/code.json').read_bytes()
    compact = json.dumps(json.loads(raw), sort_keys=True, separators=(',', ':')).encode() + b'\n'
    assert compact == raw + b'\n'
    print(b, 'file', hashlib.sha256(raw).hexdigest(), 'compact', hashlib.sha256(compact).hexdigest())
