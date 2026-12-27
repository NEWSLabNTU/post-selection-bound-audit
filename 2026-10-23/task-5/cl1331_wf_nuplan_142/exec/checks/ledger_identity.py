"""PC. Pull the ledger identities out of the saved acceptance output and the saved 142 reading; refuse if the two disagree."""
import re, sys
from pathlib import Path
E = Path(__file__).resolve().parent.parent
a = (E / 'records/accept_formal.txt').read_text(encoding='utf-8-sig')
b = (E / 'records/final/final142.txt').read_text(encoding='utf-8-sig')
out = ['ledger    INDEX.json (142 = 241)    HEADER.json (142 = 241)    142 forward done    table of all 9638 files (142 = 241)']
for s in ('20261006', '20261007', '20261008'):
    i, h = re.search(r'PASS  W4 s%s: INDEX and HEADER equal on both hosts observed=\["(\w{64})", "(\w{64})"\]' % s, a).groups()
    t = re.search(r'PASS  W1 s%s: file table digest on both hosts\s+observed="(\w{64})"' % s, a).group(1)
    d = re.search(r'(\w{64})  /tmp3/thsxw_wf/wf1206/s%s\.done\.json' % s, b).group(1)
    assert i == re.search(r'(\w{64})  /tmp3/thsxw_wf/wf1206/s%s/INDEX\.json' % s, b).group(1)
    out.append('  '.join((s, i, h, d, t)))
with open(E / 'records/final/LEDGER_IDENTITY_20261225.txt', 'xb') as f:
    f.write(('\n'.join(out) + '\n').encode())
print('\n'.join(out))
