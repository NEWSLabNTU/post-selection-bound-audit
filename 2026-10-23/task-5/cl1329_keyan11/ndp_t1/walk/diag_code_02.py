"""Is each code.json stored in the compact form entry30.version() hashes (json.dumps sort_keys, separators (',',':'),
plus newline)?  For nl04 (p01, 241), pcl04 (PC build) and the old staged package.  Reads the three files only."""
import hashlib, json
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
for name in ('cl1329_keyan11/ndp_s5_port/nl04/code/code.json', 'cl1329_keyan11/ndp_s5_port/pcl04/code/code.json',
             'cl1330_keyan10/ndp/s5_staged/code/code.json'):
    raw = (T5 / name).read_bytes()
    compact = json.dumps(json.loads(raw), sort_keys=True, separators=(',', ':')).encode() + b'\n'
    print(name, '| file', hashlib.sha256(raw).hexdigest()[:16], '| compact', hashlib.sha256(compact).hexdigest()[:16],
          '| same bytes', raw == compact, '| file starts', raw[:30])
