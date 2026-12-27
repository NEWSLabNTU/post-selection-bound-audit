from pathlib import Path
Q = Path(__file__).resolve().parents[1]
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit('rehearsal/hooks41.py',
     ("It also keeps a list of the label files opened: <rehearsal root>/opened_labels.txt.", "It also keeps a list of the label files opened, in args[\"note\"]."),
     ("self.note = Path(doc['rehearsal']['root']) / 'opened_labels.txt'", "self.note = Path(doc['rehearsal']['args']['note'])"))
edit('rehearsal/run41.py',
     ("    here = base / name\n    here.mkdir()\n", "    k = 1\n    while (base / ('%s_%02d' % (name, k))).exists():\n        k += 1\n    here = base / ('%s_%02d' % (name, k))\n    here.mkdir()\n"),
     ("args=dict(faults=faults, generated='none')", "args=dict(faults=faults, generated='none', note=str(here / 'opened_labels.txt'))"),
     ("    note = base / 'opened_labels.txt'\n    before = note.read_text().splitlines() if note.exists() else []\n", "    note = here / 'opened_labels.txt'\n"),
     ("note.read_text().splitlines()[len(before):] if", "note.read_text().splitlines() if"))
print('ok')
