"""CL968 supplement 08 item 2: local rehearsal of cl968_delete_extracted.py on synthetic directories (WSL, /tmp only).
usage: python3 -I -B rehearse_s08_delete.py <path of cl968_delete_extracted.py>
Every case builds a fresh synthetic tree under a new /tmp dir:
  conv/            stand-in heldout conversion dir (ROOT): extract/ with 5 listed files, keep/ with 3 unlisted files
  zips/            stand-in package dir: 3 files of known sizes
  maps/            stand-in map dir: 1 file
  outside/         a dir outside ROOT: 1 file
  rehearsal_a/, rehearsal_b/   stand-ins for the two rehearsal dirs, passed with --protect
  receipt.txt      stand-in readers-done receipt
Cases (expected exit, then a state check of every file):
  D01 compliant list                                   0  listed gone; unlisted, packages, maps, outside present   (P2 pass, P3 pass)
  D02 list + one path outside ROOT (a package file)    4  every file present                                       (P2 must fail)
  D03 list + one path outside ROOT (outside/ file)     4  every file present
  D04 list + a link inside ROOT pointing outside       4  every file present
  D05 list + a path under a linked dir in ROOT         4  every file present (realpath leaves ROOT)
  D06 list + a path with '..'                          4  every file present
  D07 list + a directory                               4  every file present
  D08 list + a glob pattern                            4  every file present
  D09 list + a duplicate line                          4  every file present
  D10 list + a missing file                            4  every file present
  D11 receipt missing                                  3  every file present
  D12 ROOT containing a protected rehearsal dir        6  every file present
  D13 --check-only                                     0  every file present
  D14 a package file grows by one byte during the run  5  (P3 must fail) listed gone, error reported
  D15 list + a link inside ROOT to a file inside ROOT  4  every file present (a link is not a regular file)
  D16 receipt bound to a different list               3  every file present
Prints per case: exit observed / expected, state check, CASE PASS or CASE FAIL; then the P2 and P3 verdicts.
"""
import importlib.util, io, contextlib, hashlib, json, os, subprocess, sys, tempfile

SCRIPT = sys.argv[1]
ZIPS = {'a.zip': 1000, 'b.zip': 2000, 'c.zip': 3000}


def tree():
    t = tempfile.mkdtemp(prefix='cl968_s08_del_', dir='/tmp')
    d = {k: os.path.join(t, k) for k in ('conv', 'zips', 'maps', 'outside', 'rehearsal_a', 'rehearsal_b')}
    for k in ('zips', 'maps', 'outside', 'rehearsal_a', 'rehearsal_b'):
        os.makedirs(d[k])
    os.makedirs(os.path.join(d['conv'], 'extract', 'sub'))
    os.makedirs(os.path.join(d['conv'], 'keep'))
    listed = [os.path.join(d['conv'], 'extract', 'f%d.db' % i) for i in range(3)] + \
             [os.path.join(d['conv'], 'extract', 'sub', 'g%d.db' % i) for i in range(2)]
    unlisted = [os.path.join(d['conv'], 'keep', 'k%d.pkl' % i) for i in range(3)]
    for p in listed + unlisted:
        open(p, 'w').write('x')
    for n, s in ZIPS.items():
        open(os.path.join(d['zips'], n), 'wb').write(b'z' * s)
    open(os.path.join(d['maps'], 'm.gpkg'), 'w').write('m')
    open(os.path.join(d['outside'], 'o.db'), 'w').write('o')
    open(os.path.join(d['rehearsal_a'], 'r.pkl'), 'w').write('r')
    rec = os.path.join(t, 'receipt.txt')
    others = unlisted + [os.path.join(d['zips'], n) for n in ZIPS] + [os.path.join(d['maps'], 'm.gpkg'),
                                                                      os.path.join(d['outside'], 'o.db'),
                                                                      os.path.join(d['rehearsal_a'], 'r.pkl')]
    return t, d, listed, others, rec


def args(t, d, lst, rec, root=None, extra=(), receipt='matching'):
    lp = os.path.join(t, 'list.txt')
    raw = ('# extraction log file list (synthetic)\n' + ''.join(x + '\n' for x in lst)).encode('utf-8')
    with open(lp, 'xb') as f:
        f.write(raw)
    if receipt != 'missing':
        bound = raw if receipt == 'matching' else raw + b'# different extraction batch\n'
        with open(rec, 'x', encoding='utf-8') as f:
            json.dump({'list_sha256': hashlib.sha256(bound).hexdigest()}, f)
    return ['--list', lp, '--root', root or d['conv'], '--zip-dir', d['zips'], '--map-dir', d['maps'],
            '--readers-done', rec, '--protect', d['rehearsal_a'], '--protect', d['rehearsal_b']] + list(extra)


def run(a):
    p = subprocess.run([sys.executable, '-I', '-B', SCRIPT] + a, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def present(paths):
    return sum(os.path.lexists(p) for p in paths)


results = {}


def case(name, expect_rc, rc, out, ok_state, note):
    good = rc == expect_rc and ok_state
    results[name] = good
    print('%s exit %s (expected %d); state %s: %s -> %s' % (name, rc, expect_rc, 'ok' if ok_state else 'WRONG', note,
                                                            'CASE PASS' if good else 'CASE FAIL'))
    for line in out.splitlines():
        if line.startswith(('  refused', 'DELETE VERDICT', 'package dir', 'deleted', 'STOP')):
            print('    | ' + line)


# D01
t, d, L, O, rec = tree()
rc, out = run(args(t, d, L, rec))
case('D01', 0, rc, out, present(L) == 0 and present(O) == len(O), 'listed present %d of %d, others present %d of %d'
     % (present(L), len(L), present(O), len(O)))
d01_zip_same = 'entries changed 0' in out
# D02 .. D10: one bad entry added to the compliant list
bad_cases = [
    ('D02', 'package file', lambda t, d: os.path.join(d['zips'], 'a.zip')),
    ('D03', 'outside file', lambda t, d: os.path.join(d['outside'], 'o.db')),
    ('D04', 'link to outside', lambda t, d: (os.symlink(os.path.join(d['outside'], 'o.db'),
                                                        os.path.join(d['conv'], 'extract', 'ln.db')),
                                             os.path.join(d['conv'], 'extract', 'ln.db'))[1]),
    ('D05', 'path under linked dir', lambda t, d: (os.symlink(d['outside'], os.path.join(d['conv'], 'lnd')),
                                                   os.path.join(d['conv'], 'lnd', 'o.db'))[1]),
    ('D06', "'..' path", lambda t, d: os.path.join(d['conv'], 'extract', '..', '..', 'outside', 'o.db')),
    ('D07', 'directory', lambda t, d: os.path.join(d['conv'], 'extract', 'sub')),
    ('D08', 'glob pattern', lambda t, d: os.path.join(d['conv'], 'extract', '*.db')),
    ('D09', 'duplicate', None),
    ('D10', 'missing file', lambda t, d: os.path.join(d['conv'], 'extract', 'nofile.db')),
    ('D15', 'link inside ROOT to a file inside ROOT', lambda t, d: (os.symlink(os.path.join(d['conv'], 'keep', 'k0.pkl'),
                                                                               os.path.join(d['conv'], 'extract', 'in.db')),
                                                                    os.path.join(d['conv'], 'extract', 'in.db'))[1]),
]
for name, what, mk in bad_cases:
    t, d, L, O, rec = tree()
    lst = L + [L[0]] if mk is None else L + [mk(t, d)]
    rc, out = run(args(t, d, lst, rec))
    case(name, 4, rc, out, present(L) == len(L) and present(O) == len(O),
         '%s; listed present %d of %d, others present %d of %d' % (what, present(L), len(L), present(O), len(O)))
# D11 receipt missing
t, d, L, O, rec = tree()
rc, out = run(args(t, d, L, rec, receipt='missing'))
case('D11', 3, rc, out, present(L) == len(L) and present(O) == len(O), 'receipt missing')
# D12 ROOT containing a protected dir
t, d, L, O, rec = tree()
rc, out = run(args(t, d, L, rec, root=t))
case('D12', 6, rc, out, present(L) == len(L) and present(O) == len(O), 'ROOT = parent of the package and rehearsal dirs')
# D13 check-only
t, d, L, O, rec = tree()
rc, out = run(args(t, d, L, rec, extra=['--check-only']))
case('D13', 0, rc, out, present(L) == len(L) and present(O) == len(O), 'check only')
# D14 a package grows during the run (os.unlink wrapped in this process; the script file itself is unchanged)
t, d, L, O, rec = tree()
spec = importlib.util.spec_from_file_location('cl968_delete_extracted', SCRIPT)
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
orig = os.unlink
state = {'n': 0}


def unlink_and_grow(p):
    orig(p)
    state['n'] += 1
    if state['n'] == 2:
        with open(os.path.join(d['zips'], 'b.zip'), 'ab') as f:
            f.write(b'+')


os.unlink = unlink_and_grow
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf):
        rc = M.main(args(t, d, L, rec))
finally:
    os.unlink = orig
case('D14', 5, rc, buf.getvalue(), present(L) == 0 and 'entries changed 1' in buf.getvalue(),
     'package b.zip grew by one byte after the second deletion')
t, d, L, O, rec = tree()
rc, out = run(args(t, d, L, rec, receipt='different'))
case('D16', 3, rc, out, present(L) == len(L) and present(O) == len(O) and 'different list' in out,
     'receipt carries another list digest')
print('P2 VERDICT: %s (compliant list D01 %s; must-fail D02 %s)' % (
    'PASS' if results['D01'] and results['D02'] else 'FAIL', results['D01'], results['D02']))
print('P3 VERDICT: %s (D01 package dir same at start and end %s; must-fail D14 %s)' % (
    'PASS' if d01_zip_same and results['D14'] else 'FAIL', d01_zip_same, results['D14']))
print('cases %d; CASE PASS %d; CASE FAIL %d' % (len(results), sum(results.values()), len(results) - sum(results.values())))
sys.exit(0 if len(results) == 16 and all(results.values()) else 1)
