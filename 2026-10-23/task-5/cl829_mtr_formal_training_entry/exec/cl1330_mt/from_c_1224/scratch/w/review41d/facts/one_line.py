"""The one-line change of proposal/main_no_label_rows.diff, in my copy n/ only."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'n/code/fit29/main.py'
t = p.read_text('utf-8')
a, b = 'need(m.ego==m.slots[0] and m.selected_ids is not None)', 'need(m.ego==m.slots[0])'
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
print('ok', p)
