"""What check43.py answers itself without saying so in its output: the same stand-in, with every answer counted by name. check() is the real one."""
import json, os, sys
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
HERE = Path(__file__).resolve().parent
src = (R / 'candidate/check43.py').read_text('utf-8')
txt = (R / 'candidate/check43.txt').read_text('utf-8')
for w in ('versions', '3.10.22', 'interpreter', 'uid', 'host', '0600', 'RELEASE.json', 'root_in_use', '/root', 'lexists', '__pycache__'):
    print('%-14s in the output: %d   in the program: %d' % (w, txt.count(w), src.count(w)))
sys.path.insert(0, str(R / 'code'))
import release41 as r
seen = []
real = os.path.lexists
os.path.lexists = lambda p: seen.append((str(p), real(p))) or real(p)
sys.argv = ['check43.py', str(R / 'candidate/made_up/MADE_UP_RELEASE.json'), str(R / 'candidate/made_up/MADE_UP_RULING.txt')]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(src, 'check43.py', 'exec'), dict(__name__='x'))
print('same output as the kept one:', buf.getvalue() == txt)
print('asked of THIS PC with a Linux path:', sorted(set(seen)))
print('drive of the question:', os.path.abspath('/home/thsxw/mtr_womd_first_read_run1/root'))
