import contextlib, io, json, os, subprocess, sys
from pathlib import Path
import mk
PY, H = sys.executable, Path(__file__).resolve().parent
def sh(w, words, utf8=True, enc=None):
    env = dict(os.environ); env.pop('PYTHONUTF8', None); env.pop('PYTHONIOENCODING', None)
    if enc: env['PYTHONIOENCODING'] = enc
    r = subprocess.run([PY, '-B', *(['-X', 'utf8'] if utf8 else []), str(H / 'driver.py'), str(w), 'delete', mk.SHA, str(words)], capture_output=True, env=env)
    return r.returncode, (r.stdout + r.stderr).decode('gbk', 'replace').splitlines()[-1][:200], len(mk.lines(w) or [])
# a file that is gone when its turn comes: listed by the script, taken away by somebody else before the script looks at it
w = mk.make('V_vanish', entries=3, folders=2, files=2)
sys.argv = ['driver.py', str(w)]
import driver
m = driver.m; k, n = m.kind, [0]; p = m.long(str(w / 'scratch/w/e00/run000/sub/f0001.bin')); c = m.check
def check():
    r = c(); n[0] = 1; return r
def kind(q):
    if n[0] and q == p and os.path.exists(p): os.unlink(p)
    return k(q)
m.check, m.kind = check, kind
o = io.StringIO()
with contextlib.redirect_stdout(o): rc = m.main(['delete', mk.SHA, str(w / 'words.txt')])
L = mk.lines(w); print('V: exit', rc, L[-1]['removed'], 'entries left', L[-1]['after']['entries_there'], 'of 3')
# words as PowerShell 5.1 may write them, call without -X utf8, other code pages
w = mk.make('W_words', entries=1, folders=1, files=1); (w / 'u16.txt').write_text('删', 'utf-16'); print('W utf-16 words', sh(w, w / 'u16.txt'))
for enc in ('cp936', 'cp1252'):
    w = mk.make('W_' + enc, entries=1, folders=1, files=1); print('W', enc, 'without -X utf8', sh(w, w / 'words.txt', False, enc))
real = [1]
