"""records/packing_same.txt: the receipt the disposition trial used on 241 against the one stored on 118, per seed"""
import re
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / 'scoring_prelaunch'))
from doclib import R, lines  # noqa: E402
stored = {m.group(2): m.group(1) for x in lines(R / 'score_gates_lookc_evidlist_01.txt') for m in [re.search(r'([0-9a-f]{64})  \./packing_s(0[67])/RECEIPT\.json$', x)] if m}
rows = []
for s in ('06', '07'):
    here = [m.group(1) for x in lines(H / ('records/disp_s%s.log' % s)) for m in [re.match(r'^([0-9a-f]{64})  \S*rehearsal_s%s/r3_full/packing/RECEIPT\.json$' % s, x)] if m]
    assert len(here) == 1 and here[0] == stored[s], (s, here, stored.get(s))
    rows.append('PACKING_SAME %s %s' % (s, here[0]))
(H / 'records/packing_same.txt').write_bytes(('\n'.join(rows) + '\n').encode())
print('\n'.join(rows))
