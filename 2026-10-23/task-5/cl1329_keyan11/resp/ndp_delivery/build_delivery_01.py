"""Assemble MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md from the prose draft and the rendered tables (research 11,
2026-12-25).  Replaces @@TABLES@@ and @@TABLE_CLAIMS@@ once each; refuses a claim id used twice; new file only.
usage: python -I -B build_delivery_01.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
draft = (HERE / 'DRAFT_MAINLINE_RESPONSE_TABLE_NDPNET.md.txt').read_text(encoding='utf-8')
tables = (HERE / 'TABLES_NDPNET_20261225.md').read_text(encoding='utf-8').rstrip('\n')
claims = (HERE / 'CLAIMS_TABLES_NDPNET_20261225.txt').read_text(encoding='utf-8').rstrip('\n')
assert draft.count('@@TABLES@@') == 1 and draft.count('@@TABLE_CLAIMS@@') == 1
out = draft.replace('@@TABLES@@', tables).replace('@@TABLE_CLAIMS@@', claims)
assert '\r' not in out
block = out.split('```claims\n', 1)[1].split('\n```', 1)[0]
ids = [l.split(' | ', 1)[0] for l in block.splitlines() if l.strip()]
assert len(ids) == len(set(ids)), 'duplicate claim id'
used = set(re.findall(r'\[([CN]\d+)\]', out.split('```claims', 1)[0]))
missing = sorted(used - set(ids))
unused = sorted(set(ids) - used)
assert not missing, missing
p = HERE / 'MAINLINE_RESPONSE_TABLE_NDPNET_20261225.md'
with open(p, 'xb') as f:
    f.write(out.encode('utf-8'))
print('WROTE', p.name, len(out.encode('utf-8')), hashlib.sha256(p.read_bytes()).hexdigest())
print('claims', len(ids), 'unused', unused)
