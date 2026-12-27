"""test2.py: what one process keeps between two sets, and arguments that must be refused."""
import sys, tempfile
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
LOG = []
def check(name, observed, expected):
    LOG.append(observed == expected)
    print(('ok   ' if LOG[-1] else 'FAIL ') + name + '\n       observed ' + repr(observed) + '\n       expected ' + repr(expected), flush=True)
def refused(name, kind, f, *a, **k):
    try: f(*a, **k); x = 'taken'
    except Exception as e: x = type(e).__name__
    check('must be refused: ' + name, x, kind)
digest = lambda made: M.H(b''.join(v.tobytes() for r in made.rows(M.SEEDS[2]) for a in (r.F, r.C, r.O, r.O_CERT) for v in a.values()))
plain = M.d.made35.window, M.d.made35.certificate
first = digest(M.Made())
other = digest(M.Made(('menus', 'still')))
check('a set of another kind is another set', other != first, True)
check('made35.window and certificate are the original ones again', (M.d.made35.window, M.d.made35.certificate) == plain, True)
check('the plain set is the same after it', digest(M.Made()), first)
check('fit29 modules come from Q/code', {str(Path(m.__file__).parent) for k, m in sys.modules.items() if k.startswith('fit29.')}, {str(Q / 'code/fit29')})
refused('two gate letters', 'ValueError', M.Made, (), 'pp')
refused('an unknown gate letter', 'ValueError', M.Made, (), 'ppx')
refused('a folder that exists', 'FileExistsError', M.build, Path(__file__).parent)
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
