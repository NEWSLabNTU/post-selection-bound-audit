"""Assemble MAINLINE_REJOIN_RESP_20261225_r3.md (r3: C91/C92 bound to the append record, the gate refuses the log
itself as a protected-looking path; r2 refused at the gate, r1 corrected after the first build; neither handed over; r1 output
MAINLINE_REJOIN_RESP_20261225.md was never handed over) from the prose draft, the AutoBot and Wayformer tables and the claim
files (research 11, 2026-12-25; as resp\\ndp_delivery\\build_delivery_01.py).  Replaces @@TABLES_AB@@, @@TABLES_WF@@
and @@CLAIMS@@ once each; the tables' '### ' headings become '#### ' (they sit under '### <model>'); refuses a claim
id used twice, a tag in the text without a claim, any '@@' left over and any CR; new file only.
usage: python -I -B build_delivery_04.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MD = HERE.parent / 'resp' / 'model_delivery'


def text(p):
    return p.read_text(encoding='utf-8').rstrip('\n')


def tables(p):
    return '\n'.join('#' + l if l.startswith('### ') else l for l in text(p).split('\n'))


draft = (HERE / 'DRAFT_MAINLINE_REJOIN_RESP.md.txt').read_text(encoding='utf-8')
for k in ('@@TABLES_AB@@', '@@TABLES_WF@@', '@@CLAIMS@@'):
    assert draft.count(k) == 1, k
claims = '\n'.join(text(p) for p in (HERE / 'CLAIMS_PROSE.txt', HERE / 'CLAIMS_PROSE_B.txt',
                                     MD / 'CLAIMS_TABLES_AUTOBOT_20261225.txt',
                                     MD / 'CLAIMS_TABLES_WAYFORMER_20261225.txt'))
out = (draft.replace('@@TABLES_AB@@', tables(MD / 'TABLES_AUTOBOT_20261225.md'))
            .replace('@@TABLES_WF@@', tables(MD / 'TABLES_WAYFORMER_20261225.md'))
            .replace('@@CLAIMS@@', claims))
assert '\r' not in out and '@@' not in out
block = out.split('```claims\n', 1)[1].split('\n```', 1)[0]
ids = [l.split(' | ', 1)[0] for l in block.splitlines() if l.strip()]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
used = set(re.findall(r'\[([CN]\d+)\]', out.split('```claims', 1)[0]))
missing = sorted(used - set(ids))
unused = sorted(set(ids) - used)
assert not missing, missing
p = HERE / 'MAINLINE_REJOIN_RESP_20261225_r3.md'
with open(p, 'xb') as f:
    f.write(out.encode('utf-8'))
print('WROTE', p.name, len(out.encode('utf-8')), hashlib.sha256(p.read_bytes()).hexdigest())
print('claims', len(ids), 'unused', unused)
