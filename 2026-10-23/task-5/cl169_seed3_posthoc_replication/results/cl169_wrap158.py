"""CL169 wrapper for cl158_posthoc2.py (pattern of cl167_wrap.py).

cl158_posthoc2.py (SHA checked below) is loaded unchanged.  Its reconciliation targets are already read at run time
from the CL152-format and CL155-format result files it is given (read_targets); the only seed-2 values it holds are the
input SHAs.  Before main() is called:
  1. REGISTERED['actions'], ['cl152_windows'], ['cl152_bands'], ['cl152_t2'], ['cl155_t4'] <- SHA-256 of the files given
     with --actions, --cl152-windows, --cl152-bands, --cl152-t2, --cl155-t4 (seed being analysed: its scoring output,
     its CL152-format descriptive output and its own CL155 analysis-4 table);
  2. m: --m-reading A keeps M_REF = 3.2495481599264366 unchanged (checked); --m-reading B sets
     M_REF = 0.01 * SUMMARY.json aggregate J_S0_mm total (--summary: the seed's scoring SUMMARY.json).
     Tolerance (c) is computed by the script from the seed's own S0 means, as defined.
All values come from files; none is typed in.

Truth: the per-action metrics come from the store written once by cl169_store.py (--store), injected as in
cl169_wrap155.py.  After main() returns, exit 3 if reconcile.ok is false, 4 if the replay was incomplete.

usage: python -B cl169_wrap158.py --script PATH --store PATH --m-reading {A,B} [--summary PATH] [--wrap-log PATH]
                                  <cl158_posthoc2 arguments>
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl169_store as ST                                   # noqa: E402
from cl169_wrap155 import _opt, _take, load_script, finish, M_REF_SEED2   # noqa: E402

SCRIPT_SHA = '596cd7dff958da4f83b49276ec65457ef224d81f4df35d40d7849fc6f0388f7e'   # SHA256SUMS_CL158.txt
FILE_ARGS = (('actions', '--actions'), ('cl152_windows', '--cl152-windows'), ('cl152_bands', '--cl152-bands'),
             ('cl152_t2', '--cl152-t2'), ('cl155_t4', '--cl155-t4'))


def seed_values(argv, summary, m_reading):
    v = {'registered': {k: ST.sha256_file(_opt(argv, flag)) for k, flag in FILE_ARGS},
         'sources': {k: _opt(argv, flag) for k, flag in FILE_ARGS}}
    if m_reading == 'A':
        v['m'] = M_REF_SEED2
    elif m_reading == 'B':
        if not summary:
            raise SystemExit('--m-reading B needs --summary')
        agg = json.load(open(summary, encoding='utf-8'))['aggregate']
        v['m'] = 0.01 * agg['J_S0_mm']['total']
        v['m_source'] = {'summary': summary, 'summary_sha256': ST.sha256_file(summary),
                         'S0_top1_day_equal_mean': agg['J_S0_mm']['total'], 'n_windows': agg['J_S0_mm']['n_windows'],
                         'n_days': agg['J_S0_mm']['n_days']}
    else:
        raise SystemExit('--m-reading must be A or B')
    v['m_reading'] = m_reading
    return v


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    script, store = _take(argv, '--script'), _take(argv, '--store')
    m_reading, summary, wrap_log = _take(argv, '--m-reading'), _take(argv, '--summary'), _take(argv, '--wrap-log')
    if not script or not store:
        raise SystemExit('--script and --store are required')
    P = load_script(script, SCRIPT_SHA)
    if P.M_REF != M_REF_SEED2:
        raise SystemExit('cl158_posthoc2.M_REF is not the seed-2 value')
    v = seed_values(argv, summary, m_reading)
    P.REGISTERED.update(v['registered'])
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
