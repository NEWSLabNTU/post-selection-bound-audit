import sys
from pathlib import Path
def sub(p, pairs):
    t = Path(p).read_text('utf-8')
    for a, b in pairs:
        n = t.count(a); print('observed', n, 'expected 1 |', a[:60])
        if n != 1: sys.exit(1)
        t = t.replace(a, b)
    Path(p).write_text(t, 'utf-8', newline='\n')
sub('external_review/make_question42.py', [("    return t.replace('服务器 服务器', '服务器')", "    return re.sub(r' ?服务器 ?', '服务器', t)")])
sub('../scratch_1224/walk/walk_body_2.md', [("joint41.py | parts = {s: staged.restore(x['handed'], reader(x['folders']), src.index) for s, x in states.items()}}}", "joint41.py | parts = {s: staged.restore(x['handed']}}")])
