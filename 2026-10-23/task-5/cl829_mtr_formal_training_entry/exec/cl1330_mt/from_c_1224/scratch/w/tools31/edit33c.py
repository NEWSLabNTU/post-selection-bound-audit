"""The remaining test scripts of version 33 from version 32, by exact replacements."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def build(new, old, pairs):
    t = (F / old).read_text('utf-8')
    for a, b in (('made32', 'made33'), ('projection32', 'projection33'), ('profile32', 'profile33'), ('staged_r4', 'staged_r5'),
                 ('check_extra32', 'check_extra33'), ('run_seed32', 'run_seed33'), (old, new)):
        t = t.replace(a, b)
    for a, b in pairs:
        assert t.count(a) == 1, (new, t.count(a), a[:80])
        t = t.replace(a, b)
    (F / new).write_text(t, 'utf-8', newline='\n')

build('run_memory33.py', 'run_memory32.py', [])
build('run_seed33.py', 'run_seed32.py', [
('  big_D         one gain is made 1 m larger            other_donor   one donor index is changed before use\n',
 '''  paths_call, bias_call         seed() of either raises before its own guard
  donor_digest                  the digest of the donors of item 12a raises
  cert_stream, cert_call        item 12b on arm C raises in the stream or when called
  shift_FDE                     the per-window FDE number is moved by one window
  big_D, small_D, big_D_top1    one gain is made 1 m larger, smaller, larger in the Top-1 version
  other_donor   one donor index is changed before use
'''),
('''def larger(w):
    w.fields['min6'].d[3] += 1000.
    return w
''', '''def moved(method, by):
    def change(w):
        w.fields[method].d[3] += by
        return w
    return change
'''),
('''if 'big_D' in faults:
    projection33.window = tenth(projection33.window, larger)
''', '''for name, method, by in (('big_D', 'min6', 1000.), ('small_D', 'min6', -20000.), ('big_D_top1', 'top1', 1000.)):
    if name in faults:
        projection33.window = tenth(projection33.window, moved(method, by))
if 'cert_stream' in faults:
    profile33.again = tenth(profile33.again, stop)
if 'shift_FDE' in faults:
    right = staged.endpoint_gain
    staged.endpoint_gain = lambda fit, ends: d.np.roll(right(fit, ends), 1)
'''),
('''projection33.seed = spy
''', '''projection33.seed = stop if 'paths_call' in faults else spy
if 'donor_digest' in faults:
    projection33.C.donor_sequence_sha256 = stop
real12b = profile33.seed
profile33.seed = lambda *a: stop() if ('cert_call' if 'C' in a[4:] else 'bias_call') in faults else real12b(*a)
'''),
("reads=reads, log=sink.log, faults=faults,", "reads=reads, log=sink.log, faults=faults, unfinished=staged.unfinished(z),"),
("      '| unrecorded', z.unrecorded, '| C', z.failure)", "      '| 12b C', z.profile_C and z.profile_C['status'], z.profile_C and z.profile_C['failure'], '| unrecorded', z.unrecorded,\n      '| C', z.failure, '| only in this process', staged.unfinished(z))"),
])
build('run_joint33.py', 'run_joint32.py', [
('from fit29 import dual\n', 'from fit29 import dual\nfrom old_journal33 import without_fde\n'),
("(always | ({'C', 'C_product'} if g == 'p' else set()), {}, None))", "(always | ({'C', 'C_product', 'C_profile'} if g == 'p' else set()), {}, None))\n    d.check('%d: nothing is left in the process' % h['seed'], x['unfinished'], [])"),
("sorted((always | {'C_product'}) - {'F'}))", "sorted((always | {'C_product', 'C_profile'}) - {'F'}))"),
("    d.check(s + ': F and C journals same bytes as the original programs',\n            [(f / a).read_bytes() == (ref / s / a).read_bytes() for a in ('F', 'C') if (f / a).exists()],",
 "    d.check(s + ': F and C journals same bytes as the original ones without the two FDE columns',\n            [(f / a).read_bytes() == without_fde((ref / s / a).read_bytes()) for a in ('F', 'C') if (f / a).exists()],"),
("(f / a).read_bytes() for f in folders for a in ('F_projection', 'F_profile')]", "(f / a).read_bytes() for f in folders for a in ('F_projection', 'F_profile', 'C_profile') if (f / a).exists()]"),
])
build('run_scale33.py', 'run_scale32.py', [
('held, bias = projection33.Held(K), profile33.Held()\n', 'held, bias = projection33.Held(K), profile33.Held(None)\n'),
("print('item 12b %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t))\n", '''print('item 12b, arm F %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t), flush=True)
other = profile33.Held(None)
other.rows = [(a, b, np.vstack([e[:2] + .002 * rng.normal(size=(2, 3)), e[2]])) for a, b, e in bias.rows]
t = time.time()
y = profile33.seed(20261006, n, other, draws, 'C', bias.rows)
print('item 12b, arm C and C minus F %s %s in %.0f s' % (y['status'], y['failure'], time.time() - t))
one = {k: (time.time(), f()) for k, f in (('start', lambda: None),)}
m, raw, w, cv, _ = d.window(d.SEEDS[0], 0, 6, True)
from fit29 import native
a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
p, q = projection33.Held(K), profile33.Held(profile33.window)
t = time.time()
for _ in range(50):
    p.add(m, a, w)
    q.add(a, w, m.history, 1.)
print('in the stream: %.2f ms per window, %.0f s for %d windows' % (20 * (time.time() - t), 117.16 * (time.time() - t), n))
counters = (ctypes.c_size_t * 10)()
ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1), ctypes.byref(counters), ctypes.sizeof(counters))
print('peak working set %.0f MB, of which the shared draw matrix %.0f MB' % (counters[1] / 1e6, draws.nbytes / 1e6))
'''),
('import sys\nimport time\n', 'import ctypes\nimport sys\nimport time\n'),
("one = {k: (time.time(), f()) for k, f in (('start', lambda: None),)}\n", '') if False else ('made in %.0f s', 'made in %.0f s'),
])
t = (F / 'run_scale33.py').read_text('utf-8').replace("one = {k: (time.time(), f()) for k, f in (('start', lambda: None),)}\n", '')
(F / 'run_scale33.py').write_text(t, 'utf-8', newline='\n')
build('check_code33.py', 'check_code32.py', [
("d.check('fit29: digests", "pins['three_r3.py'] = '2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38'      # COLLECT_CHECKS.txt line 2\nd.check('fit29: digests"),
("(('orig/staged.py', 'staged_r5.py', 2),", "(('orig/staged.py', 'staged_r5.py', 7),"),
])
build('run_missing33.py', 'run_missing32.py', [
("d.check('the scratch package is the one in use'", '''good = dict(d_ for d_ in ())
if how == 'changed':
    good = {}
    projection33.C  # the changed addendum is put back for this part, then changed again
    original = (here / 'projection_sign/governing/projection_sign' / ADDENDUM).read_bytes()
    altered = f.read_bytes()
    f.write_bytes(original)
    projection33.ready()
    for q in sorted(p for p in (scratch / 'projection_sign').rglob('*') if p.is_file() and '__pycache__' not in p.parts):
        b = q.read_bytes()
        q.write_bytes(b + b' ')
        try:
            projection33.ready()
            good[q.name] = 'accepted'
        except Exception as e:
            good[q.name] = 'refused'
        q.write_bytes(b)
    f.write_bytes(altered)
    d.check('one more byte in any of the %d files: ready() refuses' % len(good), (len(good), set(good.values())), (16, {'refused'}))
d.check('the scratch package is the one in use\''''),
("(origin.root / N[k]).read_bytes() == (ref / N[k]).read_bytes()", "(origin.root / N[k]).read_bytes() == (ref / N[k]).read_bytes()"),
])
t = (F / 'run_missing33.py').read_text('utf-8').replace("good = dict(d_ for d_ in ())\n", '').replace("    projection33.C  # the changed addendum is put back for this part, then changed again\n", '    # The right addendum is put back for this part, then the changed one again.\n')
(F / 'run_missing33.py').write_text(t, 'utf-8', newline='\n')
