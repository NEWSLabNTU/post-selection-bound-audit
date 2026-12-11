"""CL298 v2, supplement to the stubbed real-mode rehearsal: the guard branches of cl298_b.py that the pass / cmpfail /
identfail / unit steps did not reach.  Not part of the deploy package; it imports the packaged harness tests/stub_real_b.py,
which installs the same guards (h5py.File refuses, label loaders refuse, check_split and H5Truth replaced by stubs) before
cl298_b is imported.  No truth is read: every case below stops before the per-seed loop, or calls a pure function.

  python stub_guards_b.py --v2 V --stub-config C --out D --trace T

Cases (each a fresh out dir under D):
  real-only   seed_order        config seeds in reverse order                 -> RuntimeError('seed order')            line 317
              summary_sha       cl259_summary SHA wrong                         -> RuntimeError('cl259_summary SHA')     line 327
              per_window_sha    cl290_per_window 20261008 SHA wrong             -> RuntimeError(... SHA)                 line 331
  shared      files_sha         cache_v2_HEADER.json SHA wrong                  -> RuntimeError(... SHA ... != ...)      line 56
              bound_sha         bound_code_sha256[cl298_core.py] wrong          -> RuntimeError('bound code ...')        line 59
              tools_sha         tools_sha256 wrong                              -> RuntimeError('tools_sha256')          line 295
              out_exists        out dir exists before the run                   -> SystemExit                            line 288
              resource_stop     load_dev_only replaced by a ResourceStop raiser -> main returns 5                        lines 461-463
              chosen_folds      cmp_chosen with a fold list missing fold 4      -> passed False                          lines 229-230
"""
import argparse
import copy
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--v2', required=True)
    ap.add_argument('--stub-config', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--trace', required=True)
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.v2, 'tests'))
    import stub_real_b as H                                   # installs the guards and the stubs on import
    H.start_trace()
    B = H.import_b()
    import cl290_run as R290
    import cl298_core as X8
    with open(a.stub_config, encoding='utf-8') as f:
        base = json.load(f)
    os.makedirs(a.out)
    Z = '0' * 64

    def mk(name, edit):
        c = copy.deepcopy(base)
        edit(c)
        p = os.path.join(a.out, 'config_%s.json' % name)
        with open(p, 'x', encoding='utf-8') as f:
            json.dump(c, f, indent=1, sort_keys=True)
        return p

    def e_seed_order(c):
        c['seeds'] = list(reversed(c['seeds']))

    def e_summary(c):
        c['refs']['cl259_summary'][1] = Z

    def e_per_window(c):
        c['refs']['cl290_per_window']['20261008'][1] = Z

    def e_files(c):
        c['files']['cache_v2_HEADER.json'][1] = Z

    def e_bound(c):
        c['bound_code_sha256']['cl298_core.py'] = Z

    def e_tools(c):
        c['tools_sha256'] = Z

    cases = [('seed_order', e_seed_order, 'RuntimeError', 'seed order', 317),
             ('summary_sha', e_summary, 'RuntimeError', 'cl259_summary SHA', 327),
             ('per_window_sha', e_per_window, 'RuntimeError', 'cl290_per_window 20261008 SHA', 331),
             ('files_sha', e_files, 'RuntimeError', 'cache_v2_HEADER.json SHA', 56),
             ('bound_sha', e_bound, 'RuntimeError', 'bound code cl298_core.py differs', 59),
             ('tools_sha', e_tools, 'RuntimeError', 'tools_sha256', 295)]
    res = {}
    for name, edit, etype, emsg, line in cases:
        before = set(H.LINES)
        H.LINES.clear()
        cfgp = mk(name, edit)
        err = None
        try:
            rc = B.main(['real', '--config', cfgp, '--out', os.path.join(a.out, 'run_' + name)])
        except BaseException as e:                              # noqa: B902
            rc, err = None, [type(e).__name__, str(e)]
        hit = set(H.LINES)
        H.LINES.update(before)
        res[name] = {'rc': rc, 'error': err, 'target_line': line, 'target_line_hit': line in hit,
                     'passed': err is not None and err[0] == etype and emsg in err[1] and line in hit}
    # out dir exists (line 288)
    before = set(H.LINES); H.LINES.clear()
    od = os.path.join(a.out, 'run_out_exists')
    os.makedirs(od)
    try:
        rc, err = B.main(['real', '--config', mk('out_exists', lambda c: None), '--out', od]), None
    except BaseException as e:                                  # noqa: B902
        rc, err = None, [type(e).__name__, str(e)]
    hit = set(H.LINES); H.LINES.update(before)
    res['out_exists'] = {'rc': rc, 'error': err, 'target_line': 288, 'target_line_hit': 288 in hit,
                         'passed': err is not None and err[0] == 'SystemExit' and 288 in hit and os.listdir(od) == []}
    # ResourceStop handler in main (lines 461-463)
    before = set(H.LINES); H.LINES.clear()
    orig = R290.load_dev_only

    def raise_rs(cfg):
        raise X8.ResourceStop('stub: resource stop raised in place of load_dev_only')
    R290.load_dev_only = raise_rs
    try:
        rc, err = B.main(['real', '--config', mk('resource_stop', lambda c: None), '--out', os.path.join(a.out, 'run_resource_stop')]), None
    except BaseException as e:                                  # noqa: B902
        rc, err = None, [type(e).__name__, str(e)]
    finally:
        R290.load_dev_only = orig
    hit = set(H.LINES); H.LINES.update(before)
    res['resource_stop'] = {'rc': rc, 'error': err, 'target_lines': [461, 462, 463],
                            'target_lines_hit': all(x in hit for x in (461, 462, 463)),
                            'passed': rc == 5 and err is None and all(x in hit for x in (461, 462, 463))}
    # cmp_chosen with malformed fold lists (lines 229-230)
    before = set(H.LINES); H.LINES.clear()
    good = [{'outer_fold': f, 'chosen': {'lam': 1.0}} for f in range(5)]
    r1 = B.cmp_chosen(good[:4], good)
    r2 = B.cmp_chosen(good, good[:4] + [dict(good[3])])
    r3 = B.cmp_chosen(good, good)
    hit = set(H.LINES); H.LINES.update(before)
    res['chosen_folds'] = {'missing_new': r1, 'duplicate_ref': r2, 'control': r3, 'target_lines_hit': 229 in hit and 230 in hit,
                           'passed': r1['passed'] is False and r1['folds_new_ok'] is False and r2['passed'] is False and
                           r2['folds_ref_ok'] is False and r3['passed'] is True and 229 in hit and 230 in hit}
    st = H.STATE
    out = {'step': 'guards', 'cases': res, 'gate_calls': st['gate_calls'], 'stub_instances': len(st['instances']),
           'Y0_captured': st['Y0'] is not None}
    out['passed'] = all(v['passed'] for v in res.values()) and not st['gate_calls'] and not st['instances'] and st['Y0'] is None
    H.save_trace(a.trace, out)
    print('stub guards: passed=%s' % out['passed'], file=sys.stderr, flush=True)
    for k, v in res.items():
        print('  %-15s passed=%s rc=%s error=%s' % (k, v['passed'], v.get('rc'), v.get('error')), file=sys.stderr, flush=True)
    return 0 if out['passed'] else 7


if __name__ == '__main__':
    sys.exit(main())
