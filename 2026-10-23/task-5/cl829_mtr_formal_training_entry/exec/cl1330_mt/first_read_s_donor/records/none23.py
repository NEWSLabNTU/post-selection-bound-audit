"""A copy of code/ and rehearsal/ with the one line of proposal/main_no_label_rows.diff and 'no_label_rows' in the made-up release; the entry is
then run with run41.py plain on it. Usage: none23.py <new folder>"""
import shutil
import sys
from pathlib import Path

Q, new = Path(__file__).resolve().parents[1], Path(sys.argv[1])
for part in ('code', 'rehearsal'):
    shutil.copytree(Q / part, new / part)
for name, a, b in (('code/fit29/main.py', 'need(m.ego==m.slots[0] and m.selected_ids is not None)', 'need(m.ego==m.slots[0])'),
                   ('rehearsal/issue41.py', "annotation_absent='empty_set'", "annotation_absent='no_label_rows'")):
    t = (new / name).read_text('utf-8')
    assert t.count(a) == 1, name
    (new / name).write_text(t.replace(a, b), 'utf-8', newline='\n')
    print('changed', name)
