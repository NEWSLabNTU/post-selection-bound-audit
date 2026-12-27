"""Where does nl04/code.json differ from its compact form?  Lengths, last bytes, first differing offset (no content
beyond 40 bytes around it; the file holds only names and digests)."""
import json
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
for name in ('cl1329_keyan11/ndp_s5_port/nl04/code/code.json', 'cl1329_keyan11/ndp_s5_port/pcl04/code/code.json'):
    raw = (T5 / name).read_bytes()
    compact = json.dumps(json.loads(raw), sort_keys=True, separators=(',', ':')).encode() + b'\n'
    i = next((k for k, (a, b) in enumerate(zip(raw, compact)) if a != b), min(len(raw), len(compact)))
    print(name.split('/')[-3], 'len file', len(raw), 'len compact', len(compact), 'tail file', raw[-12:],
          'tail compact', compact[-12:], 'first diff at', i, raw[max(0, i - 20):i + 20], '|', compact[max(0, i - 20):i + 20])
