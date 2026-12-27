"""Second look, answer two: the stand-in must reach C whatever its gate says, and ids that are a kind of str are taken.
Usage: edit17.py <folder with code/>"""
import os, sys
from pathlib import Path
R = Path(sys.argv[1])


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)


change('code/prelabel41.py',
       ("    z = c.stage(src, doc, seed, table, draws,",
        "    far = copy.copy(src)                                 # the gate means nothing on a stand-in: a far constant velocity lets it pass, so all that\n"
        "    far.cv = [None if x is None else x + 100. for x in src.cv]     # comes behind it, C included, is run as well\n"
        "    z = c.stage(far, doc, seed, table, draws,"),
       ("    need(z.failure is None and not staged.unfinished(z), 'stage_on_the_stand_in')",
        "    need(z.failure is None and 'C' in z.receipts and not staged.unfinished(z), 'stage_on_the_stand_in')"))
t = (R / 'code/prelabel41.py').read_text('utf-8')
assert '\nimport importlib\n' in t and '\nimport copy\n' not in t
change('code/prelabel41.py', ('\nimport importlib\n', '\nimport copy\nimport importlib\n'))
change('code/seed41.py', ("all(type(x) is str for x in a['selected'])", "all(isinstance(x, str) for x in a['selected'])"))
print('ok')
