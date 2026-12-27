"""Assemble MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md (research 11, 2026-12-25; as deliv_1225b\\build_delivery_04.py).
Replaces @@TABLE@@ (TABLE_PRIMARY_NDP_T1_a01.md, as written by prow_unpack_01.py) and @@CLAIMS@@ (CLAIMS_PROSE_P.txt
+ CLAIMS_TABLE_PRIMARY_NDP_T1_a01.txt) once each; refuses a claim id used twice, a tag in the text without a claim,
any '@@' left over and any CR; new file only.  usage: python -I -B build_delivery_p01.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def text(p):
    return p.read_text(encoding='utf-8').rstrip('\n')


draft = (HERE / 'DRAFT_MAINLINE_NDP_T1_PRIMARY_ROWS.md.txt').read_text(encoding='utf-8')
for k in ('@@TABLE@@', '@@CLAIMS@@'):
    assert draft.count(k) == 1, k
claims = '\n'.join(text(HERE / n) for n in ('CLAIMS_PROSE_P.txt', 'CLAIMS_TABLE_PRIMARY_NDP_T1_a01.txt'))
out = draft.replace('@@TABLE@@', text(HERE / 'TABLE_PRIMARY_NDP_T1_a01.md')).replace('@@CLAIMS@@', claims)
assert '\r' not in out and '@@' not in out
block = out.split('```claims\n', 1)[1].split('\n```', 1)[0]
ids = [l.split(' | ', 1)[0] for l in block.splitlines() if l.strip()]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
used = set(re.findall(r'\[([CN]\d+)\]', out.split('```claims', 1)[0]))
missing = sorted(used - set(ids))
unused = sorted(set(ids) - used)
assert not missing, missing
p = HERE / 'MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md'
with open(p, 'xb') as f:
    f.write(out.encode('utf-8'))
print('WROTE', p.name, len(out.encode('utf-8')), hashlib.sha256(p.read_bytes()).hexdigest())
print('claims', len(ids), 'unused', unused)
