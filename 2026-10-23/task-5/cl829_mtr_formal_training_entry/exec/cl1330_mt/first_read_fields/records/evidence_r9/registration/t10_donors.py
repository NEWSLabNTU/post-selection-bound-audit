"""A3 item 6: is the donor digest that of item 12a? After item 12a has computed its cells, one donor of one window is changed in the list
that native.placebo() hands back. The digest is taken from that list by the entry, so nothing can notice."""
import json
from pathlib import Path
import made35 as d
import staged_r9 as staged, check_records39 as R
from fit29 import native
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
out = W / 'ff9_rev1' / ('donor_%d' % len(list((W / 'ff9_rev1').glob('donor_*'))))
real = native.placebo
def changed(lib, rows, seed):
    cells, draws = real(lib, rows, seed)
    i = next(i for i, p in enumerate(draws) if p); draws[i] = ((draws[i][0] + 1) % len(rows),) + draws[i][1:]
    return cells, draws
native.placebo = changed
view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, True, {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0})
z = staged.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, d.Folder(out), binding)
p, good = z.projection, json.loads((W / 'ff9_t4/s06/F_projection').read_bytes().partition(b'\n')[0])['document']
print('projection', p['status'], 'equal', p['donor_sequence']['equal'], '| digest that of the good run', p['donor_sequence']['item12_sha256'] == good['donor_sequence']['item12_sha256'])
print('item 12a record same bytes', (out / 'F_product').read_bytes() == (W / 'ff9_t4/s06/F_product').read_bytes(), '| donor cells same', p['point']['donor']['donor'] == good['point']['donor']['donor'])
print('check_records39', R.verdict(out)[:4])
