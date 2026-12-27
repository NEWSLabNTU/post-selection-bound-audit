"""Wrong versions of the changed seed41.py, each in a copy of q/: the new tests must refuse every one. Usage: mutate.py <this folder>"""
import shutil
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
CASES = dict(
    today=None,                                          # the delivered program
    no_compare=("    return [arm for arm, x in pairs.items() if False not in x and (None in x or x[0] != x[1])]\n", "    return []\n"),
    no_owner=("'' if n == 1 else '_of_%02d' % n", "''"),
    not_named=("open=staged.unfinished(out) + ['C'] * bool(out.failure), ", "open=staged.unfinished(out), "),
    by_name=("bare = wire(dict(json.loads(line), arm='any'))", "bare = wire(json.loads(line))"))
for name, piece in CASES.items():
    new = M / ('q_' + name)
    shutil.copytree(M / 'q', new)
    p = new / 'code/seed41.py'
    text = (M / 'seed41_delivered.py').read_bytes().decode('utf-8') if piece is None else p.read_bytes().decode('utf-8')
    if piece:
        assert text.count(piece[0]) == 1, (name, text.count(piece[0]))
        text = text.replace(*piece)
    p.write_bytes(text.encode('utf-8'))
print('done')
