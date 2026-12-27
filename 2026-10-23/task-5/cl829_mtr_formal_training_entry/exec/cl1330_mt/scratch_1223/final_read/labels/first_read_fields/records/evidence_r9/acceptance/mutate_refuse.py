"""Review 2. One new check taken out, then the author's run_refuse39.py unchanged. Usage: mutate_refuse.py <mutation> <seeds folder> <new folder>"""
import io
import runpy
import sys
from contextlib import redirect_stdout
H = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, H)
import made35
import check_extra39 as X
import endpoint39
import projection39

name = sys.argv[1]
if name == 'due':
    X.due = lambda e, passers: []
elif name == 'due_of_C':
    right = X.due_of_C
    X.due_of_C = lambda *a: ([], right(*a)[1])
elif name == 'band':
    right_pooled = endpoint39.pooled
    endpoint39.pooled = lambda docs, passers, n, band: right_pooled(docs, passers, n, True)
elif name == 'replicates':                      # the program itself puts the 2,000 means into the joint member
    right_t = endpoint39.together

    def leak(docs, passers):
        out = right_t(docs, passers)
        for s in out['seeds']:
            d = docs[int(s)]
            if d and 'replicates' in d:
                out['seeds'][s]['replicates'] = d['replicates']
        return out
    endpoint39.together = leak
elif name == 'absent_zero':                     # the program writes 0 where the reason stands, in the joint document
    right_p = projection39.together
    projection39.together = lambda *a, **k: (lambda o: dict(o, absent=dict(o['absent'], fixed6=0, magnitude_motion=0)))(right_p(*a, **k))
elif name != 'none':
    raise SystemExit('which?')
sys.argv = ['run_refuse39.py', sys.argv[3], sys.argv[2]]
box = io.StringIO()
try:
    with redirect_stdout(box):
        runpy.run_path(H + '/run_refuse39.py', run_name='__main__')
    code = None
except SystemExit as e:
    code = e.code
except Exception as e:
    code = 'stopped: %s %s' % (type(e).__name__, e)
lines = box.getvalue().splitlines()
print('mutation %-12s test exit %s  %s' % (name, code, lines[-1]))
for x in lines:
    if x.startswith('FAIL'):
        print('    the test notices:', x[5:][:150])
