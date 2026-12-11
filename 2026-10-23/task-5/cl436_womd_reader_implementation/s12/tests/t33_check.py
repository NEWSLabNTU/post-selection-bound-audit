"""CL436 supplement 12 on dev33 (derived from s10/tests/t_check_r2.py), checkers. They read saved results only; each prints its scope, counts and failures.

  python -B t33_check.py packages | core | pretest | t4a | t4b | t3 | t1 | inject | harness
packages  both deployed packages against the digest lists of their tars
core      the frozen core's own tests
pretest   every comparison below, first on the stored dev29 stand-in results (harness_29), with negative controls
t4a       dev29 twice on one cohort: differences only inside the fixed exceptions (supplement 10C item 4)
t4b       dev33 against dev29: registered products byte for byte; only the declared S1 files are new
t3        full entry: zero counted calls in the analysis scopes, donor digests equal, the real Writer wrote all four files
t1        independent reference against what the reader wrote, every scalar
inject    fault injections against t33_expect.INJECTIONS
harness   the full stand-in harness against its own checks, the stored dev29 evidence and supplement 10B item 1
"""
import copy
import json
import os
import re
import subprocess
import sys

import tlib as L
import t33_boundary_leaves
import t33_delta as X
import t33_expect as E
import t33_leaves

env = os.environ
D32, T32, HO32 = (env[k] for k in ('S12_D32', 'S12_T32', 'S12_H32'))        # dev32 and what it wrote; read only
RT, D, D29, T, HO, H29, TS = (env[k] for k in ('S10_R', 'S10_D', 'S10_D29', 'S10_T', 'S10_HO', 'S10_H29', 'S10_TS'))
AMENDMENT = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'


def schema():
    with open(os.path.join(D, AMENDMENT), encoding='utf-8') as f:
        return L.Schema(f.read())


def run_dir(name):
    return os.path.join(T, 'runs', name)


def tree_of(name):
    return L.load_tree(os.path.join(run_dir(name), 'run'))


def rcs_of(name):
    return {k: v['rc'] for k, v in L.jload(os.path.join(run_dir(name), 'RUN.json'))['steps'].items()}


def ids_of(tree):
    out = set()
    for rel, data in tree.items():
        if rel.endswith('/CENSUS.jsonl'):
            out |= {json.loads(x)['scenario_id'] for x in data.decode('utf-8').splitlines() if x.strip()}
    return out


def show_compare(chk, res, what):
    chk.note('%s | files %d | byte-equal %d | equal under an exception %d: %s' % (
        what, res['files'], res['byte_equal'], len(res['equal_under_exception']), res['equal_under_exception']))
    chk.note('%s | fields that differed inside the exceptions: %s' % (what, res['fields_that_differed']))
    chk.ok(res['files'] > 0 and not res['diffs'], '%s | differences outside the exceptions 0' % what, res['diffs'] or '')


def show_manifests(chk, tree, what):
    n, bad = L.verify_manifests(tree)
    chk.ok(n > 0 and not bad, '%s | manifest entries recomputed %d, different 0' % (what, n), bad[:10] or '')


# ------------------------------------------------------------------------------------------------ packages, core
def c_packages():
    chk = L.Check('packages')
    for code, name in ((D29, 'dev29'), (D32, 'dev32'), (D, 'dev33')):
        with open(os.path.join(TS, '%s.tar.sha256' % name), encoding='utf-8') as f:
            lines = [x for x in f.read().split('\n') if x.strip()]
        chk.ok(lines[0].endswith('  %s.tar' % name) and L.sha_file(os.path.join(code, 'code.tar')) == lines[0][:64],
               '%s | tar digest' % name)
        want = {x[66:]: x[:64] for x in lines[1:]}
        bad = [k for k, h in want.items()
               if not os.path.isfile(os.path.join(code, k)) or L.sha_file(os.path.join(code, k)) != h]
        chk.ok(not bad, '%s | members compared %d, different 0' % (name, len(want)), bad or '')
        extra = []
        for d, _, files in os.walk(code):
            for f in files:
                rel = os.path.relpath(os.path.join(d, f), code).replace(os.sep, '/')
                if rel not in want and f.endswith(('.py', '.md', '.json', '.pyc')):
                    extra.append(rel)
        chk.ok(not extra, '%s | code files outside the digest list 0' % name, extra or '')
    chk.finish()


def c_core():
    import t33_ref as R
    chk = L.Check('frozen core tests')
    for rel, good in R.verify_core(D):
        chk.ok(good, 'loaded core is the frozen file | ' + rel)
    path = os.path.join(TS, 'test_cl485_core.py')
    chk.ok(L.sha_file(path) == R.freeze_rows(D)['test_cl485_core.py'], 'test file is the frozen one')
    p = subprocess.run([sys.executable, '-B', path], capture_output=True, text=True, cwd=D)
    print(p.stdout + p.stderr)
    chk.ok(p.returncode == 0 and re.search(r'^Ran 8 tests', p.stderr, re.M) and re.search(r'^OK$', p.stderr, re.M),
           'eight tests, all OK', 'rc %d' % p.returncode)
    chk.finish()


# ------------------------------------------------------------------------------------------------ pretest
def c_pretest():
    import t33_ref as R
    chk = L.Check('pretest: comparator checks on stored results')
    stored = os.path.join(H29, 'base', 'run')
    base = L.load_tree(stored)
    show_compare(chk, L.compare_runs(base, dict(base)), 'stored base run against itself')
    show_manifests(chk, base, 'stored base run')

    def edit_json(rel, fn, seq=None):
        def run(t):
            doc = json.loads(t[rel].decode('utf-8'))
            fn(doc)
            t[rel] = L.encode(doc) if seq is None else (json.dumps(doc, sort_keys=True) + '\n').encode('utf-8')
        return run

    def edit(*fns):
        t = dict(base)
        for fn in fns:
            fn(t)
        return t

    def put(rel, data):
        return lambda t: t.__setitem__(rel, data)

    def line(rel, name, new):
        def run(t):
            rows = t[rel].decode('utf-8').split('\n')
            hit = [i for i, x in enumerate(rows) if x.endswith('  ' + name)]
            if len(hit) != 1:
                raise ValueError('manifest line ' + name)
            rows[hit[0]] = new + '  ' + name
            t[rel] = '\n'.join(rows).encode('utf-8')
        return run

    s6 = 'seed/20261006/'
    st_time = edit_json('run/STATUS.json', lambda d: d['seeds']['20261006'].update(time='2000-01-01T00:00:00+08:00',
                                                                                  products_sha256='1' * 64))
    access = edit_json('run/ACCESS_20261006.jsonl', lambda d: d.update(time='2000-01-01T00:00:00+08:00'), seq=True)
    seconds = edit_json(s6 + 'INPUT_STATUS.json', lambda d: d.update(seconds=-1.5))
    done = put('joint/DONE', b'done 2000-01-01T00:00:00+08:00\n')
    allowed = edit(st_time, access, seconds, done, line(s6 + 'SHA256SUMS.txt', s6 + 'INPUT_STATUS.json', '2' * 64))
    res = L.compare_runs(base, allowed)
    show_compare(chk, res, 'control, only excepted fields changed')
    chk.same(len(res['equal_under_exception']), 5, 'control, only excepted fields changed | files excepted')

    s1 = L.s1_main(20261006)

    def add_s1(t):
        t[s1] = b'{}\n'
        rows = t[s6 + 'SHA256SUMS.txt'].decode('utf-8').rstrip('\n').split('\n') + ['3' * 64 + '  ' + s1]
        t[s6 + 'SHA256SUMS.txt'] = ('\n'.join(sorted(rows, key=lambda x: x.split('  ', 1)[1])) + '\n').encode('utf-8')
    added = edit(add_s1)
    show_compare(chk, L.compare_runs(base, added, expect_added={s1}), 'control, declared S1 file added')
    show_compare(chk, L.compare_runs(base, added, strip_s1=True), 'control, S1 file left out')
    negatives = {
        'one byte of READINGS': edit(put('joint/READINGS.json', base['joint/READINGS.json'].replace(b'1', b'2', 1))),
        'extra file': edit(put(s6 + 'EXTRA.json', b'{}\n')),
        'missing file': edit(lambda t: t.pop(s6 + 'WINNERS.jsonl')),
        'other field of INPUT_STATUS': edit(edit_json(s6 + 'INPUT_STATUS.json', lambda d: d.update(n=d['n'] + 1))),
        'other field of STATUS': edit(edit_json('run/STATUS.json', lambda d: d['seeds']['20261006'].update(state='x'))),
        'other field of ACCESS': edit(edit_json('run/ACCESS_20261006.jsonl', lambda d: d.update(attempt=2), seq=True)),
        'other line of the seed manifest': edit(line(s6 + 'SHA256SUMS.txt', s6 + 'WINNERS.jsonl', '4' * 64)),
        'DONE of another form': edit(put('joint/DONE', b'done\n')),
        'undeclared S1 file': added,
    }
    for name, t in negatives.items():
        res = L.compare_runs(base, t)
        chk.ok(bool(res['diffs']), 'negative control detected | ' + name, res['diffs'][:2])
    chk.ok(bool(L.verify_manifests(negatives['one byte of READINGS'])[1]), 'negative control detected | manifest digest')
    chk.ok(bool(L.compare_runs(base, dict(base), expect_added={s1})['diffs']), 'negative control detected | declared file absent')

    for name, a, b in (('int against float', 1, 1.0), ('bool against int', True, 1), ('signed zero', 0.0, -0.0),
                       ('null against zero', None, 0), ('last bit', 0.1 + 0.2, 0.3), ('key set', {'a': 1}, {'b': 1}),
                       ('list length', [1], [1, 1])):
        chk.ok(bool(L.exact(a, b)[1]), 'negative control detected | exact compare, ' + name)

    for rel, good in R.verify_core(D):
        chk.ok(good, 'loaded core is the frozen file | ' + rel)
    sch = schema()
    chk.note('closed field list: files %d, patterns %d' % (len(sch.files), sch.n_patterns))
    for name in ('base', 'two_pass_no_ref', 'one_pass', 'zero_pass', 'item11_large'):
        cfg = L.jload(os.path.join(H29, name, 'config.json'))
        co = R.Cohort(cfg)
        run = os.path.join(H29, name, 'run')
        chk.same(co.final, L.jload(os.path.join(run, 'seed', '20261006', 'FINAL_IDS.json'))['ids'],
                 'stored %s | final list' % name)
        docs, passers, marks = {}, [], {}
        for s in L.SEEDS:
            rule = R.donor_rule(co, s)
            agg = L.jload(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
            cell = agg['item12']['12a']['swap|donor']
            chk.same({k: cell[k] for k in ('point', 'numerator_support', 'empty_pool')}, rule['item12a'],
                     'stored %s %d | donor rule reproduces item 12a swap|donor exactly' % (name, s))
            docs[s] = R.expected_seed(D, co, s, rule, marks)
            n, bad = sch.check(L.s1_main(s), docs[s], co.cached)
            chk.ok(not bad, 'stored %s %d | reference document within the closed list, paths %d' % (name, s, n), bad[:5] or '')
            if agg['gate']['pass']:
                passers.append(s)
        chk.same(passers, E.PASSERS[{'base': 'base160', 'two_pass_no_ref': 'two110', 'one_pass': 'one110',
                                     'zero_pass': 'zero110', 'item11_large': 'large600'}[name]],
                 'stored %s | passers' % name)
        doc = R.expected_joint(D, co.final, docs, passers, marks=marks)
        n, bad = sch.check(L.s1_main(), doc, co.cached)
        chk.ok(not bad, 'stored %s | reference cross-seed document within the closed list, paths %d' % (name, n),
               bad[:5] or '')
        n, diffs = L.exact(doc, json.loads(L.encode(doc).decode('utf-8')))
        chk.ok(not diffs, 'stored %s | reference document against its serialized copy, scalars %d' % (name, n))
    sample = docs[20261006]
    for name, fn in (('coordinate key in bindings', lambda d: d['bindings'].update(coordinate_system='x')),
                     ('unlisted field', lambda d: d['point'].update(extra=1)),
                     ('identifier', lambda d: d.update(analysis=co.cached[0])),
                     ('per-window list', lambda d: d['point'].update(windows=list(range(len(co.final)))))):
        bad_doc = copy.deepcopy(sample)
        fn(bad_doc)
        chk.ok(bool(sch.check(L.s1_main(20261006), bad_doc, co.cached)[1]), 'negative control detected | schema, ' + name)
    bad_doc = copy.deepcopy(sample)
    bad_doc['replicates'][999][0] = -1.0
    chk.same(len(L.exact(bad_doc, sample)[1]), 1, 'negative control detected | one replicate value')

    _, issues = L.check_s1_run(base, {}, sch, ())
    chk.same(len(issues), 4, 'negative control detected | stored dev29 run has none of the four S1 files')
    host = {k: 1 for k in ('provider:select_provider', 'provider:construct', 'provider:consume_attempt', 'truth_entry:scan',
                           'truth_entry:annotations', 'truth_entry:standin_file_open', 'cache_build:Cache',
                           'cache_build:Cache.load', 'cache_build:prepare_mapping', 'selection:donor_pools',
                           'cache_build:build_matrix')}
    rec = {'counts': {'host': host, 'prepare': {'analysis_calls': 1}, 'run': {'analysis_calls': 1}},
           'opened': {'run': {'other': []}}}
    chk.same(L.check_counts(rec, 'seed', True), [], 'control | counter record')
    for name, fn in (('provider call in the hook', lambda r: r['counts']['run'].update({'provider:construct': 1})),
                     ('foreign file', lambda r: r['opened']['run']['other'].append('/x')),
                     ('no positive control', lambda r: r['counts']['host'].pop('truth_entry:scan')),
                     ('hook not called', lambda r: r['counts'].pop('run'))):
        r = copy.deepcopy(rec)
        fn(r)
        chk.ok(bool(L.check_counts(r, 'seed', True)), 'negative control detected | counters, ' + name)

    issues, _ = harness_issues(H29, H29, sch)
    kinds = sorted({k for k, _ in issues})
    chk.same(kinds, ['check_names', 'not_run', 's1_joint_missing', 's1_seed_missing'],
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


# ------------------------------------------------------------------------------------------------ test 4
def c_t4a():
    chk = L.Check('test 4a, dev29 twice on one cohort')
    a, b = tree_of('dev29_a'), tree_of('dev29_b')
    for name, t in (('dev29_a', a), ('dev29_b', b)):
        chk.same(rcs_of(name), {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, name + ' | return codes')
        show_manifests(chk, t, name)
        chk.same(sorted(k for k in t if L.is_s1(k)), [], name + ' | S1 files')
    show_compare(chk, L.compare_runs(a, b), 'dev29_b against dev29_a')
    chk.finish()


def c_t4b():
    chk = L.Check('test 4b, dev33 against dev29')
    sch = schema()
    a = tree_of('dev29_a')
    four, three = tree_of('dev33_4'), tree_of('dev33_3')
    for name, t in (('dev33_4', four), ('dev33_3', three)):
        chk.same(rcs_of(name), {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, name + ' | return codes')
        show_manifests(chk, t, name)
    show_compare(chk, L.compare_runs(a, four, expect_added=L.S1_FOUR), 'dev33_4 against dev29_a')
    show_compare(chk, L.compare_runs(a, three), 'dev33_3 against dev29_a')
    n, bad = L.check_s1_run(four, rcs_of('dev33_4'), sch, ids_of(four))
    chk.ok(not bad, 'dev33_4 | four S1 files written and complete, no failure file, listed paths %d' % n, bad[:10] or '')
    for s in L.SEEDS:
        for f in E.ITEM12_PRODUCTS:
            rel = 'seed/%d/%s' % (s, f)
            chk.ok(rel in a and four.get(rel) == a[rel] and three.get(rel) == a[rel],
                   'item 12 product | %s | byte-equal to dev29 with and without S1' % rel)
    chk.finish()


# ------------------------------------------------------------------------------------------------ tests 3 and 1
def c_t3():
    chk = L.Check('test 3, full entry')
    sch = schema()
    for spec in E.PLANS['t3']:
        name = spec['run']
        t = tree_of(name)
        rcs = rcs_of(name)
        chk.same(rcs, {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, name + ' | return codes')
        n, bad = L.check_s1_run(t, rcs, sch, ids_of(t))
        chk.ok(not bad, '%s | real Writer wrote the four files, complete, no failure file, listed paths %d' % (name, n),
               bad[:10] or '')
        show_manifests(chk, t, name)
        if spec.get('release'):
            chk.ok('run/RELEASE.json' in t, name + ' | verified release recorded')
        for s in L.SEEDS:
            ds = json.loads(t.get(L.s1_main(s), b'{}').decode('utf-8')).get('donor_sequence') or {}
            chk.ok(ds.get('equal') is True and ds.get('item12_sha256') and ds['item12_sha256'] == ds.get('hook_sha256'),
                   '%s %d | donor digests equal' % (name, s),
                   '%s / %s' % (ds.get('item12_sha256'), ds.get('hook_sha256')))
        for step in [str(s) for s in L.SEEDS] + ['joint']:
            rec = L.jload(os.path.join(run_dir(name), 'count_%s.json' % step))
            chk.note(name, step, 'counts', json.dumps(rec['counts'], sort_keys=True), 'opened',
                     json.dumps(rec['opened'], sort_keys=True))
            bad = L.check_counts(rec, step, step == '20261006')
            chk.ok(not bad, '%s %s | zero counted calls in analysis scopes, positive controls present' % (name, step),
                   bad or '')
    chk.finish()


def c_t1():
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
def c_inject():
    import t33_ref as R
    chk = L.Check('test 2, injections through the full entry')
    sch = schema()
    a, clean = tree_of('dev29_a'), tree_of('dev33_4')
    co = R.Cohort(L.jload(os.path.join(run_dir('dev33_4'), 'config.json')))
    docs = {s: json.loads(clean[L.s1_main(s)].decode('utf-8')) for s in L.SEEDS}
    rules = {}
    for name, exp in E.INJECTIONS.items():
        run = 'inject_' + name
        t = tree_of(run)
        chk.same(rcs_of(run), {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, run + ' | return codes')
        show_compare(chk, L.compare_runs(a, t, strip_s1=True), run + ' | registered products against dev29_a')
        show_manifests(chk, t, run)
        absent = {int(k.split('/')[1]) for k in exp['failure_files'] if k.startswith('seed/')}
        files = [L.s1_main(s) for s in L.SEEDS if s not in absent] + list(exp['failure_files']) + \
            ([L.s1_main()] if exp['joint'] else [])
        chk.same(sorted(k for k in t if L.is_s1(k)), sorted(files), run + ' | S1 files written')
        for s in L.SEEDS:
            rel = L.s1_main(s)
            if s in exp['failed_main']:
                stage, category, kind = exp['failed_main'][s]
                ds = {'item12_sha256': None, 'hook_sha256': None, 'equal': False, 'draws': None}
                if kind != 'none':
                    if s not in rules:
                        rules[s] = R.donor_rule(co, s)
                    draws = rules[s]['draws']
                    ds['item12_sha256'] = L.donor_digest(co.final, draws)
                    if kind == 'mutated':
                        changed = [d.copy() for d in draws]
                        i = next(k for k, d in enumerate(changed) if len(d))
                        changed[i][0] = (changed[i][0] + 1) % len(changed)
                        ds.update(hook_sha256=L.donor_digest(co.final, changed), draws=int(sum(len(d) for d in draws)))
                want = {'analysis': 'projection_sign_S1', 'status': 'failed', 'seed': s, 'site_index': 1,
                        'bindings': R.bindings(D), 'failure': {'stage': stage, 'category': category}, 'donor_sequence': ds}
                chk.same(json.loads(t.get(rel, b'null').decode('utf-8')), want, '%s | %s' % (run, rel))
            elif s not in absent:
                chk.ok(t.get(rel) == clean[rel], '%s | %s equals the run without a fault, byte for byte' % (run, rel))
        for rel, want in exp['failure_files'].items():
            chk.same(json.loads(t.get(rel, b'null').decode('utf-8')), want, '%s | %s' % (run, rel))
        if exp['joint']:
            want = R.expected_joint(D, co.final, docs, E.PASSERS['t4'], failed=exp['joint_failed'])
            chk.same(json.loads(t.get(L.s1_main(), b'null').decode('utf-8')), want, '%s | cross-seed record' % run)
        ids = ids_of(t)
        for rel in sorted(k for k in t if L.is_s1(k)):
            chk.same(sch.check(rel, json.loads(t[rel].decode('utf-8')), ids)[1], [], '%s | closed list %s' % (run, rel))
        for step in [str(s) for s in L.SEEDS] + ['joint']:
            rec = L.jload(os.path.join(run_dir(run), 'count_%s.json' % step))
            here, in12 = step in [str(x) for x in exp['at']], name in E.ITEM12_INJECT
            chk.same(rec['inject'], name if here and not in12 else None, '%s %s | injected' % (run, step))
            if in12:
                host = {k: v for k, v in rec['counts'].get('host', {}).items() if k.startswith(('injected:', 'attempt:'))}
                chk.same(host, E.ITEM12_EVENTS[name] if here else {}, '%s %s | the fault fired as planned' % (run, step))
                if step != 'joint':
                    for f in E.ITEM12_PRODUCTS:
                        rel = 'seed/%s/%s' % (step, f)
                        chk.ok(rel in a and t.get(rel) == a[rel], '%s | %s byte-equal to dev29' % (run, rel))
            bad = L.check_counts(rec, step, step == '20261006')
            chk.ok(not bad, '%s %s | zero counted calls in analysis scopes' % (run, step), bad or '')
    chk.finish()


# ------------------------------------------------------------------------------------------------ harness
def run_roots(root):
    out = {}
    for d, _, files in os.walk(root):
        if 'STATUS.json' in files and os.path.basename(d) == 'run':
            rr = os.path.dirname(d)
            st = L.jload(os.path.join(d, 'STATUS.json')).get('seeds', {})
            out[os.path.relpath(rr, root).replace(os.sep, '/')] = {
                'complete': sorted(int(s) for s, e in st.items() if e.get('state') == 'complete'),
                'joint_done': os.path.exists(os.path.join(rr, 'joint', 'DONE'))}
    return out


def cohort_rcs(ev):
    out = {}
    for name, c in ev['cohorts'].items():
        res = c.get('result', c)
        out[name] = {'seeds': {str(k): v.get('rc') for k, v in (res.get('seeds') or {}).items()},
                     'joint': (res.get('joint') or {}).get('rc'), 'state': c.get('state')}
    return out


def harness_issues(root, baseline, sch):
    """(issues as (kind, detail), counts). The expected run roots, return codes and check names are read from the stored
    dev29 evidence."""
    ev, old = [L.jload(os.path.join(x, 'STANDIN_EVIDENCE.json')) for x in (root, baseline)]
    issues = []
    cnt = {'checks': 0, 'failed': 0, 's1_files': 0, 'paths': 0, 'run_roots': 0, 'manifests_listing_s1': 0}
    if ev.get('errors'):
        issues.append(('errors', sorted(ev['errors'])))
    for cls, v in ev['classes'].items():
        for k, x in v['checks'].items():
            cnt['checks'] += 1
            if x is not True:
                cnt['failed'] += 1
                issues.append(('check_failed', '%s: %s' % (cls, k)))
    if sorted(ev.get('not_run', [])) != sorted(E.HARNESS_NOT_RUN):
        issues.append(('not_run', ev.get('not_run', [])))
    want, got = set(), {(c, k) for c, v in ev['classes'].items() for k in v['checks']}
    for c, v in old['classes'].items():
        for k in v['checks']:
            if c != E.HARNESS_SKIPPED_CLASS and not (c == 'Receipts/Scalar' and re.fullmatch(E.HARNESS_SKIPPED_NAMES, k)):
                want.add((c, k))
    want |= {('Receipts/Scalar', k) for k in E.HARNESS_ADDED_NAMES}
    if want != got:
        issues.append(('check_names', {'missing': sorted(want - got)[:20], 'unexpected': sorted(got - want)[:20]}))
    a, b = cohort_rcs(ev), cohort_rcs(old)
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            issues.append(('cohort_rc', '%s: %r / stored %r' % (k, a.get(k), b.get(k))))
    roots, expected = run_roots(root), run_roots(baseline)
    for k in sorted(set(roots) | set(expected)):
        if roots.get(k) != expected.get(k):
            issues.append(('run_roots', '%s: %r / stored %r' % (k, roots.get(k), expected.get(k))))
    cnt['run_roots'] = len(roots)
    for rr, e in expected.items():
        for s in e['complete']:
            if not os.path.exists(os.path.join(root, rr, L.s1_main(s))):
                issues.append(('s1_seed_missing', '%s %d' % (rr, s)))
        if e['joint_done'] and not os.path.exists(os.path.join(root, rr, L.s1_main())):
            issues.append(('s1_joint_missing', rr))
    for d, _, files in os.walk(root):
        for f in files:
            if not f.startswith('PROJECTION_SIGN'):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, '/')
            if f.endswith('_FAILURE.json'):
                issues.append(('failure_file', rel))
                continue
            m = re.search(r'(seed/%s|joint)/PROJECTION_SIGN\.json$' % L.SEED_RX, rel)
            if not m:
                issues.append(('s1_path', rel))
                continue
            doc = L.jload(p)
            cnt['s1_files'] += 1
            if doc.get('status') != 'complete':
                issues.append(('s1_status', rel))
            ids = set()
            rr = os.path.join(root, rel[:m.start()])
            for s in L.SEEDS:
                q = os.path.join(rr, 'seed', str(s), 'CENSUS.jsonl')
                if os.path.exists(q):
                    with open(q, encoding='utf-8') as fh:
                        ids |= {json.loads(x)['scenario_id'] for x in fh if x.strip()}
            n, bad = sch.check(m.group(0), doc, ids)
            cnt['paths'] += n
            issues += [('closed_list', '%s: %s' % (rel, x)) for x in bad[:5]]
            mp = os.path.join(os.path.dirname(p), 'SHA256SUMS.txt')
            if os.path.exists(mp):
                with open(mp, 'rb') as fh:
                    listed = {name.strip(): h for h, name in L.manifest_lines(fh.read())}
                if listed.get(m.group(0)) != L.sha_file(p):
                    issues.append(('s1_manifest', rel))
                cnt['manifests_listing_s1'] += 1
    return issues, cnt


def c_harness():
    chk = L.Check('full stand-in harness, stand-in only')
    issues, cnt = harness_issues(HO, H29, schema())
    chk.note('counts', json.dumps(cnt, sort_keys=True))
    chk.note('not run', json.dumps(L.jload(os.path.join(HO, 'STANDIN_EVIDENCE.json')).get('not_run', []), ensure_ascii=False))
    for kind in ('errors', 'check_failed', 'not_run', 'check_names', 'cohort_rc', 'run_roots', 's1_seed_missing',
                 's1_joint_missing', 'failure_file', 's1_path', 's1_status', 'closed_list', 's1_manifest'):
        hit = [d for k, d in issues if k == kind]
        chk.ok(not hit, 'harness | %s: 0' % kind, hit[:10] or '')
    chk.ok(cnt['checks'] > 0 and cnt['s1_files'] > 0, 'harness | scope is not empty')
    chk.finish()


if __name__ == '__main__':
    {'packages': c_packages, 'core': c_core, 'pretest': c_pretest, 't4a': c_t4a, 't4b': c_t4b, 't3': c_t3, 't1': c_t1,
     'inject': c_inject, 'harness': c_harness}[sys.argv[1]]()
