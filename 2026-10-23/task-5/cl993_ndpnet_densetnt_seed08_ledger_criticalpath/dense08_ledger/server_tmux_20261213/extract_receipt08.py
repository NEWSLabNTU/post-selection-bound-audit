"""Writes the 08 completion receipt (exact bytes as fetched) beside this file and checks its SHA-256 against the HANDOFF line in the observer log. Usage: <python> -B extract_receipt08.py"""
import hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent
raw = (H.parents[1] / 'n0_entry/records/receipt08_133_20261213.txt').read_bytes()
start = raw.index(b'--- remote output ---') + len(b'--- remote output ---')
start += len(raw[start:]) - len(raw[start:].lstrip(b'\r\n'))
body = raw[start:raw.index(b'--- end ---', start)]
want = re.search(r'EVENT h118 .*"receipt_sha256": "([0-9a-f]{64})"', (H / 'observe08_r2_20261213_02.log').read_text(encoding='utf-8')).group(1)
got = hashlib.sha256(body).hexdigest(); print('receipt', len(body), 'bytes', got, 'handoff', want, 'equal', got == want)
assert got == want
json.loads(body)
with (H / 'receipt08_formal_20261008.complete.json').open('xb') as f:
    f.write(body)
