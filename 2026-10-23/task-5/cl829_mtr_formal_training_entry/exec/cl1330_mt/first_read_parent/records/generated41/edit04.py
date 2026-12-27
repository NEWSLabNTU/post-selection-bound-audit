import os
from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'rehearsal/generated41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("""        yield 'labels/truth.npz', out.close()[0]
        yield 'labels/annotations.json', wire(marks)
""", """        truth, marks = out.close()[0], wire(marks)
        for s in SEEDS:                                  # one pair per seed, as labels41.MadeUp takes them, with the same bytes
            yield 'labels/%d.npz' % s, truth
            yield 'labels/%d_annotations.json' % s, marks
""")
sub("""truth=at('shared', 'labels/truth.npz'),
                                                                    annotations=at('shared', 'labels/annotations.json')) for s in self.seeds}))""",
    """truth=at('shared', 'labels/%d.npz' % s),
                                                                    annotations=at('shared', 'labels/%d_annotations.json' % s)) for s in self.seeds}))""")
new = p.with_name('generated41.py.new')
new.write_text(t, 'utf-8', newline='\n')
os.replace(new, p)
p = Path(__file__).with_name('test_generated41.py')
t = p.read_text('utf-8')
sub("if not p.endswith('truth.npz')], [])", "if Path(p).parent.name != 'labels'], [])\npaths = [x['path'] for s in e['labels']['seeds'].values() for x in s.values()]\ncheck('one pair of label files per seed, the same bytes', [len(paths), len(set(paths)), len({Path(p).read_bytes() for p in paths})], [6, 6, 2])")
p.write_text(t, 'utf-8', newline='\n')
