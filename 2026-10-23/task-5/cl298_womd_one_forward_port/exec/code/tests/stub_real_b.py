"""CL298 v2: stubbed real-mode rehearsal of cl298_b.py (user ruling of 2026-11-19, conditions 2-3).

No truth is read.  Before cl298_b is used, cl131.common.check_split and cl131.scoring.H5Truth are replaced by stubs, h5py is
replaced by a module whose File() raises, and the label-table loaders (cl244_run.load_env, cl162.labels.open_label_table)
are replaced by functions that raise.  The references are synthetic: written here from this harness's own dry outputs
(phase1), never from a CL259 / CL290 data row.  Every line of cl298_b.py executed in each step is recorded.

  phase1 --config C --seed S --out D --trace T         traced cl298_b.run(mode='dry')   (the v2 B rehearsal)
  refs   --config C --phase1 D6 D7 D8 --out R          synthetic references, stub entry, stub unlocks, stub configs
  real   --config C --out D --trace T --expect V       traced cl298_b.run(mode='real') with stubs; V = pass|cmpfail|identfail
  unit   --out D --trace T                             failure branches of read_truth_audited on three tiny windows
  cover  --out F --trace NAME=T ...                    executable-line coverage of cl298_b.py by step
"""
import argparse
import collections
import csv
import json
import os
import shutil
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)
B_PATH = os.path.realpath(os.path.join(CODE, 'cl298_b.py'))
LINES = set()
_seen = {}


def _local(frame, event, arg):
    if event == 'line':
        LINES.add(frame.f_lineno)
    return _local


def _global(frame, event, arg):
    fn = frame.f_code.co_filename
    hit = _seen.get(fn)
    if hit is None:
        hit = _seen[fn] = os.path.realpath(fn) == B_PATH
    if hit:
        LINES.add(frame.f_lineno)
        return _local
    return None


# ------------------------------------------------------------------------------------------------ guards (installed first)
class _Refused(RuntimeError):
    pass


def _refuse(*a, **k):
    raise _Refused('stub rehearsal: truth / label access refused')


_h5 = types.ModuleType('h5py')
_h5.File = _refuse
sys.modules['h5py'] = _h5
import numpy as np  # noqa: E402
import cl131.common  # noqa: E402
import cl131.scoring  # noqa: E402
import cl244_run  # noqa: E402

cl244_run.load_env = _refuse
STATE = {'Y0': None, 'wids': None, 'instances': [], 'gate_calls': [], 'construct_raise': False, 'get_hook': None}


def stub_check_split(split, purpose, unlock=None):
    STATE['gate_calls'].append([split, purpose])
    if split != 'dev' or purpose != 'scoring' or not isinstance(unlock, dict) or unlock.get('stub') is not True:
        raise RuntimeError('stub gate: unexpected arguments')
    return {'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'stub': True}


class _StubFile:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


class StubH5Truth:
    """Returns the CL259 dry truth of the window (float64, (31, 4) with the first 30 rows / 2 columns used) and an
    all-valid mask of 31 frames.  Constructed only after the stub gate."""

    def __init__(self, split, h5_path, cache_dir, purpose='scoring', unlock=None):
        if STATE['construct_raise']:
            raise OSError('stub constructor failure')
        if split != 'dev' or purpose != 'scoring' or not (isinstance(unlock, dict) and unlock.get('stub') is True):
            raise RuntimeError('stub H5Truth: unexpected arguments')
        import cl298_b as B
        self.y = B.dry_truth(STATE['Y0'])
        self.index = {w: k for k, w in enumerate(STATE['wids'])}
        self.f = _StubFile()
        self.calls = collections.Counter()
        self.h5_path = h5_path
        STATE['instances'].append(self)

    def get(self, w):
        self.calls[w] += 1
        if STATE['get_hook'] is not None:
            return STATE['get_hook'](self, w)
        gt = np.zeros((31, 4)); gt[:30, :2] = self.y[self.index[w]]
        return gt, np.ones(31, dtype=np.float32)


cl131.common.check_split = stub_check_split
cl131.scoring.H5Truth = StubH5Truth


def start_trace():
    sys.settrace(_global)


def save_trace(path, extra=None):
    sys.settrace(None)
    with open(path, 'x', encoding='utf-8') as f:
        json.dump({'lines': sorted(LINES), **(extra or {})}, f, indent=1, sort_keys=True)


def import_b():
    import cl298_b as B
    import cl298_core as X8
    orig_core, orig_ledger = X8.score_ext, B.ledger_pass

    def core_untraced(*a, **k):                      # the shared core is not driver code; keep the workers untraced
        sys.settrace(None)
        try:
            return orig_core(*a, **k)
        finally:
            sys.settrace(_global)

    def ledger_capture(L, sd, dev, wids):
        out = orig_ledger(L, sd, dev, wids)
        STATE['Y0'], STATE['wids'] = out[0], list(wids)
        return out
    X8.score_ext = core_untraced
    B.ledger_pass = ledger_capture
    try:
        import cl162.labels
        cl162.labels.open_label_table = _refuse
    except ImportError:
        pass
    return B


def log(m):
    print(m, file=sys.stderr, flush=True)


# ------------------------------------------------------------------------------------------------ steps
def phase1(a):
    start_trace()
    B = import_b()
    rc = B.main(['dry', '--config', a.config, '--out', a.out, '--seed', str(a.seed)])
    save_trace(a.trace, {'step': 'phase1', 'seed': a.seed, 'rc': rc})
    return rc


def refs(a):
    from cl244_run import sha256_file
    with open(a.config, encoding='utf-8') as f:
        base = json.load(f)
    os.makedirs(a.out)
    seeds = [int(s['system']) for s in base['seeds']]
    pf = {}
    for s, d in zip(seeds, a.phase1):
        with open(os.path.join(d, 'PARAMS_B_s%d.json' % s), encoding='utf-8') as f:
            pf[str(s)] = json.load(f)
    entry = os.path.join(a.out, 'STUB_ENTRY_not_an_access_log_entry.md')
    with open(entry, 'x', encoding='utf-8') as f:
        f.write('CL298 v2 stubbed real-mode rehearsal: stand-in for the access-entry copy (no truth is read).\n')
    for s in seeds:
        with open(os.path.join(a.out, 'stub_unlock_s%d.json' % s), 'x', encoding='utf-8') as f:
            json.dump({'purpose': 'scoring', 'stub': True}, f)
    variants = {}
    for v in ('pass', 'cmpfail', 'identfail'):
        vd = os.path.join(a.out, v)
        os.makedirs(vd)
        r = {'cl259_per_window': {}, 'cl290_per_window': {}}
        for src in ('cl259', 'cl290'):
            for s, d in zip(seeds, a.phase1):
                p = os.path.join(vd, '%s_PER_WINDOW_s%d.csv' % (src, s))
                shutil.copyfile(os.path.join(d, 'PER_WINDOW_B_s%d.csv' % s), p)
                if v == 'cmpfail' and src == 'cl259' and s == seeds[0]:
                    with open(p, newline='', encoding='utf-8') as f:
                        rows = list(csv.reader(f))
                    h = rows[0]
                    ia, it = h.index('act|N6|F0'), h.index('total|N6|F0')
                    k = next(j for j in range(1, len(rows)) if rows[j][ia] == '1')
                    rows[k][it] = repr(float(np.nextafter(float(rows[k][it]), np.inf)))
                    with open(p, 'w', newline='', encoding='utf-8') as f:
                        csv.writer(f, lineterminator='\n').writerows(rows)
                    variants['cmpfail_window'] = rows[k][0]
                if v == 'identfail' and src == 'cl290' and s == seeds[0]:
                    with open(p, newline='', encoding='utf-8') as f:
                        rows = list(csv.reader(f))
                    rows.append(list(rows[2]))
                    with open(p, 'w', newline='', encoding='utf-8') as f:
                        csv.writer(f, lineterminator='\n').writerows(rows)
                r['%s_per_window' % src][str(s)] = [p, sha256_file(p)]
            ps = os.path.join(vd, '%s_SUMMARY.json' % src)
            with open(ps, 'x', encoding='utf-8') as f:
                json.dump({'results': {'per_fold': pf}}, f, indent=1, sort_keys=True)
            r['%s_summary' % src] = [ps, sha256_file(ps)]
        cfg = dict(base, refs=r, access_entry_copy=entry, h5='/nonexistent/cl298_stub_h5_not_opened.h5',
                   seeds=[dict(sd, unlock=os.path.join(a.out, 'stub_unlock_s%d.json' % int(sd['system']))) for sd in base['seeds']])
        with open(os.path.join(a.out, 'config_stub_%s.json' % v), 'x', encoding='utf-8') as f:
            json.dump(cfg, f, indent=1, sort_keys=True)
    with open(os.path.join(a.out, 'REFS_INFO.json'), 'x', encoding='utf-8') as f:
        json.dump(variants, f, indent=1)
    return 0


def real(a):
    start_trace()
    B = import_b()
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    try:
        rc = B.main(['real', '--config', a.config, '--out', a.out])
    except Exception as e:                                    # recorded as a defect of the rehearsal
        rc = 'exception %s: %s' % (type(e).__name__, e)
    seeds = [str(s['system']) for s in cfg['seeds']]
    inst = [{'gets_total': sum(i.calls.values()), 'distinct_windows': len(i.calls),
             'max_gets_per_window': max(i.calls.values()) if i.calls else 0, 'file_closed': i.f.closed,
             'h5_path_passed': i.h5_path} for i in STATE['instances']]
    res = {'step': 'real', 'expect': a.expect, 'rc': rc, 'stub_instances': inst, 'gate_calls': STATE['gate_calls'],
           'out_files': sorted(os.listdir(a.out)) if os.path.isdir(a.out) else []}
    audits = {}
    for s in seeds:
        p = os.path.join(a.out, 'DEV_TRUTH_AUDIT_s%s.json' % s)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                audits[s] = json.load(f)
    res['audits'] = audits
    ok = []
    if a.expect == 'pass':
        ok.append(rc == 0)
        ok.append(len(inst) == 3 and all(i['gets_total'] == i['distinct_windows'] == 2915 and i['max_gets_per_window'] == 1
                                         and i['file_closed'] for i in inst))
        ok.append(len(STATE['gate_calls']) == 3 and len(audits) == 3)
        ok.append(all(x['stage'] == 'done' and x['construct_attempts'] == 1 and x['construct_success'] == 1 and
                      x['construct_failures'] == 0 and x['get_attempted'] == x['get_completed'] == 2915 and
                      x['failure'] is None and x['gate']['stub'] is True and x['entry_copy']['sha256'] for x in audits.values()))
        ok.append(all(os.path.exists(os.path.join(a.out, n % s)) for s in seeds for n in
                      ('DEV_TRUTH_STARTED_s%s.json', 'B_CHECK_s%s.json', 'PER_WINDOW_B_s%s.csv', 'PARAMS_B_s%s.json', 'B_REF_IDENTITY_s%s.json')))
        with open(os.path.join(a.out, 'B_VERDICT.json'), encoding='utf-8') as f:
            ver = json.load(f)
        ok.append(ver['passed'] is True and all(ver['seeds'][s]['passed'] for s in seeds))
        for s in seeds:
            with open(os.path.join(a.out, 'B_CHECK_s%s.json' % s), encoding='utf-8') as f:
                chk = json.load(f)
            ok.append(chk['passed'] is True and all(v['total']['array_equal'] and v['act']['array_equal'] for v in chk['pairs'].values()))
        # same per-window file as the dry rehearsal of the same seed (same code, same stand-in truth)
        same = {}
        for s, d in zip(seeds, a.phase1 or []):
            with open(os.path.join(d, 'PER_WINDOW_B_s%s.csv' % s), 'rb') as f1, open(os.path.join(a.out, 'PER_WINDOW_B_s%s.csv' % s), 'rb') as f2:
                same[s] = f1.read() == f2.read()
        res['per_window_identical_to_phase1'] = same
        ok.append(len(same) == 3 and all(same.values()))
    elif a.expect == 'cmpfail':
        with open(os.path.join(a.out, 'B_VERDICT.json'), encoding='utf-8') as f:
            ver = json.load(f)
        with open(os.path.join(a.out, 'B_CHECK_s%s.json' % seeds[0]), encoding='utf-8') as f:
            chk = json.load(f)
        with open(a.refs_info, encoding='utf-8') as f:
            planted = json.load(f)['cmpfail_window']
        n6 = chk['pairs']['N6']['total']
        ok += [rc == 4, ver['passed'] is False, chk['passed'] is False, n6['array_equal'] is False,
               n6.get('n_diff') == 1, n6.get('first_window') == planted, len(inst) == 1, len(audits) == 1,
               not os.path.exists(os.path.join(a.out, 'B_CHECK_s%s.json' % seeds[1]))]
        res['planted_window'] = planted
    elif a.expect == 'identfail':
        with open(os.path.join(a.out, 'B_REF_IDENTITY_s%s.json' % seeds[0]), encoding='utf-8') as f:
            ident = json.load(f)
        ok += [rc == 4, ident['passed'] is False, ident['CL290']['unique'] is False, ident['CL290']['rows'] == 2916,
               len(inst) == 0, len(STATE['gate_calls']) == 0, len(audits) == 0, STATE['Y0'] is None]
        res['identity'] = ident
    res['checks'] = [bool(x) for x in ok]
    res['passed'] = bool(ok) and all(ok)
    save_trace(a.trace, res)
    log('stub real %s: passed=%s rc=%s' % (a.expect, res['passed'], rc))
    return 0 if res['passed'] else 7


def unit(a):
    start_trace()
    B = import_b()
    os.makedirs(a.out)
    entry = os.path.join(a.out, 'STUB_ENTRY.md')
    with open(entry, 'w', encoding='utf-8') as f:
        f.write('stub entry\n')
    unlock = os.path.join(a.out, 'stub_unlock.json')
    with open(unlock, 'w', encoding='utf-8') as f:
        json.dump({'purpose': 'scoring', 'stub': True}, f)
    wids = ['wA', 'wB', 'wC']
    Y0 = np.arange(3 * 60, dtype=np.float64).reshape(3, 30, 2) / 7.0
    STATE['Y0'], STATE['wids'] = Y0, wids
    sd = {'system': 1, 'unlock': unlock}
    base_cfg = {'access_entry_copy': entry, 'h5': '/nonexistent/stub.h5', 'cache': '/nonexistent/cache'}

    def good(rd, w):
        gt = np.zeros((31, 4)); gt[:30, :2] = rd.y[rd.index[w]]
        return gt, np.ones(31, dtype=bool)

    def bad_at(kind):
        def hook(rd, w):
            gt, m = good(rd, w)
            if w != 'wB':
                return gt, m
            if kind == 'raise':
                raise KeyError('stub get failure')
            if kind == 'mask_short':
                return gt, m[:29]
            if kind == 'mask_false':
                m = m.copy(); m[5] = False
                return gt, m
            if kind == 'xy_nan':
                gt[3, 1] = np.nan
                return gt, m
            if kind == 'xy_one_col':
                return gt[:, :1], m
            if kind == 'gt_short':
                return gt[:20], m
            raise AssertionError(kind)
        return hook
    cases = {
        'entry_missing': dict(cfg=dict(base_cfg, access_entry_copy=os.path.join(a.out, 'no_such_entry.md')),
                              expect={'stage': 'entry_copy', 'gate': None, 'construct_attempts': 0, 'get_attempted': 0}),
        'marker_exists': dict(pre_marker=True, expect={'stage': 'gate', 'construct_attempts': 0, 'get_attempted': 0}),
        'construct_fails': dict(construct_raise=True, expect={'stage': 'construct', 'construct_attempts': 1, 'construct_success': 0,
                                                              'construct_failures': 1, 'get_attempted': 0}),
        'get_raises': dict(hook=bad_at('raise'), expect={'stage': 'get', 'get_attempted': 2, 'get_completed': 1, 'window': 'wB'}),
        'mask_short': dict(hook=bad_at('mask_short'), expect={'stage': 'validate', 'get_attempted': 2, 'get_completed': 2, 'window': 'wB'}),
        'mask_false': dict(hook=bad_at('mask_false'), expect={'stage': 'validate', 'get_attempted': 2, 'get_completed': 2, 'window': 'wB'}),
        'xy_nan': dict(hook=bad_at('xy_nan'), expect={'stage': 'validate', 'get_attempted': 2, 'get_completed': 2, 'window': 'wB'}),
        'xy_one_col': dict(hook=bad_at('xy_one_col'), expect={'stage': 'validate', 'get_attempted': 2, 'get_completed': 2, 'window': 'wB'}),
        'gt_short': dict(hook=bad_at('gt_short'), expect={'stage': 'validate', 'get_attempted': 2, 'get_completed': 2, 'window': 'wB'}),
        'success': dict(hook=None, expect={'stage': 'done', 'construct_attempts': 1, 'construct_success': 1, 'get_attempted': 3,
                                           'get_completed': 3}),
    }
    out = {}
    for name, c in cases.items():
        rd = os.path.join(a.out, name)
        os.makedirs(rd)
        if c.get('pre_marker'):
            open(os.path.join(rd, 'DEV_TRUTH_STARTED_s1.json'), 'w').close()
        STATE['instances'] = []; STATE['construct_raise'] = bool(c.get('construct_raise')); STATE['get_hook'] = c.get('hook')
        err = None
        try:
            E, audit = B.read_truth_audited(c.get('cfg', base_cfg), sd, wids, rd, Y0)
        except BaseException as e:
            err = type(e).__name__
        with open(os.path.join(rd, 'DEV_TRUTH_AUDIT_s1.json'), encoding='utf-8') as f:
            audit = json.load(f)
        ex = c['expect']
        checks = {}
        fail_stage = (audit['failure'] or {}).get('stage') if audit['failure'] else None
        for k, v in ex.items():
            if k == 'stage':
                checks[k] = (audit['stage'] == 'done' and audit['failure'] is None) if v == 'done' else (fail_stage == v)
            elif k == 'window':
                checks[k] = (audit['failure'] or {}).get('window_id') == v
            else:
                checks[k] = audit[k] == v
        checks['raised'] = (err is None) if name == 'success' else (err is not None)
        checks['reader_closed_if_built'] = all(i.f.closed for i in STATE['instances'])
        checks['marker_written_iff_gate_passed'] = os.path.exists(os.path.join(rd, 'DEV_TRUTH_STARTED_s1.json')) == (name not in ('entry_missing',))
        if name == 'success':
            checks['E_equals_Y0_minus_truth'] = bool(np.array_equal(E, Y0 - B.dry_truth(Y0)))
            checks['entry_copy_sha_recorded'] = bool(audit.get('entry_copy', {}).get('sha256'))
        out[name] = {'error': err, 'audit_stage': audit['stage'], 'failure': audit['failure'], 'checks': checks,
                     'passed': all(checks.values())}
    passed = all(v['passed'] for v in out.values())
    save_trace(a.trace, {'step': 'unit', 'cases': out, 'passed': passed})
    log('stub unit: passed=%s' % passed)
    return 0 if passed else 7


def cover(a):
    """Executable lines of cl298_b.py (all code objects) and the steps that executed each."""
    with open(B_PATH, encoding='utf-8') as f:
        src = f.read()
    lines = src.splitlines()
    code = compile(src, B_PATH, 'exec')
    exe = set()
    stack = [code]
    while stack:
        co = stack.pop()
        exe.update(l for _, _, l in co.co_lines() if l is not None)
        stack.extend(c for c in co.co_consts if isinstance(c, types.CodeType))
    by = {}
    for spec in a.trace:
        name, path = spec.split('=', 1)
        with open(path, encoding='utf-8') as f:
            by.setdefault(name.split(':')[0], set()).update(json.load(f)['lines'])
    rows = []
    for l in sorted(exe):
        rows.append({'line': l, 'steps': sorted(k for k, v in by.items() if l in v), 'text': lines[l - 1].strip()[:160]})
    with open(a.out, 'x', encoding='utf-8') as f:
        json.dump({'executable_lines': len(exe), 'rows': rows}, f, indent=1, ensure_ascii=False)
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('phase1'); p.add_argument('--config'); p.add_argument('--seed', type=int); p.add_argument('--out'); p.add_argument('--trace')
    p = sub.add_parser('refs'); p.add_argument('--config'); p.add_argument('--phase1', nargs=3); p.add_argument('--out')
    p = sub.add_parser('real'); p.add_argument('--config'); p.add_argument('--out'); p.add_argument('--trace')
    p.add_argument('--expect', choices=('pass', 'cmpfail', 'identfail')); p.add_argument('--phase1', nargs=3); p.add_argument('--refs-info')
    p = sub.add_parser('unit'); p.add_argument('--out'); p.add_argument('--trace')
    p = sub.add_parser('cover'); p.add_argument('--out'); p.add_argument('--trace', nargs='+')
    a = ap.parse_args()
    return {'phase1': phase1, 'refs': refs, 'real': real, 'unit': unit, 'cover': cover}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
