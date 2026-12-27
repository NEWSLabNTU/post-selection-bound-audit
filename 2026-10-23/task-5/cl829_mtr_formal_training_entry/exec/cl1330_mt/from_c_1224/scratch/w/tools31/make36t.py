"""The tests of version 36 from those of version 35."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
T = {}
for p in sorted(F.glob('*35.py')):
    if p.name in ('made35.py', 'assemble35.py'):
        continue
    t = p.read_text('utf-8')
    for a, b in (('staged_r6', 'staged_r7'), ('endpoint34', 'endpoint36'), ('check_extra34', 'check_extra36'), ('check_records34', 'check_records36'),
                 ('old_journal35', 'old_journal36'), ('ndpnet35', 'ndpnet36'), ('check_code35', 'check_code36'), ('records/r6', 'records/r7')):
        t = t.replace(a, b)
    for q in F.glob('run_*35.py'):
        t = t.replace(q.stem, q.stem[:-2] + '36')
    T[p.name.replace('35', '36')] = t.replace('drive35', 'drive36')


def sub(name, old, new, n=1):
    assert T[name].count(old) == n, (name, T[name].count(old), old[:90])
    T[name] = T[name].replace(old, new)


# ---------------------------------------------------------------- the seed process: afterwards the parent finishes what is open
s = 'run_seed36.py'
sub(s, '  big_D, small_D,', '  no_status     each of the four analyses returns something that is not a document\n  big_D, small_D,')
sub(s, "  drop_outside  windows whose Top-1 is outside its six are left out of the projection\"\"\"", '''  drop_outside  windows whose Top-1 is outside its six are left out of the projection
Afterwards the faults are taken away and, if anything is open, staged_r7.finish() is called as the parent would: on a fresh
folder (<folder>/later), with F and C opened once more without truth when a collection failed or a window was wrong."""''')
sub(s, "sink = d.Folder(folder, faults)\nsaved = {}\n", '''sink = d.Folder(folder, faults)
saved = {}
right = [(m, k, getattr(m, k)) for m, k in ((projection33, 'window'), (projection33, 'identity'), (projection33.C, 'donor_sequence_sha256'),
         (profile33, 'again'), (profile33, 'window'), (profile33.draws, 'strict_band'), (endpoint36, 'window'), (endpoint36.EP, 'scene_summary'),
         (staged, 'statistics_record'), (projection33, 'seed'), (profile33, 'seed'), (endpoint36, 'seed'))]
''')
sub(s, "endpoint36.seed = stop if 'ends_call' in faults else keep_fit\n", '''endpoint36.seed = stop if 'ends_call' in faults else keep_fit
if 'no_status' in faults:
    projection33.seed, endpoint36.seed = lambda *a: None, lambda *a: dict(status='failed')
    profile33.seed = lambda *a: {} if 'C' in a[4:] else []
''')
i = T[s].index("(folder / 'receipts.json')")
T[s] = T[s][:i] + '''state = lambda reads: dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']), reads=reads, faults=faults,
                          unfinished=staged.unfinished(z), held=z.held is not None, args=[seed, large, good, kind])
(folder / 'receipts.json').write_text(json.dumps(dict(state(dict(reads)), log=sink.log), indent=1, sort_keys=True), 'utf-8', newline='\\n')
(folder / 'test_only.json').write_text(json.dumps(saved), 'utf-8', newline='\\n')
print(seed, 'gate', z.product.gate, 'reads', reads, 'seconds %.1f' % (time.time() - t))
print('projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], z.profile['failure'],
      '| 12b C', z.profile_C and z.profile_C['status'], z.profile_C and z.profile_C['failure'], '| endpoints', z.endpoint['status'], z.endpoint['failure'],
      '| unrecorded', z.unrecorded, '| C', z.failure, '| only in this process', staged.unfinished(z))
for m, k, f in right:
    setattr(m, k, f)
if staged.unfinished(z):
    # d.window() stands for the parent's readers. Its truth is dropped here: finish() gets the decoded inputs only.
    F2 = lambda: ((m, raw) for m, raw, *_ in (d.window(seed, i, large, good == 'good', kind) for i in range(d.n)))
    C2 = lambda: ((m, d.certificate(seed, m.superset_index, raw)) for m, raw in F2())
    again = any(f.endswith('_stream') or f in ('big_D', 'small_D', 'big_D_top1', 'drop_outside') for f in faults)
    refused = []
    if again:                                            # a stream that stops early or is out of order changes nothing
        for name, bad in (('stops early', lambda: (x for i, x in enumerate(F2()) if i < d.n - 1)), ('out of order', lambda: reversed(list(F2())))):
            before = (dict(z.receipts), staged.unfinished(z), z.held.rows)
            try:
                staged.finish(z, d.Folder(folder / ('later_' + name.replace(' ', '_'))), d.draws, bad())
                refused.append([name, 'taken'])
            except ValueError:
                refused.append([name, 'refused', before[:2] == (dict(z.receipts), staged.unfinished(z)) and before[2] is z.held.rows])
    left = staged.finish(z, d.Folder(folder / 'later'), d.draws, *((F2(), C2()) if again else ()))
    (folder / 'finished.json').write_text(json.dumps(dict(state(reads), left=left, refused=refused), indent=1, sort_keys=True), 'utf-8', newline='\\n')
    print('finished later:', sorted(p.name for p in (folder / 'later').iterdir()), '| left', left)
'''

# ---------------------------------------------------------------- joint route
s = 'run_joint36.py'
sub(s, "code, absent, held = check_extra36.verdict(origin.root, d.n)\n", "code, absent, held = check_extra36.verdict(origin.root, d.n, [[f] for f in folders])\n")

s = 'run_missing36.py'
sub(s, "code, absent, held = check_extra36.verdict(origin.root, d.n)\n", "code, absent, held = check_extra36.verdict(origin.root, d.n, [[runs / x] for x in ('s06', 's07', 's08')])\n")
sub(s, "for p in ('projection33.py', 'profile33.py', 'endpoint36.py'):", "for p in ('projection33.py', 'profile33.py', 'endpoint36.py', 'KEYS33.txt', 'NAMES36.txt'):")

# ---------------------------------------------------------------- records: what must be refused
s = 'run_records36.py'
sub(s, 'def document(change):', '''def head(change):
    def inner(blob):
        line, _, rest = blob.partition(b'\\n')
        x = json.loads(line)
        change(x)
        return wire(x) + rest
    return inner


def document(change):''')
sub(s, "variant('per-window FDE named in F_endpoint', 'F_endpoint', document(lambda x: x.update(FDE_of_windows=[1.] * d.n)))\n", '''ROWS = [1.] * d.n
DOCS = ['F_projection', 'F_profile', 'F_endpoint'] + ['C_profile'] * passed
for arm in DOCS:
    variant('per-window FDE named in ' + arm, arm, document(lambda x: x.update(FDE_of_windows=ROWS)))
    variant('per-window list under a neutral name in ' + arm, arm, document(lambda x: x.update(end_error_mm=ROWS)))
    variant('per-window list under a known name in ' + arm, arm, document(lambda x: x.update(seed=ROWS)))
    variant('one number per window by window name in ' + arm, arm, document(lambda x: x.update(windows=dict(zip(d.ids, ROWS)))))
for arm in ['F_product', 'F_statistics'] + ['C_product'] * passed:
    variant('per-window list under a neutral name in the head of ' + arm, arm, head(lambda x: x.update(last=ROWS)))
    variant('per-window list under a known name in the head of ' + arm, arm, head(lambda x: x.update(index=ROWS)))
variant('E_FDE as a list of windows in F_profile', 'F_profile', document(lambda x: x.update(E_FDE=ROWS)))
variant('a second list of rows in F_endpoint', 'F_endpoint', document(lambda x: x.update(columns=[ROWS] * 3)))
variant('replicates of F_endpoint blank', 'F_endpoint', document(lambda x: x.update(replicates=[[None] * len(r) for r in x['replicates']])))
variant('cells of F_profile empty', 'F_profile', document(lambda x: x.update(cells={})))
variant('table of F_statistics blank', 'F_statistics', head(lambda x: x.update(table=None)))
variant('one name of the table of F_statistics gone', 'F_statistics', head(lambda x: x['table'].pop(sorted(x['table'])[0])))
variant('another program made F_endpoint', 'F_endpoint', document(lambda x: x.update(adapter_sha256='f' * 64)))
variant('unit of item 12b changed', 'F_profile', document(lambda x: x.update(unit='mm')))
variant('F_endpoint of another seed number', 'F_endpoint', head(lambda x: x.update(seed=x['seed'] % 3 + 20261006)))
variant('F_profile of another F journal', 'F_profile', head(lambda x: x.update(source='f' * 64)))
variant('F_statistics of another index', 'F_statistics', head(lambda x: x.update(index='f' * 64)))
''')
sub(s, "if passed:\n    variant('one replicate row missing in F_projection'", '''if passed:
    variant('S0 FDE of each window inside native27', 'F_product', head(lambda x: x['native27'].update(E_FDE=ROWS)))
    variant('native totals gone', 'F_product', head(lambda x: x.pop('native27')))
    variant('item 12a gone', 'F_product', head(lambda x: x.update(item_12a={})))
    variant('choices of F_statistics gone', 'F_statistics', head(lambda x: x.pop('choices')))
    variant('one fold of the choices gone', 'F_statistics', head(lambda x: x['choices']['S|F0'].pop()))
    variant('point of F_projection blank', 'F_projection', document(lambda x: x.update(point=None)))
    variant('intervals of F_projection blank', 'F_projection', document(lambda x: x.update(intervals=None)))
    variant('replicates of F_projection blank', 'F_projection', document(lambda x: x.update(replicates=[[None] * 5] * 1000)))
    variant('C minus F of C_profile gone', 'C_profile', document(lambda x: x.pop('C_minus_F')))
    variant('W1 of F_product not a number', 'F_product', lambda b: (lambda h, v: wire(h) + b''.join((x * np.nan if k == 'W1' else x).tobytes()
            for k, x in v.items()))(*K.X.record(b)))
    variant('errors of F_product moved by one bit', 'F_product', lambda b: (lambda h, v: wire(h) + b''.join((np.nextafter(x, np.inf) if k == 'errors' else x).tobytes()
            for k, x in v.items()))(*K.X.record(b)))
    variant('one replicate row missing in F_projection\'''')
sub(s, "sys.exit(d.done())", '''seeds = ['s06', 's07', 's08']
other = folder.parent / (seeds[(seeds.index(folder.name[:3]) + 1) % 3] + folder.name[3:])
if other.exists():
    for arm in ['F_product', 'F_statistics', *DOCS] + ['C', 'C_product'] * passed:
        variant('%s taken from another seed' % arm, arm, lambda b: (other / arm).read_bytes())
later = out / 'later'
later.mkdir()
(later / 'F_endpoint_2').write_bytes((folder / 'F_endpoint').read_bytes().replace(b'"arm":"F_endpoint"', b'"arm":"F_endpoint_2"'))
d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later), (0, []))
(later / 'F_endpoint_2').write_bytes(b'half')
d.check('refused: the last one written is broken', K.verdict(folder, later)[0], 1)
sys.exit(d.done())''')
sub(s, "h, v = K.record(blob)", "h, v = K.X.record(blob)")

# ---------------------------------------------------------------- the code comparison
sub('check_code36.py', "('orig/staged.py', 'staged_r7.py', 7)", "('orig/staged.py', 'staged_r7.py', LOST)")
for name, t in T.items():
    (F / name).write_text(t, 'utf-8', newline='\n')
print(sorted(T))
