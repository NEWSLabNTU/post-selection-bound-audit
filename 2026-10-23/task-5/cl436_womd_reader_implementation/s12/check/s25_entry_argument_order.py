"""CL436, driver design r3: where entry.main accepts --release. The parser of dev33 only; no seed or joint is run.

Expectations, written before the run:
A  the usage of entry.py:3 (--release after the seed number): the parser exits 2, before anything is opened.
B  the options before the subcommand: the parser accepts them. The configuration path does not exist on purpose, so main
   fails at opening it (entry.py:58), returns 1, and creates no directory.
"""
import contextlib
import importlib
import io
import pathlib
import sys

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(S / 'stage/dev33'))
E = importlib.import_module('womdr.entry')
none = S / 'stage/NO_SUCH_PATH_s25'
head = ['--config', str(none / 'c.json'), '--mode', 'real', '--root', str(none / 'root')]
rel = ['--release', str(none / 'r.json'), '--release-sha', '0' * 64]
cases = [('A options after seed', head + ['seed', '20261006'] + rel, 2),
         ('B options before seed', head + rel + ['seed', '20261006'], 1)]
failed = 0
for name, argv, want in cases:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            rc = E.main(argv)
        except SystemExit as e:
            rc = e.code
    good = rc == want and not none.exists()
    failed += not good
    print('%s %s | rc %r, expected %d | last line: %s' % ('ok  ' if good else 'FAIL', name, rc, want,
                                                         (buf.getvalue().strip().splitlines() or [''])[-1][:160]))
print('## argument order: compared %d, failed %d' % (len(cases), failed))
sys.exit(1 if failed else 0)
