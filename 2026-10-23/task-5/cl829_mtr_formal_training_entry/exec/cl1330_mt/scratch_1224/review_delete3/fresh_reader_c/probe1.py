"""Primitives: number of names of a file while a removed name is still open elsewhere; symlinks possible or not; lexists."""
import os, subprocess, sys, time, _winapi
from pathlib import Path
HERE = Path(__file__).resolve().parent
w = HERE / 'probe1'
w.mkdir()
HOLD = HERE / 'hold2.py'


def held(p, seconds, share):
    q = subprocess.Popen([sys.executable, '-B', str(HOLD), str(p), str(seconds), str(share)], stdout=subprocess.PIPE, text=True)
    r = q.stdout.readline().strip()
    assert r == 'held', r
    return q


for hold_which in ('a', 'b'):
    d = w / ('links_' + hold_which)
    d.mkdir()
    (d / 'a').write_bytes(b'x' * 100)
    os.link(d / 'a', d / 'b')
    print('open is', hold_which, '| names before', os.lstat(d / 'b').st_nlink)
    q = held(d / hold_which, 2, 7)
    os.unlink(d / 'a')
    print('  right after unlink(a), a handle on', hold_which, 'is open: a there', os.path.lexists(d / 'a'), '| b.st_nlink', os.lstat(d / 'b').st_nlink)
    q.wait()
    time.sleep(.1)
    print('  handle closed: b.st_nlink', os.lstat(d / 'b').st_nlink)
try:
    os.symlink('links_a', w / 'sym_rel', target_is_directory=True)
    print('symlinks possible', os.readlink(w / 'sym_rel'))
except OSError as e:
    print('no symlinks', e)
print('lexists is', os.path.lexists, os.path.lexists.__module__)
base = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
print('BASE resolves to', os.path.realpath(base))
