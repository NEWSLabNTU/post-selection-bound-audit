"""CL169 wrapper for cl155_posthoc.py (pattern of cl167_wrap.py).

cl155_posthoc.py (SHA checked below) is loaded unchanged.  Before its entry point main() is called, only the values it
holds as seed-2 input SHAs and reconciliation targets are replaced, and the m reading is set:
  1. REGISTERED['actions'], REGISTERED['windows'], REGISTERED['cl152_windows'] <- SHA-256 of the files given with
     --actions, --windows, --cl152-windows (scoring output and descriptive output of the seed being analysed);
  2. RECON['H']   <- SUMMARY.json aggregate H_w_mm total (scoring output; SUMMARY.json next to --windows unless
                     --summary names another file);
     RECON['pw']  <- T3_B4.csv row (table 3, item H, metric prob-weighted ADE, stratum all, day-equal mean) value;
     RECON['min'] <- the same row for minADE@6 (T3_B4.csv next to --cl152-windows unless --t3 names another file);
  3. m: --m-reading A keeps M_REF = 3.2495481599264366 unchanged (checked); --m-reading B sets
     M_REF = 0.01 * SUMMARY.json aggregate J_S0_mm total (the seed's own S0 Top-1 ADE day-equal mean).
All values come from files; none is typed in.  The random-number seeds and algorithms are not touched.

Truth: the per-action metrics come from the store written once by cl169_store.py (--store); cl169_store.install injects
a StoredTruth / ReplayES into the script's `SC` name.  Every stored action must be consumed exactly once.

After main() returns, the wrapper reads <out>/RUN_CHECKS.json and exits 3 if reconcile.ok is false, 4 if the replay
was incomplete.  All other arguments go to cl155_posthoc.main unchanged.

usage: python -B cl169_wrap155.py --script PATH --store PATH --m-reading {A,B} [--summary PATH] [--t3 PATH]
                                  [--wrap-log PATH] <cl155_posthoc arguments>
"""
import csv
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl169_store as ST                                   # noqa: E402

SCRIPT_SHA = '4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640'   # SHA256SUMS_CL155.txt
M_REF_SEED2 = 3.2495481599264366


def _opt(argv, name):
    for k, a in enumerate(argv):
        if a == name and k + 1 < len(argv):
            return argv[k + 1]
    return None


def _take(argv, name):
    for k, a in enumerate(argv):
        if a == name:
            v = argv[k + 1]
            del argv[k:k + 2]
            return v
    return None


def load_script(path, want):
    got = ST.sha256_file(path)
    if got != want:
        raise SystemExit('%s SHA %s != %s' % (path, got, want))
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    name = os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def t3_value(path, metric):
    with open(path, newline='', encoding='utf-8') as f:
        hit = [r for r in csv.DictReader(f) if r['table'] == '3' and r['item'] == 'H' and r['metric'] == metric
               and r['stratum'] == 'all' and r['stat'] == 'day-equal mean']
    if len(hit) != 1:
        raise SystemExit('%s: H / %s row not unique' % (path, metric))
    return float(hit[0]['value'])


def seed_values(argv, summary, t3, m_reading):
    windows, actions, c152 = _opt(argv, '--windows'), _opt(argv, '--actions'), _opt(argv, '--cl152-windows')
    summary = summary or os.path.join(os.path.dirname(os.path.abspath(windows)), 'SUMMARY.json')
    t3 = t3 or os.path.join(os.path.dirname(os.path.abspath(c152)), 'T3_B4.csv')
    agg = json.load(open(summary, encoding='utf-8'))['aggregate']
    v = {'registered': {'actions': ST.sha256_file(actions), 'windows': ST.sha256_file(windows),
                        'cl152_windows': ST.sha256_file(c152)},
         'recon': {'H': agg['H_w_mm']['total'], 'pw': t3_value(t3, 'prob-weighted ADE'), 'min': t3_value(t3, 'minADE@6')},
         'sources': {'actions': actions, 'windows': windows, 'cl152_windows': c152, 'summary': summary,
                     'summary_sha256': ST.sha256_file(summary), 't3': t3, 't3_sha256': ST.sha256_file(t3)}}
    if m_reading == 'A':
        v['m'] = M_REF_SEED2
    elif m_reading == 'B':
        v['m'] = 0.01 * agg['J_S0_mm']['total']
        v['m_source'] = {'S0_top1_day_equal_mean': agg['J_S0_mm']['total'], 'n_windows': agg['J_S0_mm']['n_windows'],
                         'n_days': agg['J_S0_mm']['n_days']}
    else:
        raise SystemExit('--m-reading must be A or B')
    v['m_reading'] = m_reading
    return v


def finish(out_dir, state, extra, wrap_log):
    rep = state.finish()
    rc = 0
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), encoding='utf-8') as f:
        rc_json = json.load(f)
    ok = bool(rc_json['reconcile']['ok'])
    if rep['problems']:
        rc = 4
    elif not ok:
        rc = 3
    res = dict(extra, replay=rep, reconcile_ok=ok, wrapper_rc=rc)
    print('[cl169_wrap] ' + json.dumps(res, sort_keys=True), file=sys.stderr)
    if wrap_log:
        with open(wrap_log, 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=1, sort_keys=True)
    return rc


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    script, store = _take(argv, '--script'), _take(argv, '--store')
    m_reading, summary, t3, wrap_log = _take(argv, '--m-reading'), _take(argv, '--summary'), _take(argv, '--t3'), \
        _take(argv, '--wrap-log')
    if not script or not store:
        raise SystemExit('--script and --store are required')
    P = load_script(script, SCRIPT_SHA)
    if P.M_REF != M_REF_SEED2:
        raise SystemExit('cl155_posthoc.M_REF is not the seed-2 value')
    v = seed_values(argv, summary, t3, m_reading)
    P.REGISTERED.update(v['registered'])
    P.RECON = dict(v['recon'])
    P.M_REF = v['m']
    state, hdr, store_sha = ST.install(P, store, _opt(argv, '--ledger'))
    v.update(store=store, store_sha256=store_sha, store_header=hdr, script=script, script_sha256=SCRIPT_SHA,
             wrapper_sha256=ST.sha256_file(os.path.abspath(__file__)), store_module_sha256=ST.sha256_file(ST.__file__))
    print('[cl169_wrap] ' + json.dumps(v, sort_keys=True), file=sys.stderr)
    r = P.main(argv)
    if r:
        return r
    return finish(_opt(argv, '--out'), state, {'seed_values': v}, wrap_log)


if __name__ == '__main__':
    sys.exit(main())
