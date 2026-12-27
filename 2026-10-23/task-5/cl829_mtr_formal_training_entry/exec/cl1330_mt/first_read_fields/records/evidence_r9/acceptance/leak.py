"""Review 2. The program itself puts 2,000 replicate means into the pooled part of the joint member, under a neutral name. Which of the author's
tests notices? Usage: leak.py <seeds folder> <folder of version 38> <new folder>"""
import io
import runpy
import sys
from contextlib import redirect_stdout
from pathlib import Path
H = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, H)
import made38
import endpoint39
W, old, out = map(Path, sys.argv[1:4])
out.mkdir()
right = endpoint39.together


def leak(docs, passers):
    x = right(docs, passers)
    if x['pooled']:
        s = passers[0]
        for j, k in enumerate(endpoint39.NATIVE + endpoint39.PAIRS):
            x['pooled'][k]['means'] = [r[j] for r in docs[s]['replicates']]
    return x


endpoint39.together = leak
S = lambda *n: [str(W / x) for x in n]
for args in (['run_joint39.py', str(out / 'jointA'), *S('s06', 's07', 's08'), str(old / 'refA'), 'ppp'],
             ['run_endpoint39.py', str(out / 'jointA/aggregate'), *S('s06', 's07', 's08')],
             ['check_extra39.py', str(out / 'jointA/aggregate')] + sum(([str(W / s / 'receipts.json'), str(W / s)] for s in ('s06', 's07', 's08')), []),
             ['run_refuse39.py', str(out / 'refuse'), str(W)]):
    sys.argv, box, code = args, io.StringIO(), None
    try:
        with redirect_stdout(box):
            runpy.run_path(H + '/' + args[0], run_name='__main__')
    except SystemExit as e:
        code = e.code
    lines = box.getvalue().splitlines()
    print('%-20s exit %s | %s | %s' % (args[0], code, lines[-1], [x[5:140] for x in lines if x.startswith('FAIL')]))
