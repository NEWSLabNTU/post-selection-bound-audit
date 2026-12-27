"""code/config_N2_06.json from the approved config_N1_02.json: product N2, 3,150,786 rows a seed, seed 06 alone, the measured number of processes. Prints every key that differs. Usage: make_config.py <processes 1|2|3>"""
import hashlib, json, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; src = H.parents[1] / 'cl1185_approval_243_n1zero_frames_and_118_plan/files/config_N1_02.json'; raw = src.read_bytes(); assert hashlib.sha256(raw).hexdigest() == '17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457'
a = json.loads(raw); b = json.loads(raw); b.update(product='N2', expected_rows=3150786, order=[20261006], trial=[int(sys.argv[1])]); assert b['trial'][0] in (1, 2, 3)
for k in a:
    if a[k] != b[k]: print('CHANGED', k, a[k], '->', b[k])
t = json.dumps(b, indent=1) + '\n'; (H / 'code/config_N2_06.json').write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest())
