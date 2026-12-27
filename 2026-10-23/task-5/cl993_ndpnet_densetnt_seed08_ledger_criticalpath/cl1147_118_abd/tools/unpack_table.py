"""Write data/windows.jsonl from the fetch record and check its digest."""
import base64, gzip, hashlib, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H.parent / 'n0_entry/records/cl1147_fetch_table_01.txt').read_text(encoding='utf-8')
b = gzip.decompress(base64.b64decode(re.search(r'B64_BEGIN\n(.*?)\nB64_END', t.replace('\r', ''), re.S)[1])); d = hashlib.sha256(b).hexdigest()
assert d == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', d
(H / 'data').mkdir(exist_ok=True); (H / 'data/windows.jsonl').open('xb').write(b); print('table', len(b), d)
