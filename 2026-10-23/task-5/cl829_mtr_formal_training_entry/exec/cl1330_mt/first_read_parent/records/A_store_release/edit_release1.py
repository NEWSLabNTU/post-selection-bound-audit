from pathlib import Path
p = Path(__file__).with_name('release41.txt')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("# RULING_CL1177, line 31. The user's decision of 2026-12-13 23:34 on the order comparison.", "# RULING_CL1177, line 31: the order comparison, as the owner decided it on 2026-12-13 at 23:34.")
sub("""    def equal(self):
        for p, pin in self.files:
            need(hashed(p) == pin, 'file_digest')
""", """    def equal(self):
        for p, pin in self.files:
            need(pin is None or hashed(p) == pin, 'file_digest')
""")
sub("""    x, out = d['inputs'], []
""", """    x = d['inputs']
""")
sub("""            for k in ('closed', 'files', 'fit'):                         # each digest stands in the file before it
                keys(t[k], ('path',), 'tables')
                files.folders.append(absolute(t[k]['path']).parent)
""", """            for k in ('closed', 'files', 'fit'):                         # each digest stands in the file before it
                keys(t[k], ('path',), 'tables')
                files.files.append((absolute(t[k]['path']), None))
""")
sub("""    if not real:
        need(d['labels'].get('kind') == 'made-up' if type(d['labels']) is dict else False, 'labels')
        r = d['rehearsal']
""", """    need(type(d['labels']) is dict and text(d['labels'].get('kind')), 'labels')
    if not real:
        need(d['labels']['kind'] == 'made-up', 'labels')
        r = d['rehearsal']
""")
sub("""'outside_rehearsal')
    else:
        need(type(d['labels']) is dict and text(d['labels'].get('kind')), 'labels')
    base,""", """'outside_rehearsal')
    base,""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
