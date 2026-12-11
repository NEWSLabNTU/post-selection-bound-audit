"""CL436 supplement 12: derive the tests for dev33 from those of supplements 10 and 11, before any run.

Every replacement must match the stated number of times. Writes new files under s12/tests and one diff per file under
s12/records; the originals are only read. The changed expectations are:

  boundary  B_mm.n of support_four_suppressed   4 -> null     item 1
            site mean of losses, no_loss case   4.0 -> null   item 2 (the line that supplement 12 names)
  inject    write_error, cross-seed category    seed_record_absent -> unexpected_RuntimeError     item 4
  reference distribution n with its cell (item 1), site leaves of marked cells (item 2)
Everything else that is added is a new case or a new comparison.
"""
import ast
import difflib
import hashlib
import pathlib
import sys

S12 = pathlib.Path(__file__).resolve().parents[1]
R = S12.parent
R2 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
R3 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
NEW, TEXT, FROM = {}, {}, {}


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def start(name, src, digest):
    data = (R / src).read_bytes()
    need(hashlib.sha256(data).hexdigest() == digest, 'source digest ' + src)
    TEXT[name] = NEW[name] = data.decode('utf-8')
    FROM[name] = src


def sub(name, old, new, n=1):
    need(NEW[name].count(old) == n, '%s: %r occurs %d times, expected %d' % (name, old[:70], NEW[name].count(old), n))
    NEW[name] = NEW[name].replace(old, new)


# ================================================================================================ independent reference
N = 't33_ref.py'
start(N, 's10/tests/t_ref.py', '44670e3d29af250f557dccf8d982c90217c12ac035ea1124537b303378444eec')
sub(N, '"""CL436 supplement 10, test 1:', '"""CL436 supplement 12, test 1 on dev33 (derived from s10/tests/t_ref.py):')
sub(N, 'amendment 01 revision 2, section 3', 'amendment 01 revision 3, section 3')
sub(N, R2, R3)
sub(N, '''def suppress(cell, keys, units, label, log, keep_zero=True):
''', '''class Marks(dict):
    """The suppression record, and the cells and fields it blanked (for the site rule, row 282)."""

    def __init__(self):
        dict.__init__(self)
        self.cells = []


def marked_paths(tree, cells):
    wanted, out = set(cells), set()

    def walk(v, path):
        if isinstance(v, dict):
            for k, x in v.items():
                if (id(v), k) in wanted:
                    out.add(path + (k,))
                walk(x, path + (k,))
    walk(tree, ())
    return out


def no_value(v):
    return [no_value(x) for x in v] if isinstance(v, list) else None


def suppress(cell, keys, units, label, log, keep_zero=True):
''')
sub(N, '''        cell[key] = blank(cell[key])
''', '''        cell[key] = blank(cell[key])
        log.cells.append((id(cell), key))
''')
sub(N, '''def expected_seed(code, co, seed, rule):
''', '''def expected_seed(code, co, seed, rule, marks=None):
''')
sub(N, '''    log = {}
''', '''    log = Marks()
''')
sub(N, "    stats = ('min', 'q05',", "    stats = ('n', 'min', 'q05',")
sub(N, '''            log['intervals/' + name] = int(units[name])
    digest = L.donor_digest(final, draws)
''', '''            log['intervals/' + name] = int(units[name])
    if marks is not None:
        marks[seed] = marked_paths({'point': point, 'companion': companion}, log.cells)
    digest = L.donor_digest(final, draws)
''')
sub(N, '''def expected_joint(code, final, docs, passers, failed=None):
''', '''def expected_joint(code, final, docs, passers, failed=None, marks=None):
''')
sub(N, '''        mean, comp = s['mean'], K.mean_tree([d['companion'] for d in use])
''', '''        mean, comp = s['mean'], K.mean_tree([d['companion'] for d in use])
        for one in passers:                                   # row 282; section 3, last row: also at zero support
            for path in marks[one]:
                cell = mean if path[0] == 'point' else comp
                for key in path[1:-1]:
                    cell = cell[key]
                cell[path[-1]] = no_value(cell[path[-1]])
''')

# ================================================================================================ expectations
N = 't33_expect.py'
start(N, 's10/tests/t_expect.py', '777e16990209a8e1e5c22f0614591aed017a4bd4c7ff6195fa5615ac5794085b')
sub(N, '"""CL436 supplement 10C item 3:', '"""CL436 supplement 12 on dev33, derived from s10/tests/t_expect.py. CL436 supplement 10C item 3:')
NEW[N] = NEW[N].replace('dev32', 'dev33')
sub(N, "        joint='main', joint_failed={S07: 'seed_record_absent'}),",
    "        joint='main', joint_failed={S07: 'unexpected_RuntimeError'}),     # supplement 12 item 4 (D1)")
sub(N, "PLANS['inject'] = [", '''ITEM12_INJECT = ('donor_record_init', 'donor_record_copy', 'donor_record_digest')      # supplement 12 item 3 (A1)
for _name in ITEM12_INJECT:
    INJECTIONS[_name] = dict(
        at=[S07],
        failed_main={S07: ('compute', 'donor_sequence_absent', 'none')},
        failure_files={},
        joint='main', joint_failed={S07: 'donor_sequence_absent'})
ITEM12_EVENTS = {                                        # host-scope counts of the fault; the third copy fails, none follows
    'donor_record_init': {'injected:donor_record_init': 1},
    'donor_record_copy': {'attempt:donor_record_copy': 3, 'injected:donor_record_copy': 1},
    'donor_record_digest': {'injected:donor_record_digest': 1},
}
ITEM12_PRODUCTS = ('SEED_AGGREGATES.json', 'PROFILE_AGGREGATES.csv', 'RATIO_COMPONENTS.csv')
STORED32 = {'dev33_4': 'dev32_4', 'base160': 'base160', 'two110': 'two110', 'one110': 'one110', 'zero110': 'zero110',
            'large600': 'large600'}                      # dev33 run: the stored dev32 run of the same cohort
PLANS['inject'] = [''')

# ================================================================================================ runner
N = 't33_make.py'
start(N, 's10/tests/t_make.py', 'c9d75e552207c5c49fb48709bd8992e037cb7c1d92cbde43b8de44ec6807bc8a')
sub(N, '"""CL436 supplement 10, runner:', '"""CL436 supplement 12 on dev33 (derived from s10/tests/t_make.py), runner:')
sub(N, 'python -B t_make.py PLAN        PLAN is a key of t_expect.PLANS', 'python -B t33_make.py PLAN      PLAN is a key of t33_expect.PLANS')
NEW[N] = NEW[N].replace('dev32', 'dev33')
sub(N, 'import t_expect as E', 'import t33_expect as E')
sub(N, "CODE = {'dev33': D, 'dev29': D29}", "CODE = {'dev33': D, 'dev29': D29}\nTS = os.environ['S10_TS']")
sub(N, '''        if spec.get('counted'):
            argv += ['standin.entry_counted', '--count-out', os.path.join(rdir, 'count_%s.json' % step)]
            if inject and step in [str(x) for x in E.INJECTIONS[inject]['at']]:
                argv += ['--inject', inject]
''', '''        if spec.get('counted'):
            here = bool(inject) and step in [str(x) for x in E.INJECTIONS[inject]['at']]
            if here and inject in E.ITEM12_INJECT:
                argv = [sys.executable, '-B', os.path.join(TS, 't33_counted.py'), '--inject-item12', inject]
            else:
                argv += ['standin.entry_counted']
            argv += ['--count-out', os.path.join(rdir, 'count_%s.json' % step)]
            if here and inject not in E.ITEM12_INJECT:
                argv += ['--inject', inject]
''')

# ================================================================================================ checker
N = 't33_check.py'
start(N, 's10/tests/t_check_r2.py', 'c856dab0b5c000f27d3bd33126509a67a8572f97347a48408622ab9d9e19d200')
sub(N, '"""CL436 supplement 10, checkers.', '"""CL436 supplement 12 on dev33 (derived from s10/tests/t_check_r2.py), checkers.')
NEW[N] = NEW[N].replace('dev32', 'dev33')
sub(N, 'python -B t_check.py', 'python -B t33_check.py')
sub(N, 'against t_expect.INJECTIONS', 'against t33_expect.INJECTIONS')
sub(N, 'import t_expect as E', 'import t33_boundary_leaves\nimport t33_delta as X\nimport t33_expect as E\nimport t33_leaves')
sub(N, 'import t_ref as R', 'import t33_ref as R', 4)
sub(N, R2, R3)
sub(N, "env = os.environ\n", '''env = os.environ
D32, T32, HO32 = (env[k] for k in ('S12_D32', 'S12_T32', 'S12_H32'))        # dev32 and what it wrote; read only
''')
sub(N, "    for code, name in ((D29, 'dev29'), (D, 'dev33')):", "    for code, name in ((D29, 'dev29'), (D32, 'dev32'), (D, 'dev33')):")
sub(N, "L.Check('pretest of the comparisons on stored results')", "L.Check('pretest: comparator checks on stored results')")
sub(N, '''        docs, passers = {}, []
        for s in L.SEEDS:
            rule = R.donor_rule(co, s)
            agg = L.jload(''', '''        docs, passers, marks = {}, [], {}
        for s in L.SEEDS:
            rule = R.donor_rule(co, s)
            agg = L.jload(''')
sub(N, '''            docs[s] = R.expected_seed(D, co, s, rule)
            n, bad = sch.check(''', '''            docs[s] = R.expected_seed(D, co, s, rule, marks)
            n, bad = sch.check(''')
sub(N, "        doc = R.expected_joint(D, co.final, docs, passers)\n",
    "        doc = R.expected_joint(D, co.final, docs, passers, marks=marks)\n")
sub(N, "    _, issues = L.check_s1_run(base, {}, sch, ())", "    _, issues = L.check_s1_run(base, {}, sch, ())")
sub(N, '''             'harness checker on stored dev29 | flags only what dev29 lacks')
    chk.finish()
''' if False else '''    chk.same(kinds, ['check_names', 'not_run', 's1_joint_missing', 's1_seed_missing'],
             'harness checker on stored dev29 | flags only what dev29 lacks')
    chk.finish()
''', '''    chk.same(kinds, ['check_names', 'not_run', 's1_joint_missing', 's1_seed_missing'],
             'harness checker on stored dev29 | flags only what dev29 lacks')
    issues, _ = harness_issues(HO32, H29, sch)
    chk.same(issues, [], 'harness checker on stored dev32 harness | no issue')
    pretest_delta(chk, R)
    chk.finish()


def pretest_delta(chk, R):
    """Before dev33 has run: the new reference against what dev32 stored differs exactly by the listed leaves."""
    changes = X.binding_changes(D32, D)
    for name, run in E.STORED32.items():
        root = os.path.join(T32, 'runs', run)
        t = L.load_tree(os.path.join(root, 'run'))
        show_manifests(chk, t, 'stored dev32 %s' % run)
        co = R.Cohort(L.jload(os.path.join(root, 'config.json')))
        docs, passers, marks = {}, [], {}
        for s in L.SEEDS:
            docs[s] = R.expected_seed(D, co, s, R.donor_rule(co, s), marks)
            if json.loads(t['seed/%d/SEED_AGGREGATES.json' % s].decode('utf-8'))['gate']['pass']:
                passers.append(s)
        want = {L.s1_main(s): docs[s] for s in L.SEEDS}
        want[L.s1_main()] = R.expected_joint(D, co.final, docs, passers, marks=marks)
        for rel, doc in want.items():
            n, bad = X.delta(json.loads(t[rel].decode('utf-8')), doc, t33_leaves.LEAVES[(run, rel)], changes)
            chk.ok(not bad, 'reference for dev33 against stored dev32 %s %s | only listed differences, scalars %d' % (
                run, rel, n), bad[:8] or '')
    richest = None
    for rel, (digest, rows) in sorted(t33_boundary_leaves.LEAVES.items()):
        path = os.path.join(T32, 'boundary', rel)
        chk.same(L.sha_file(path), digest, 'stored dev32 boundary | %s | digest as listed' % rel)
        old = L.jload(path)
        new = swap_bindings(X.edited(old, rows), changes)
        chk.same(X.delta(old, new, rows, changes)[1], [], 'comparator check | %s | listed edit accepted' % rel)
        if richest is None or len(rows) > len(richest[2]):
            richest = (old, new, rows)
    old, new, rows = richest
    chk.ok(len(X.delta(old, new, rows[1:], changes)[1]) == 1, 'negative control detected | one leaf not listed')
    chk.ok(len(X.delta(old, swap_bindings(X.edited(old, rows[1:]), changes), rows, changes)[1]) == 1,
           'negative control detected | one listed leaf unchanged')
    other = copy.deepcopy(new)
    other['final_list_sha256'] = '0' * 64
    chk.ok(len(X.delta(old, other, rows, changes)[1]) == 1, 'negative control detected | an unlisted scalar')
    chk.ok(bool(X.delta(old, X.edited(old, rows), rows, changes)[1]), 'negative control detected | old binding digests')


def swap_bindings(doc, changes):
    out = copy.deepcopy(doc)
    if 'bindings' in out:
        for path, (_, value) in changes.items():
            parts = path.split('/', 2)
            if len(parts) == 2:
                out['bindings'][parts[1]] = json.loads(value)
            else:
                out['bindings'][parts[1]][parts[2]] = json.loads(value)
    return out
''')
sub(N, '''    chk.ok(not bad, 'dev33_4 | four S1 files written and complete, no failure file, listed paths %d' % n, bad[:10] or '')
''', '''    chk.ok(not bad, 'dev33_4 | four S1 files written and complete, no failure file, listed paths %d' % n, bad[:10] or '')
    for s in L.SEEDS:
        for f in E.ITEM12_PRODUCTS:
            rel = 'seed/%d/%s' % (s, f)
            chk.ok(rel in a and four.get(rel) == a[rel] and three.get(rel) == a[rel],
                   'item 12 product | %s | byte-equal to dev29 with and without S1' % rel)
''')
head, rest = NEW[N].split('def c_t1():\n', 1)
tail = rest.split('# ------------------------------------------------------------------------------------------------ injections\n', 1)
need(len(tail) == 2, 'test 1 anchors')
NEW[N] = head + '''def c_t1():
    import t33_ref as R
    import t_ref as OLD                                   # dev32's reference, file unchanged
    OLD.DOC_FILES = dict(OLD.DOC_FILES, reader_spec_amendment=X.R3)      # only so that its binding digest is dev33's
    chk = L.Check('test 1, adapter agrees with the reference (the frozen core is shared, not verified here)')
    for rel, good in R.verify_core(D):
        chk.ok(good, 'loaded core is the frozen file | ' + rel)
    changes = X.binding_changes(D32, D)
    files = total = different = total_old = total_32 = listed = 0
    for name, cohort in E.CLEAN_RUNS.items():
        stored_name = E.STORED32[name]
        co = R.Cohort(L.jload(os.path.join(run_dir(name), 'config.json')))
        t = tree_of(name)
        stored = L.load_tree(os.path.join(T32, 'runs', stored_name, 'run'))
        chk.same(co.final, json.loads(t['seed/20261006/FINAL_IDS.json'].decode('utf-8'))['ids'], name + ' | final list')
        docs, olds, passers, empty, marks = {}, {}, [], [], {}
        for s in L.SEEDS:
            rule = R.donor_rule(co, s)
            agg = json.loads(t['seed/%d/SEED_AGGREGATES.json' % s].decode('utf-8'))
            cell = agg['item12']['12a']['swap|donor']
            chk.same({k: cell[k] for k in ('point', 'numerator_support', 'empty_pool')}, rule['item12a'],
                     '%s %d | donor rule reproduces item 12a' % (name, s))
            docs[s] = R.expected_seed(D, co, s, rule, marks)
            olds[s] = OLD.expected_seed(D, co, s, rule)
            empty.append(docs[s]['point']['empty_pool_windows'])
            if agg['gate']['pass']:
                passers.append(s)
        chk.same(passers, E.PASSERS[cohort], name + ' | passers')
        if cohort in E.EMPTY_POOL_REQUIRED:
            chk.ok(all(x >= 1 for x in empty), name + ' | empty pool exercised', empty)
        want = {L.s1_main(s): docs[s] for s in L.SEEDS}
        want[L.s1_main()] = R.expected_joint(D, co.final, docs, passers, marks=marks)
        old = {L.s1_main(s): olds[s] for s in L.SEEDS}
        old[L.s1_main()] = OLD.expected_joint(D, co.final, olds, passers)
        for rel, doc in want.items():
            files += 1
            if rel not in t:
                different += 1
                chk.ok(False, '%s | %s' % (name, rel), 'not written')
                continue
            got, rows = json.loads(t[rel].decode('utf-8')), t33_leaves.LEAVES[(stored_name, rel)]
            listed += len(rows)
            n, diffs = L.exact(got, doc)
            total += n
            different += len(diffs)
            chk.ok(not diffs, '%s | %s: scalars %d, different %d' % (name, rel, n, len(diffs)), diffs[:10] or '')
            chk.ok(L.encode(doc) == t[rel], '%s | %s: same bytes' % (name, rel))
            n, bad = X.delta(old[rel], got, rows, {})
            total_old += n
            chk.ok(not bad, "%s | %s: against dev32's reference only the %d listed leaves differ, scalars %d" % (
                name, rel, len(rows), n), bad[:10] or '')
            n, bad = X.delta(json.loads(stored[rel].decode('utf-8')), got, rows, changes)
            total_32 += n
            chk.ok(not bad, '%s | %s: against what dev32 wrote only listed leaves and binding digests differ, scalars %d' % (
                name, rel, n), bad[:10] or '')
    chk.ok('womdr' not in sys.modules, 'the reference did not import the reader')
    chk.note('files %d | scalars compared %d | different %d' % (files, total, different))
    chk.note("against dev32's reference: scalars %d | against dev32's products: scalars %d | listed leaves %d" % (
        total_old, total_32, listed))
    chk.finish()


# ------------------------------------------------------------------------------------------------ injections
''' + tail[1]
sub(N, '''            chk.same(rec['inject'], name if step in [str(x) for x in exp['at']] else None, '%s %s | injected' % (run, step))
''', '''            here, in12 = step in [str(x) for x in exp['at']], name in E.ITEM12_INJECT
            chk.same(rec['inject'], name if here and not in12 else None, '%s %s | injected' % (run, step))
            if in12:
                host = {k: v for k, v in rec['counts'].get('host', {}).items() if k.startswith(('injected:', 'attempt:'))}
                chk.same(host, E.ITEM12_EVENTS[name] if here else {}, '%s %s | the fault fired as planned' % (run, step))
                if step != 'joint':
                    for f in E.ITEM12_PRODUCTS:
                        rel = 'seed/%s/%s' % (step, f)
                        chk.ok(rel in a and t.get(rel) == a[rel], '%s | %s byte-equal to dev29' % (run, rel))
''')

# ================================================================================================ boundary
N = 't33_boundary.py'
start(N, 's10/tests/t_boundary.py', '90f7694a533bdeaaef7ef5db75e816b1d257f23d89f8aaadb57233700a6b98c4')
sub(N, '"""CL436 supplement 10, test 2:', '"""CL436 supplement 12 on dev33 (derived from s10/tests/t_boundary.py), test 2:')
sub(N, 'import t_ref as R\n', 'import t33_boundary_leaves\nimport t33_delta as X\nimport t33_ref as R\n')
sub(N, '''def seed_run(root, seed, fixtures, empty=(), record='right'):
''', '''def still():
    return blank(2, 0)                                   # the deletion moves nothing: no action beyond 1 mm


def band_three():
    t, p, k = blank(4, 0)                                # one scene, three deletions in the band
    put(t, 0, 0, 1, 0)
    for a in (1, 2, 3):
        put(t, a, 0, 1, 1)
    return t, p, k


def reference(seed, fixtures, empty, marks):
    """The independent reference on the same small ledger."""
    n = len(fixtures)
    ids = IDS[:n]
    draws = [np.zeros(0, dtype=np.int64) if i in empty else np.full(20, (i + 1) % n, dtype=np.int64) for i in range(n)]
    arrays = [dict(zip(('traj', 'probs', 'a_type'), fx())) for fx in fixtures]
    rule = {'arrays': arrays, 'ys': [np.zeros((30, 2)) for _ in ids], 'draws': draws}
    co = types.SimpleNamespace(final=ids, L={w: 1 for w in ids})
    return R.expected_seed(D, co, seed, rule, marks)


def failure_only(root, seed, category, tampered=False):
    """A seed that left only its failure record."""
    writer = Writer(root)
    writer.json('seed/%d/PROJECTION_SIGN_FAILURE.json' % seed,
                {'analysis': 'projection_sign_S1', 'seed': seed, 'status': 'failed',
                 'failure': {'stage': 'write', 'category': category}}, 'GK')
    return {k: '0' * 64 if tampered else v for k, v in writer.written.items()}


def seed_run(root, seed, fixtures, empty=(), record='right'):
''')
sub(N, '''        expect(name, doc, table)
''', '''        expect(name, doc, table)
        n, diffs = L.exact(doc, reference(S06, fixtures, empty, {}))
        chk.ok(not diffs, '%s | adapter agrees with the reference, scalars %d' % (name, n), diffs[:8] or '')
''')
sub(N, "(P + ('B_mm', 'n'), 4), (P + ('B_mm', 'median'), None),",
    "(P + ('B_mm', 'n'), None), (P + ('B_mm', 'median'), None), (P + ('band_D_mm', 'n'), 0),     # item 1: 4 -> null")
sub(N, "case('donor_record_absent',", '''case('support_one_three_actions', [band_three], [
    (P + ('band_D_mm', 'n'), None), (P + ('B_mm', 'n'), None), (P + ('band_D_mm', 'median'), None), (P + ('g_zero',), None),
    (P + ('primary', 'actions'), None), (P + ('contributing_windows',), 1), (('support', 'band'), 1),
    (('support', 'primary_Kp'), 1), (('suppressed', 'point/band_D_mm'), 1), (('suppressed', 'point/B_mm'), 1),
    (DELETE + ('actions',), None), (DELETE + ('top_windows',), 1)])

case('band_support_four', [g_zero] * 4 + [tie_with_winner] * 2, [
    (P + ('band_D_mm', 'n'), None), (P + ('band_D_mm', 'median'), None), (P + ('B_mm', 'n'), 6), (P + ('g_zero',), 4),
    (('support', 'band'), 4), (('suppressed', 'point/band_D_mm'), 4)])

case('band_support_five', [g_zero] * 5, [
    (P + ('band_D_mm', 'n'), 5), (P + ('B_mm', 'n'), 5), (('support', 'band'), 5)])

case('distribution_support_zero', [still] * 6, [
    (P + ('band_D_mm', 'n'), 0), (P + ('B_mm', 'n'), 0), (P + ('B_mm', 'median'), None), (P + ('primary',), ZERO),
    (('suppressed', 'point/band_D_mm'), 0), (('suppressed', 'point/B_mm'), 0)])

case('donor_record_absent',''')
sub(N, '''    for s in L.SEEDS:
        sums[s] = seed_run(root, s, specs[s][0], (), specs[s][1])[0] if specs[s] else {}
''', '''    docs, failed, marks = {}, {}, {}
    for s in L.SEEDS:
        if not specs[s]:
            sums[s], failed[s] = {}, 'seed_record_absent'
        elif specs[s][0] == 'failure_only':
            _, category, failed[s], tampered = specs[s]
            sums[s] = failure_only(root, s, category, tampered)
        else:
            sums[s] = seed_run(root, s, specs[s][0], (), specs[s][1])[0]
            if specs[s][1] == 'right':
                docs[s] = reference(s, specs[s][0], (), marks)
            else:
                failed[s] = 'donor_sequence_mismatch'
''')
sub(N, '''                            (('disclosure',), W['disclosure'])] + table)
    return doc
''', '''                            (('disclosure',), W['disclosure'])] + table)
    n, diffs = L.exact(doc, R.expected_joint(D, IDS[:6], docs, list(passers), failed=failed, marks=marks))
    chk.ok(not diffs, '%s | adapter agrees with the reference, scalars %d' % (case_name, n), diffs[:8] or '')
    return doc
''')
sub(N, "    (S + ('intervals', 'L', 'interval'), Approx([2 / 3, 2 / 3]))], 'complete')",
    '''    (S + ('intervals', 'L', 'interval'), Approx([2 / 3, 2 / 3])),
    (S + ('mean', 'gain_side'), {'hits': None, 'gains': None}), (S + ('mean', 'band_D_mm', 'n'), None),
    (S + ('mean', 'B_mm', 'n'), 6.0), (S + ('mean', 'donor', 'own', 'gain_sign_counts'), NONE3),
    (S + ('companion_mean', 'min6', 'replace', 'actions'), None),
    (S + ('companion_mean', 'min6', 'replace', 'top_windows'), 0.0)], 'complete')''')
sub(N, "    (S + ('mean', 'primary', 'losses'), 4.0)], 'complete')",
    '''    (S + ('mean', 'primary', 'losses'), None),                        # item 2: 4.0 -> null
    (S + ('mean', 'primary', 'loss_hits'), None), (S + ('mean', 'gain_side'), {'hits': None, 'gains': None}),
    (S + ('mean', 'variants', 'switch', 'actions'), None), (S + ('mean', 'band_D_mm', 'n'), None),
    (S + ('mean', 'donor', 'own', 'loss_sign_counts'), NONE3), (S + ('mean', 'primary', 'actions'), 6.0),
    (S + ('mean', 'B_mm', 'n'), 6.0), (S + ('mean', 'windows'), 6.0),
    (S + ('companion_mean', 'min6', 'replace', 'actions'), None),
    (S + ('companion_mean', 'min6', 'replace', 'windows'), None),
    (S + ('companion_mean', 'min6', 'replace', 'top_windows'), 0.0),
    (S + ('companion_mean', 'min6', 'delete', 'actions'), 6.0),
    (S + ('companion_mean', 'min6', 'delete', 'pearson', 'n'), 0.0)], 'complete')

BAND4 = ([g_zero] * 4 + [tie_with_winner] * 2, 'right')
joint('small_band_in_one_seed', {S06: G, S07: BAND4, S08: G}, [S06, S07, S08], [
    (S + ('mean', 'band_D_mm', 'n'), None), (S + ('mean', 'band_D_mm', 'median'), None), (S + ('mean', 'B_mm', 'n'), 6.0),
    (('seeds', str(S06), 'point', 'band_D_mm', 'n'), 6), (('seeds', str(S07), 'point', 'band_D_mm', 'n'), None)],
    'complete')

# item 4 (D1): (marker, category in the failure record, category expected in the cross-seed file, digest tampered)
for tag, written, want, tampered in (('import', 'unexpected_failure', 'unexpected_failure', False),
                                     ('write', 'unexpected_RuntimeError', 'unexpected_RuntimeError', False),
                                     ('stop', 'writer_exists', 'writer_exists', False),
                                     ('unbounded', 'Free text, not a label', 'unexpected_failure', False),
                                     ('not_text', 7, 'unexpected_TypeError', False),
                                     ('tampered', 'unexpected_failure', 'seed_products', True)):
    only = ('failure_only', written, want, tampered)
    joint('two_pass_archived_failure_only_' + tag, {S06: A, S07: only, S08: A}, [S06, S08],
          TWO + [(('analysis_status', str(S07)), {'status': 'failed', 'category': want})], 'complete')
    joint('two_pass_passer_failure_only_' + tag, {S06: A, S07: only, S08: A}, [S06, S07], NO_SITE + [
        (S + ('reason',), R.REASON['failed']), (('seeds', str(S07)), {'status': 'failed', 'category': want})], 'failed')''')
sub(N, "root = os.path.join(T, 'import_failure')", '''root = os.path.join(T, 'writer_class')                  # item 5 (D2)
os.makedirs(root)
guard = Writer(root)
FAILED_DOC = {'analysis': 'projection_sign_S1', 'status': 'failed'}
JOINT_FAILURE = 'joint/PROJECTION_SIGN_FAILURE.json'
for rel, classes, want in ((JOINT_FAILURE, 'GKL', 'writer_class'), (JOINT_FAILURE, 'L', 'writer_class'),
                           (JOINT_FAILURE, 'GK', 'written'), (L.s1_main(), 'GKL', 'written'),
                           ('seed/%d/PROJECTION_SIGN_FAILURE.json' % S06, 'GKL', 'writer_class'),
                           (L.s1_main(S06), 'GKL', 'writer_class'), (L.s1_main(S06), 'GK', 'written')):
    try:
        guard.json(rel, FAILED_DOC, classes)
        got = 'written'
    except Stop as e:
        got = e.category
    chk.same(got, want, 'real Writer | %s with classes %s' % (rel, classes))
chk.same(sorted(guard.written), sorted([JOINT_FAILURE, L.s1_main(), L.s1_main(S06)]), 'real Writer classes | files')

root = os.path.join(T, 'marker_map')                    # item 2: every marker the seed hook can set
os.makedirs(root)
plain_fns = PS.hide, PS.withhold, PS.publish_point, PS.publish_companion
seen, trees, unpaired = [], {}, []


def spy_hide(cell, keys, units, name, suppressed):
    keys = tuple(keys)
    seen.append([cell, set(keys), name])
    return plain_fns[0](cell, keys, units, name, suppressed)


def spy_withhold(cell, keys, units):
    if seen and seen[-1][0] is cell:
        seen[-1][1] |= set(keys)
    else:
        unpaired.append(sorted(keys))
    return plain_fns[1](cell, keys, units)


def spy_point(*a, **kw):
    trees['point'] = plain_fns[2](*a, **kw)
    return trees['point']


def spy_companion(*a, **kw):
    out = plain_fns[3](*a, **kw)
    trees['companion'] = out[0]
    return out


PS.hide, PS.withhold, PS.publish_point, PS.publish_companion = spy_hide, spy_withhold, spy_point, spy_companion
written = seed_run(root, S06, [band_three])[0]
PS.hide, PS.withhold, PS.publish_point, PS.publish_companion = plain_fns
chk.same(sorted(written), [L.s1_main(S06)], 'marker map | files written')
chk.same(unpaired, [], 'marker map | every withheld field belongs to the cell marked just before')
chk.same([len(seen), len({x[2] for x in seen})], [316, 316], 'marker map | markers of the seed hook, all different')
if L.s1_main(S06) in written and len(trees) == 2:
    doc = L.jload(os.path.join(root, L.s1_main(S06)))
    chk.same(sorted(k for k in doc['suppressed'] if not k.startswith('intervals/')), sorted(x[2] for x in seen),
             'marker map | at one scene every cell is marked')
    bad = []
    for cell, keys, marker in seen:
        got_cell, fields = PJ.marked_cell(trees['point'], trees['companion'], marker)
        if got_cell is not cell or set(fields) != keys:
            bad.append(marker)
    chk.ok(not bad, 'marker map | site cell and fields equal what the seed hook hides, markers %d' % len(seen), bad[:8] or '')
try:
    PJ.marked_cell({}, {}, 'unknown/cell')
    got = 'mapped'
except Stop as e:
    got = e.category
chk.same(got, 'projection_identity', 'marker map | an unknown marker stops the S1 reading')

root = os.path.join(T, 'import_failure')''')
sub(N, '''             'import failure | record')
chk.finish()
''', '''             'import failure | record')

changes = X.binding_changes(os.environ['S12_D32'], D)     # what dev32 wrote for the same small ledgers
count = [0, 0, 0]
for rel, (digest, rows) in sorted(t33_boundary_leaves.LEAVES.items()):
    stored, here = os.path.join(os.environ['S12_T32'], 'boundary', rel), os.path.join(T, rel)
    chk.same(L.sha_file(stored), digest, 'against dev32 | %s | stored digest as listed' % rel)
    if not chk.ok(os.path.isfile(here), 'against dev32 | %s | written by dev33' % rel):
        continue
    n, bad = X.delta(L.jload(stored), L.jload(here), rows, changes)
    chk.ok(not bad, 'against dev32 | %s | only the %d listed leaves and the binding digests differ, scalars %d' % (
        rel, len(rows), n), bad[:8] or '')
    count = [count[0] + 1, count[1] + n, count[2] + len(rows)]
chk.note('against dev32: files %d | scalars %d | listed leaves %d' % tuple(count))
chk.finish()
''')

# ================================================================================================ supplement 11's checker
N = 't33_check11.py'
start(N, 's11/tests/t_check11.py', '61ae3ee2f722152ee25e29efda44220111d519dfa4376c3ed9b513662345bbde')
sub(N, '"""CL436 supplement 11, checkers.', '"""CL436 supplement 12 on dev33 (derived from s11/tests/t_check11.py; T3 is t33_t3.py), checkers.')
sub(N, R2, R3)
sub(N, "chk = L.Check('package dev32')", "chk = L.Check('package dev33')")
sub(N, "open(os.path.join(TS, 'dev32.tar.sha256')", "open(os.path.join(TS, 'dev33.tar.sha256')")
sub(N, "'dev32 | tar digest'", "'dev33 | tar digest'")
sub(N, "'dev32 | members compared", "'dev33 | members compared")
sub(N, "'dev32 | files outside", "'dev33 | files outside")

out = []
for name, text in NEW.items():
    ast.parse(text, name)
    need(text.endswith('\n') and '\r' not in text, 'line ends ' + name)
    p = S12 / 'tests' / name
    d = S12 / 'records' / ('D02_%s.diff' % name[:-3])
    need(not p.exists() and not d.exists(), 'an output exists: ' + name)
    diff = ''.join(difflib.unified_diff(TEXT[name].splitlines(True), text.splitlines(True), FROM[name],
                                        's12/tests/' + name))
    out.append((p, text, d, diff))
for p, text, d, diff in out:
    for path, body in ((p, text), (d, diff)):
        with open(str(path), 'x', encoding='utf-8', newline='\n') as f:
            f.write(body)
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), p.relative_to(S12).as_posix(), '| diff',
          d.relative_to(S12).as_posix())
