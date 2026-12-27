"""After labels41.close(places): which ways to a file below a closed place, or to a label source, stop."""
import importlib, io, mmap, os, shutil, subprocess, sys, zipfile
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import labels41, ledger41
from store41 import sha
T = Path(sys.argv[1]).resolve(); T.mkdir(parents=True)
shut = T / 'converted'; shut.mkdir()
one = T / 'causal.tfrecord'; one.write_bytes(b'made up')
f = shut / 'a' ; f.mkdir(); f = f / 's.pkl'; f.write_bytes(b'made up')
np.save(shut / 'x.npy', np.zeros(3)); zipfile.ZipFile(shut / 'z.zip', 'w').writestr('a', 'b')
near = T / 'converted_not'; near.mkdir(); (near / 'k').write_bytes(b'k')
subprocess.run(['cmd', '/c', 'mklink', '/J', str(T / 'link'), str(shut)], capture_output=True)
os.link(f, T / 'hard')
labels41.close([str(one), str(shut)])
os.chdir(shut)
ways = dict(
    open=lambda: open(f, 'rb').read(), one=lambda: open(one, 'rb').read(), os_open=lambda: os.close(os.open(f, os.O_RDONLY)), read_bytes=lambda: f.read_bytes(), text=lambda: open(str(f)).read(),
    relative=lambda: open('a/s.pkl', 'rb').read(), dots=lambda: open(str(shut) + '/../converted/a/s.pkl', 'rb').read(), upper=lambda: open(str(f).upper(), 'rb').read(), as_bytes=lambda: open(os.fsencode(f), 'rb').read(),
    long_prefix=lambda: open('\\\\?\\' + str(f), 'rb').read(),
    np_load=lambda: np.load(shut / 'x.npy'), memmap=lambda: np.memmap(shut / 'x.npy', mode='r'), fromfile=lambda: np.fromfile(shut / 'x.npy'), loadtxt=lambda: np.loadtxt(f), zip=lambda: zipfile.ZipFile(shut / 'z.zip').read('a'),
    copy=lambda: shutil.copyfile(f, T / 'copied'), open_code=lambda: io.open_code(str(f)).read(), junction=lambda: open(T / 'link/a/s.pkl', 'rb').read(), store=lambda: ledger41.Files().get(f, sha(b'made up')),
    write=lambda: open(shut / 'new', 'xb').close(), hard_link=lambda: open(T / 'hard', 'rb').read(), child=lambda: subprocess.run([sys.executable, '-c', 'import sys;open(sys.argv[1]).read()', str(f)], check=True),
    stat=lambda: os.stat(f), listing=lambda: os.listdir(shut), neighbour=lambda: open(near / 'k', 'rb').read(),
    attach=lambda: labels41.attach(None, None, 1, []), made_up=lambda: labels41.MadeUp(None, dict(seeds={'1': {}}), 1, []), converted=lambda: labels41.Converted(None, {}, 1, []), kinds=lambda: labels41.KINDS['womd-converted'](None, {}, 1, []),
    scene=lambda: labels41.Scene(io.BytesIO(b'')), without_init=lambda: object.__new__(labels41.Converted), again=lambda: importlib.reload(labels41).attach)
for k, w in ways.items():
    try:
        try:
            w(); got = 'goes through'
        except Exception as e:
            got = 'an Exception: %s %s' % (type(e).__name__, e)
    except BaseException as e:
        got = 'STOPS ' + type(e).__name__
    print('%-14s %s' % (k, got[:110]))
