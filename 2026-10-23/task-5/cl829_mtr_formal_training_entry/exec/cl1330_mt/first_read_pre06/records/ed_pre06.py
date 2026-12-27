from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'rehearsal/pre06_53.py'
t = p.read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
one("""        pair = dict(truth=chain48.write(here / 'MADE_UP_TRUTH.npz', b.getvalue()), annotations=chain48.write(here / 'MADE_UP_ANNOTATIONS.json', issue41.wire(marks)))
""", """        chain48.write(here / 'MADE_UP_TRUTH.npz', b.getvalue())
        at = here
        if files:                                        # the made-up reader opens nothing outside its own root
            at = Path(root) / 'labels' / ('%s_%s' % (folder.name, which))
            at.mkdir()
        pair = dict(truth=chain48.write(at / 'MADE_UP_TRUTH.npz', b.getvalue()), annotations=chain48.write(at / 'MADE_UP_ANNOTATIONS.json', issue41.wire(marks)))
""")
p.write_text(t, 'utf-8', newline='\n')
print('ok')
