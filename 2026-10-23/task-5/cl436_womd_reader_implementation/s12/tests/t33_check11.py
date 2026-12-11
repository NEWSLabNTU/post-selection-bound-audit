"""CL436 supplement 12 on dev33 (derived from s11/tests/t_check11.py; T3 is t33_t3.py), checkers. They read saved results only (t3 also starts the self-check on the stand-in config).

  packages | pretest | t1 | capacity | t2 NAME | t3 | budget
"""
import copy
import glob
import json
import os
import re
import subprocess
import sys

import expect11 as E
import lib11
import tlib as L

env = os.environ
R, D, T, TS, H29, T32 = (env[k] for k in ('S11_R', 'S11_D', 'S11_T', 'S11_TS', 'S11_H29', 'S11_T32'))
AMENDMENT = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
REH29 = os.path.join(H29, 'rehearsal_real')
REH = os.path.join(T, 't1', 'rehearsal_real')


def schema():
    with open(os.path.join(D, AMENDMENT), encoding='utf-8') as f:
        return L.Schema(f.read())


def c_packages():
    chk = L.Check('package dev33')
    with open(os.path.join(TS, 'dev33.tar.sha256'), encoding='utf-8') as f:
        lines = [x for x in f.read().split('\n') if x.strip()]
    chk.ok(L.sha_file(os.path.join(D, 'code.tar')) == lines[0][:64], 'dev33 | tar digest')
    want = {x[66:]: x[:64] for x in lines[1:]}
    bad = [k for k, h in want.items() if not os.path.isfile(os.path.join(D, k)) or L.sha_file(os.path.join(D, k)) != h]
    chk.ok(not bad, 'dev33 | members compared %d, different 0' % len(want), bad or '')
    extra = []
    for d, _, files in os.walk(D):
        for f in files:
            rel = os.path.relpath(os.path.join(d, f), D).replace(os.sep, '/')
            if rel not in want and rel != 'code.tar':
                extra.append(rel)
    chk.ok(not extra, 'dev33 | files outside the digest list 0', extra or '')
    chk.finish()


# ------------------------------------------------------------------------------------------------ T1
def rehearsal_names():
    ev = L.jload(os.path.join(H29, 'STANDIN_EVIDENCE.json'))
    return ev['classes']['Rehearsal']['checks']


def access_records(root):
    out = {}
    for p in glob.glob(os.path.join(root, 'runs', '*', 'run', 'ACCESS_*.jsonl')):
        with open(p, encoding='utf-8') as f:
            out[os.path.relpath(p, root).replace(os.sep, '/')] = len([x for x in f if x.strip()])
    return out


def t1_issues(ev, rc, access):
    """Against the stored dev29 rehearsal."""
    old = L.jload(os.path.join(REH29, 'REHEARSAL_EVIDENCE.json'))
    got = {'rehearsal_' + k: v for k, v in ev['checks'].items()}
    got['rehearsal_rc0'] = rc == 0
    issues = []
    if set(got) != set(rehearsal_names()):
        issues.append('item names: %s' % sorted(set(got) ^ set(rehearsal_names())))
    issues += ['item not true: %s' % k for k, v in sorted(got.items()) if v is not True]
    for part in ('data', 'A', 'B'):
        a, b = copy.deepcopy(ev.get(part)), copy.deepcopy(old.get(part))
        if part == 'A':
            for x in (a, b):
                if isinstance(x, dict):
                    x.pop('max_abs_diff_native_vs_reference_m', None)
        issues += ['%s%s' % (part, d) for d in L.exact(a, b)[1]]
    if access != access_records(REH29):
        issues.append('access records: %s' % sorted(access.items()))
    return issues, len(got)


def time_file():
    out = {}
    with open(os.path.join(T, 't1', 'rehearsal.time'), encoding='utf-8') as f:
        text = f.read()
    out['rc'] = int(re.search(r'Exit status: (\d+)', text).group(1))
    out['peak'] = int(re.search(r'Maximum resident set size \(kbytes\): (\d+)', text).group(1)) * 1024
    return out


def c_t1():
    chk = L.Check('T1, the 24 rehearsal items on dev32')
    ev = L.jload(os.path.join(REH, 'REHEARSAL_EVIDENCE.json'))
    t = time_file()
    access = access_records(REH)
    issues, n = t1_issues(ev, t['rc'], access)
    for k, v in sorted(ev['checks'].items()):
        chk.ok(v is True, 'item rehearsal_%s' % k)
    chk.ok(t['rc'] == 0, 'item rehearsal_rc0')
    chk.same(n, 24, 'number of items')
    chk.ok(not issues, 'against stored dev29: names, data, counts of A, categories of B, access records',
           issues[:20] or '')
    from womdr import projection_bindings as PB
    cred = L.jload(os.path.join(REH, 'release', 'positive', 'credentials', 'CREDENTIAL_governing_specifications.json'))
    chk.same(cred['identities'].get('projection_sign'), json.loads(json.dumps(PB.release_identity())),
             'rehearsal release carries the projection-sign identity')
    chk.ok({h for _, h in PB.evidence_files()} <= set(cred['evidence_sha256']),
           'rehearsal release binds freeze record and amendment')
    chk.note('data', json.dumps(ev['data'], sort_keys=True))
    chk.note('A', json.dumps(ev['A'], sort_keys=True))
    chk.note('B', json.dumps(ev.get('B'), sort_keys=True))
    chk.note('access records', json.dumps(access, sort_keys=True))
    chk.note('process peak bytes', t['peak'])
    seen = [p for p in glob.glob(os.path.join(REH, '**', 'PROJECTION_SIGN*'), recursive=True)]
    chk.note('S1 files under the rehearsal root: %d' % len(seen))
    chk.note(E.T1_S1_LINE)
    chk.finish()


# ------------------------------------------------------------------------------------------------ pretest
def c_pretest():
    chk = L.Check('pretest of the comparisons on stored results')
    ev = L.jload(os.path.join(REH29, 'REHEARSAL_EVIDENCE.json'))
    access = access_records(REH29)
    issues, n = t1_issues(ev, 0, access)
    chk.ok(not issues and n == 24, 'stored dev29 rehearsal passes the T1 comparison, items %d' % n, issues or '')
    edits = {'item false': lambda e: e['checks'].update(A_second_scan_refused=False),
             'item absent': lambda e: e['checks'].pop('A_second_scan_refused'),
             'count of A': lambda e: e['A'].update(native_path=50),
             'category of B': lambda e: e['B'].update(join_map_empty='provider_setup'),
             'data': lambda e: e['data'].update(scenes=61)}
    for name, fn in edits.items():
        e = copy.deepcopy(ev)
        fn(e)
        chk.ok(bool(t1_issues(e, 0, access)[0]), 'negative control detected | T1, ' + name)
    chk.ok(bool(t1_issues(ev, 1, access)[0]), 'negative control detected | T1, exit code')
    chk.ok(bool(t1_issues(ev, 0, {})[0]), 'negative control detected | T1, access records')

    from standin import rehearse_real as RR                # the changed release builder, without any label
    from womdr import provider as PV
    from womdr import release as REL
    root = os.path.join(T, 'pretest_release')
    run_root = os.path.realpath(os.path.join(root, 'runs', 'x'))
    seals = []
    for s in REL.SEEDS:
        p = os.path.join(root, 'inputs', 'SEED_SEAL_%d.json' % s)
        seals.append((p, RR.put(p, json.dumps({'seed': str(s)}).encode('utf-8'))))
    add = os.path.join(D, 'governing', 'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md')
    cfg = {'addendum': [add, L.sha_file(add)], 'protected_roots': [], '_seal_files': seals,
           'noise': {'seal_sha256': {str(s): h for s, (_, h) in zip(REL.SEEDS, seals)}}}
    loc = {'standin-scene': {'path': os.path.join(T, 'no_such_source', 'a.pkl'), 'sha256': '0' * 64,
                             'scenario_id': 'standin-scene', 'sdc_id': '1'}}
    ann = {'path': os.path.join(T, 'no_such_source', 'labels.tfrecord'), 'sha256': '0' * 64, 'proto_dir': root,
           'track_id_counts': {'standin-scene': {'1': 1}}}
    p, h = RR.build_release(root, 'pretest', cfg, run_root, loc, ann)
    try:
        v = REL.verify_release(p, h, cfg, run_root, 'real')
        PV.check_source_metadata(v, [{'scenario_id': 'standin-scene'}], {'standin-scene': {'sdc_id': '1'}})
        got = 'verified'
    except Exception as e:
        got = type(e).__name__ + ' ' + str(e)[:120]
    chk.same(got, 'verified', 'changed release builder on stand-in locators: release verifies in real mode, no file opened')
    chk.same(PV.Boundary.snapshot()['real_constructed'], 0, 'changed release builder | providers constructed')

    cfg600 = L.jload(os.path.join(T32, 'runs', 'large600', 'config.json'))
    rows = lib11.roster(cfg600['ledgers']['20261006']['dir'])
    chk.same(len(rows), 600, 'stored large600 | roster read from INDEX and identities')
    chk.same(lib11.scale_issues(rows, rows), [], 'stored large600 | scale against itself')
    for j in range(6):
        more = [list(r) for r in rows]
        more[7][j] += 1
        chk.ok(bool(lib11.scale_issues(rows, more)), 'negative control detected | scale, ' + lib11.FIELDS[j])
    chk.ok(bool(lib11.scale_issues(rows[:-1], rows)), 'negative control detected | scale, scenes')

    sch = schema()
    rcs = {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}
    for name in ('dev32_4', 'large600'):
        run = os.path.join(T32, 'runs', name, 'run')
        t = lib11.partial_tree(run)
        n, bad = L.check_s1_run(t, rcs, sch, lib11.census_ids(t))
        chk.ok(not bad, 'stored %s | S1 check passes, paths %d' % (name, n), bad[:5] or '')
        n, bad = lib11.manifests_streamed(run)
        chk.ok(n > 0 and not bad, 'stored %s | manifests pass, entries %d' % (name, n), bad[:5] or '')
    t = lib11.partial_tree(os.path.join(T32, 'runs', 'dev29_a', 'run'))
    chk.same(len(L.check_s1_run(t, rcs, sch, ())[1]), 4, 'negative control detected | a run without S1 files')

    def m(event, name, t_, rss, hwm):
        return {'event': event, 'name': name, 't': t_, 'rss': rss, 'hwm': hwm}
    got = lib11.phases([m('begin', 'a', 1.0, 10, 50), m('end', 'a', 2.0, 20, 50),
                        m('begin', 'b', 3.0, 20, 50), m('end', 'b', 4.0, 25, 90)],
                       [0.5, 1.5, 2.5, 3.5], [5, 33, 99, 70])
    chk.same([got['a']['peak_lower'], got['a']['peak_upper'], got['a']['exact'], got['a']['samples']], [33, 50, False, 1],
             'phase arithmetic | high-water mark unchanged')
    chk.same([got['b']['peak_lower'], got['b']['peak_upper'], got['b']['exact'], got['b']['seconds']], [90, 90, True, 1.0],
             'phase arithmetic | high-water mark rose')
    g = lib11.GIB
    chk.same(lib11.budget([4 * g, 6 * g], 5 * g, g, g)['ram_bytes'], 10 * g, 'budget arithmetic | seed governs')
    chk.same(lib11.budget([g], 9 * g, g, g)['ram_bytes'], 12 * g, 'budget arithmetic | joint governs')
    chk.finish()


# ------------------------------------------------------------------------------------------------ T2
def c_capacity():
    chk = L.Check('capacity before the formal-scale run')
    mem = None
    with open('/proc/meminfo', encoding='ascii') as f:
        for line in f:
            if line.startswith('MemAvailable:'):
                mem = int(line.split()[1]) * 1024
    free = {}
    for k, p in (('evo_free', '/mnt/evo'), ('home_free', R)):
        st = os.statvfs(p)
        free[k] = st.f_bavail * st.f_frsize
    free['mem_available'] = mem
    for k, least in E.CAPACITY.items():
        chk.ok(free[k] >= least, '%s at least %d' % (k, least), free[k])
    chk.finish()


def c_t2(name):
    chk = L.Check('T2, %s' % name)
    need = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], E.SMOKE_SCENES if name == 'smoke' else None)
    cfg = L.jload(os.path.join(T, 'cohorts', name, 'config.json'))
    chk.same(sorted(cfg['stages']), ['arms', 'item12', 'noise', 'projection_sign'], 'four stages configured')
    for s in L.SEEDS:
        have = lib11.roster(cfg['ledgers'][str(s)]['dir'])
        bad = lib11.scale_issues(have, need)
        chk.ok(not bad, 'seed %d | no smaller than the real ledgers: scenes %d, actions %d (real %d, %d)' % (
            s, len(have), sum(r[2] for r in have), len(need), sum(r[2] for r in need)), bad or '')
    rdir = os.path.join(T, 'runs', name)
    rec = L.jload(os.path.join(rdir, 'RUN.json'))
    rcs = {k: v['rc'] for k, v in rec['steps'].items()}
    if not chk.same(rcs, {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, 'return codes'):
        chk.finish()
    run = os.path.join(rdir, 'run')
    for s in L.SEEDS:
        n = L.jload(os.path.join(run, 'seed', str(s), 'FINAL_IDS.json'))['n']
        chk.ok(n >= len(need), 'seed %d | final scenes %d, real %d' % (s, n, len(need)))
    chk.same(L.jload(os.path.join(run, 'joint', 'THRESHOLDS.json'))['gates'], {str(s): True for s in L.SEEDS},
             'three seeds pass the usability gate')
    tree = lib11.partial_tree(run)
    n, bad = L.check_s1_run(tree, rcs, schema(), lib11.census_ids(tree))
    chk.ok(not bad, 'four S1 files complete, no failure file, donor digests equal, listed paths %d' % n, bad[:10] or '')
    if L.s1_main() in tree:
        site = json.loads(tree[L.s1_main()].decode('utf-8')).get('site', {})
        chk.same(site.get('windows_aligned'), True, 'cross-seed value formed')
    n, bad = lib11.manifests_streamed(run)
    chk.ok(n > 0 and not bad, 'manifest entries recomputed %d, different 0' % n, bad[:10] or '')
    for step, one in rec['steps'].items():
        want = E.JOINT_EVENTS if step == 'joint' else E.SEED_EVENTS
        chk.same(sorted(one['phases']), sorted(want + ['process']), '%s | phases marked' % step)
        chk.ok(one['samples'] > 0, '%s | memory samples %d' % (step, one['samples']))
        key = 'projection_sign_joint.run' if step == 'joint' else 'projection_sign.run'
        chk.note(step, 'seconds', one['seconds'], 'maxrss', one['maxrss'], 'S1', json.dumps(one['phases'].get(key)),
                 'process', json.dumps(one['phases'].get('process')))
    size = 0
    for d, _, files in os.walk(run):
        size += sum(os.path.getsize(os.path.join(d, f)) for f in files)
    chk.note('run output bytes', size)
    chk.finish()


def c_budget():
    chk = L.Check('T2, proposed budget.ram_bytes')
    rec = L.jload(os.path.join(T, 'runs', 'formal', 'RUN.json'))['steps']

    def peak(step):
        return max(rec[step]['maxrss'], rec[step]['phases']['process']['peak_upper'])
    with open(os.path.join(T, 'out', 'release_overhead.txt'), encoding='utf-8') as f:
        rel = json.loads(f.read().strip().splitlines()[-1])
    chk.same(rel['scenes'], L.jload(os.path.join(T, 'layout.json'))['prenative'], 'release document at formal scale')
    out = lib11.budget([peak(str(s)) for s in L.SEEDS], peak('joint'), time_file()['peak'], rel['peak_increase'])
    out['peaks'] = {k: peak(k) for k in rec}
    with open(os.path.join(T, 'BUDGET.json'), 'x', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    chk.note(json.dumps(out, sort_keys=True))
    chk.finish()


# ------------------------------------------------------------------------------------------------ T3
def c_t3():
    chk = L.Check('T3, rehearsal of the pre-access self-check')
    script = os.path.join(TS, 's1_prepare_check.py')
    cfg = os.path.join(T, 'cohorts', 'smoke', 'config.json')
    out_dir = os.path.join(T, 't3')
    os.makedirs(out_dir)
    before = L.sha_file(script)
    for name, case in E.T3_CASES.items():
        e = dict(env)
        parts = e['PYTHONPATH'].split(os.pathsep)
        if case['drop_frozen']:
            frozen = os.path.join(D, 'frozen')
            chk.same(parts.count(frozen), 1, '%s | frozen was on PYTHONPATH once' % name)
            parts = [p for p in parts if p != frozen]
        e['PYTHONPATH'] = os.pathsep.join(parts)
        p = subprocess.run([sys.executable, '-B', script, '--config', cfg, '--config-sha', L.sha_file(cfg),
                            '--package-root', D], cwd=D, env=e, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        with open(os.path.join(out_dir, '%s.json' % name), 'x', encoding='utf-8') as f:
            f.write(p.stdout)
        with open(os.path.join(out_dir, '%s.stderr.txt' % name), 'x', encoding='utf-8') as f:
            f.write(p.stderr)
        chk.same(p.returncode, case['rc'], '%s | return code' % name)
        try:
            doc = json.loads(p.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            chk.ok(False, '%s | output is one JSON line' % name)
            continue
        chk.same(doc.get('pass'), case['passed'], '%s | verdict' % name)
        chk.same(doc.get('category'), None, '%s | the check itself ran' % name)
        for phase, want in case['phases'].items():
            got = dict((doc.get('phases') or {}).get(phase) or {})
            opened = got.pop('opened', 0)
            chk.same(got, want, '%s | %s' % (name, phase))
            chk.ok(opened > 0, '%s | %s | the open audit saw files: %d' % (name, phase, opened))
    chk.same(L.sha_file(script), before, 'script unchanged')
    chk.finish()


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 't2':
        c_t2(sys.argv[2])
    else:
        {'packages': c_packages, 'pretest': c_pretest, 't1': c_t1, 'capacity': c_capacity, 't3': c_t3,
         'budget': c_budget}[cmd]()
