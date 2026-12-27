"""Version 02 (r2; r1 DELIV_DEEPEN_B1_20261225.md refused at the gate, superseded stage, never handed over).  Assemble DELIV_DEEPEN_B1_20261225_r2.md from the prose draft, the tables built by build_tables_03.py and the claim files
(research 11, 2026-12-25; as deliv_1225b\\build_delivery_04.py).  Replaces @@TABLES@@ and @@CLAIMS@@ once each; drops the
claim ids in DROP (reserved, never used in the text); refuses a claim id used twice, a tag in the text without a claim,
any '@@' left over and any CR; new file only.
usage: python -I -B build_delivery_01.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLAIM_FILES = ('CLAIMS_PROSE_01.txt', 'CLAIMS_PROSE_02.txt', 'CLAIMS_PROSE_03.txt', 'TABLES_DEEP_B1_03_CLAIMS.txt')
DROP = {'N16'}


def text(name):
    return (HERE / name).read_text(encoding='utf-8').rstrip('\n')


draft = text('DRAFT_DEEPEN_B1.md.txt') + '\n'
for k in ('@@TABLES@@', '@@CLAIMS@@'):
    assert draft.count(k) == 1, k
lines = []
for name in CLAIM_FILES:
    for l in text(name).split('\n'):
        if l.strip() and l.split(' | ', 1)[0] not in DROP:
            lines.append(l)
out = draft.replace('@@TABLES@@', text('TABLES_DEEP_B1_03.md')).replace('@@CLAIMS@@', '\n'.join(lines))
assert '\r' not in out and '@@' not in out
block = out.split('```claims\n', 1)[1].split('\n```', 1)[0]
ids = [l.split(' | ', 1)[0] for l in block.splitlines() if l.strip()]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
used = set(re.findall(r'\[([CN]\d+)\]', out.split('```claims', 1)[0]))
missing = sorted(used - set(ids))
unused = sorted(set(ids) - used)
assert not missing, missing
p = HERE / 'DELIV_DEEPEN_B1_20261225_r2.md'
with open(p, 'xb') as f:
    f.write(out.encode('utf-8'))
print('WROTE', p.name, len(out.encode('utf-8')), hashlib.sha256(p.read_bytes()).hexdigest())
print('claims', len(ids), 'unused', unused)
