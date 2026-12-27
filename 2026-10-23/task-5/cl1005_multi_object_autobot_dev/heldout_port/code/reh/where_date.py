"""Where a date token occurs, without showing it: file, member, spelling, offset, kind of neighbours.  usage: CODE_DIR PRELABEL_CONFIG PATH..."""
import os, runpy, sys, zipfile
here = os.path.dirname(os.path.abspath(__file__))
code, cfg, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
src = open(here + '/check_run.py').read().split('res, info = {}, {}')[0]
g = {'__name__': 'x', '__file__': here + '/check_run.py'}
sys.argv = ['x', code, cfg]
exec(compile(src, 'check_run.py', 'exec'), g)
tok = g['tokens']()
print('tokens', {k: (len(v), sorted({len(x) for x in v})[:4]) for k, v in tok.items()})
for p in g['walk'](paths):
    blobs = [('file', open(p, 'rb').read())]
    if zipfile.is_zipfile(p):
        blobs += [(n, zipfile.ZipFile(p).read(n)) for n in zipfile.ZipFile(p).namelist()]
    for name, b in blobs:
        for t in tok['date']:
            for how, x in (('with -', t), ('with .', t.replace(b'-', b'.')), ('digits only', t.replace(b'-', b''))):
                i = b.find(x)
                if i >= 0:
                    n = b[max(0, i - 12):i] + b'[' + b'D' * len(x) + b']' + b[i + len(x):i + len(x) + 12]
                    print(os.path.relpath(p, paths[0]), name, how, 'offset', i, 'of', len(b), 'neighbours', n)
