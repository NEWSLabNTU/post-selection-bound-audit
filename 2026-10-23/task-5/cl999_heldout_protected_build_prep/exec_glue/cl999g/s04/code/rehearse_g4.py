"""CL999G supplement 04: rehearsals A, A', B1-B6 and C of the label-join entry on stand-ins (synthetic labels).

usage: python -I -B rehearse_g4.py CODE_G4 ROOT PYTHON
Each case runs join_entry.py as its own process under strace (opens of the stand-in H5 files are counted), with
its own private root ROOT/priv/<case>.  Cases B3b, B4 and Cp run through wrapper_g4.py, which patches one function
and then calls join_entry.main.  Prints case names, PASS/FAIL, exit codes and counts only.
exit: 0 when every case passes.
v02 supersedes v01 64e4f6cc (run at #6526): the wrapper command kept the join_entry path as its first argument
(cmd[3:] instead of cmd[4:]), so B3b, B4 and Cp got a shifted argument list; the layout is now checked before each
case starts, and every case runs with ROOT as its working directory.
v03 supersedes v02 f556bce0 (run at #6531/#6538): the eleven process cases run four at a time, longest first (one
full case takes about 33 minutes on 241), before the checks; the checks are unchanged.
"""

import json
import re
import subprocess
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODE, ROOT, PY = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
ST = json.loads((ROOT / 'standins.json').read_bytes())
RESULTS = []
H5S = (str(ROOT / 'heldout.h5'), str(ROOT / 'heldout_b2.h5'))
REGISTERED = ('coverage', 'contrasts_theta', 'o3_pairs', 'o11_totals', 'theta_descriptors', 'policy', 'action_rates',
              'matching_rates', 'o3_selection', 'o16', 'm2_diagnostics', 'difficulty', 'speed', 'o10', 'b1_adjusted',
              'b1_cells', 'b2_auc', 'b3_marginal', 'o18_marginal', 'o18_joint', 'q9', 'displacement_v11')


def _run_case(case, wrapper=None):
    cfg = ST['configs'][case]
    priv = ROOT / 'priv' / case
    trace = ROOT / 'priv' / ('%s.trace' % case)
    cmd = [PY, '-I', '-B', str(CODE / 'join_entry.py'), cfg['path'], cfg['sha256'], str(priv)]
    if wrapper:
        cmd = [PY, '-I', '-B', str(CODE / 'wrapper_g4.py'), wrapper] + cmd[4:]
    if not (priv.is_absolute() and str(priv).startswith(str(ROOT) + '/') and cmd[-1] == str(priv)
            and cmd[-2] == cfg['sha256'] and cmd[-3] == cfg['path']):
        raise SystemExit('rehearsal argument layout wrong for %s; nothing started' % case)
    full = ['strace', '-f', '-qq', '-e', 'trace=open,openat', '-o', str(trace)] + cmd
    p = subprocess.run(full, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    opens = {h: 0 for h in H5S}
    for line in trace.read_text(errors='replace').splitlines():
        for h in H5S:
            if '"%s"' % h in line and 'ENOENT' not in line:
                opens[h] += 1
    return {'exit': p.returncode, 'stdout': len(p.stdout), 'stderr': len(p.stderr), 'priv': priv,
            'h5_opens': sum(opens.values()), 'log': ROOT / 'log' / ('HO7B_LABEL_ACCESS_LOG_%s.md' % case)}


# v03: the eleven process cases are independent (own config, private root, access record, trace), so they are started
# together and the case checks below read their results; each check is unchanged.
PROCESS_CASES = (('A', None), ('Ap', None), ('B2', None), ('B4', 'supp_b_raises'), ('Cp', 'partial_write'),
                 ('B3b', 'read_one_short'), ('B1', None), ('B1c', None), ('B3a', None), ('B6m', None), ('B6x', None))
WORKERS = 4                         # 241 has 24 cores and a load of 14-17 from other users (#6552): at most 4 at once
with ThreadPoolExecutor(max_workers=WORKERS) as pool:
    _futures = {c: pool.submit(_run_case, c, w) for c, w in PROCESS_CASES}
    PREFETCH = {c: f.result() for c, f in _futures.items()}
print('PROCESS CASES DONE', ' '.join('%s:%d' % (c, PREFETCH[c]['exit']) for c, _ in PROCESS_CASES), flush=True)


def run_case(case, wrapper=None):
    need_wrapper = dict(PROCESS_CASES)[case]
    if need_wrapper != wrapper:
        raise SystemExit('case %s was started with wrapper %s, check asks %s' % (case, need_wrapper, wrapper))
    return PREFETCH[case]


def public(r):
    return json.loads((r['priv'] / 'PUBLIC.json').read_bytes())


def failure(r):
    p = r['priv'] / 'failure.json'
    return json.loads(p.read_bytes())['reason'] if p.exists() else None


def log_lines(r):
    return r['log'].read_text(encoding='utf-8').splitlines() if r['log'].exists() else []


def case(name):
    def wrap(fn):
        try:
            detail = fn()
            RESULTS.append((name, True))
            print('CASE %-26s PASS %s' % (name, detail or ''))
        except Exception as exc:                                          # noqa: BLE001
            RESULTS.append((name, False))
            print('CASE %-26s FAIL %s: %s' % (name, type(exc).__name__, str(exc)[:300]))
            traceback.print_exc(file=sys.stdout)
        return fn
    return wrap


def check(cond, why):
    if not cond:
        raise AssertionError(why)


def refused(r, contains):
    check(r['exit'] == 2, 'exit %s, expected 2' % r['exit'])
    check(contains in (failure(r) or ''), 'refusal reason: %s' % failure(r))
    check(r['h5_opens'] == 0, 'stand-in H5 opened %d times' % r['h5_opens'])
    check(not r['log'].exists(), 'access record written')
    check(not (r['priv'] / 'registered').exists(), 'registered outputs written')
    check(r['stdout'] == 0 and r['stderr'] == 0, 'process streams not empty')
    return 'exit 2, H5 opens 0, no access record, no outputs; reason "%s"' % failure(r)[:60]


RUNS = {}


def events(r):
    return [json.loads(l)['step'] for l in (r['priv'] / 'events.jsonl').read_text().splitlines()]


def na_outputs(r):
    out = []
    for name in REGISTERED:
        v = json.loads((r['priv'] / 'registered' / ('%s.json' % name)).read_bytes())
        if isinstance(v, dict) and v.get('status') == 'NA':
            out.append('%s (%s @ %s)' % (name, v.get('reason'), v.get('at')))
    return out


@case('A1_full_chain')
def _():
    r = RUNS['A'] = run_case('A')
    check(r['exit'] == 0, 'exit %s: %s' % (r['exit'], failure(r)))
    p = public(r)
    check(sorted(p) == ['a1_seal_manifest_sha256', 'registered_manifest_sha256', 'supplementary_skipped',
                        'windows_read'], 'PUBLIC fields %s' % sorted(p))
    check(p['windows_read'] == ST['windows'] and p['supplementary_skipped'] == 0, 'PUBLIC values %s' % p)
    check(p['a1_seal_manifest_sha256'] == ST['expected']['A']['seal_manifest_sha256'], 'a1 digest in PUBLIC')
    lines = log_lines(r)
    check(len(lines) == 3 and '前半' in lines[1] and '读取窗数 %d | 退出码 0' % ST['windows'] in lines[2], 'access record')
    check(r['stdout'] == 0 and r['stderr'] == 0, 'streams')
    check((r['priv'] / 'stdout.txt').stat().st_size == 0, 'private stdout not empty')
    return 'exit 0, windows %d, skipped 0, access record 2 lines, H5 opens %d' % (p['windows_read'], r['h5_opens'])


@case('A3_every_output_present')
def _():
    r = RUNS['A']
    names = sorted(json.loads((r['priv'] / 'registered_manifest.json').read_bytes()))
    check(names == sorted('registered/%s.json' % n for n in REGISTERED), 'registered files %s' % names)
    na = na_outputs(r)
    check(not na, 'NA outputs: %s' % na)
    supp = {k: json.loads((r['priv'] / 'supplementary' / ('%s.json' % k)).read_bytes()) for k in 'abc'}
    check(all(not v.get('skipped') for v in supp.values()), 'supplementary skipped: %s' %
          {k: v for k, v in supp.items() if v.get('skipped')})
    return '%d registered outputs, none NA; supplementary a, b, c present' % len(names)


@case('A4_seal_before_supplementary')
def _():
    ev = events(RUNS['A'])
    i, j = ev.index('registered_sealed'), ev.index('supplementary_start')
    k = ev.index('labels_read')
    check(ev.index('identity_written') < ev.index('a1_seal_checked') < ev.index('v0L_seal_checked') <
          ev.index('prelabel_done') < ev.index('reader_checked') < k < i < j, 'event order %s' % ev)
    return 'identity < a1 seal < v0/L seal < pre-label < reader < labels < registered seal < supplementary'


@case('Ap_derived_exposure')
def _():
    r = RUNS['Ap'] = run_case('Ap')
    check(r['exit'] == 0, 'exit %s: %s' % (r['exit'], failure(r)))
    na = na_outputs(r)
    check(not na, 'NA outputs: %s' % na)
    q9 = json.loads((r['priv'] / 'registered' / 'q9.json').read_bytes())
    check(q9['tight']['hits'] > 0 and q9['wide']['hits'] >= q9['tight']['hits'], 'q9 hits')
    check(isinstance(q9['tight']['undetermined'], int), 'q9 undetermined')
    return 'exit 0; Q9 tight hits %d, wide hits %d' % (q9['tight']['hits'], q9['wide']['hits'])


@case('B1_manifest_one_bit')
def _():
    r = RUNS['B1'] = run_case('B1')
    return refused(r, 'a1 seal manifest digest')


@case('B1c_public_one_bit')
def _():
    return refused(run_case('B1c'), 'PUBLIC.json')


@case('B2_mask_one_frame_short')
def _():
    r = RUNS['B2'] = run_case('B2')
    check(r['exit'] == 0, 'exit %s: %s' % (r['exit'], failure(r)))
    rec = json.loads((r['priv'] / 'mask_reconciliation.json').read_bytes())
    check(rec['mismatch'] == 1 and rec['windows'] == ST['windows'], 'mismatch %s' % rec['mismatch'])
    cov = json.loads((r['priv'] / 'registered' / 'coverage.json').read_bytes())
    check(cov['eligible'] == ST['windows'] and cov['mask_mismatch_windows'] == 1, 'population changed')
    ct = json.loads((r['priv'] / 'registered' / 'contrasts_theta.json').read_bytes())
    stat = {s: ct['tables']['N6-C-med'][s]['status'] for s in ct['tables']['N6-C-med']}
    check(all(v == 'integrity_error' for v in stat.values()), 'N6-C-med status %s' % stat)
    na = na_outputs(r)
    return 'exit 0; mismatch 1, population %d kept; N6-C-med all integrity_error; NA outputs %d: %s' % (
        cov['eligible'], len(na), '; '.join(x.split(' (')[0] for x in na))


@case('B3a_coverage_count_plus_one')
def _():
    return refused(run_case('B3a'), 'sealed coverage')


@case('B3b_read_one_short')
def _():
    r = run_case('B3b', wrapper='read_one_short')
    check(r['exit'] == 3, 'exit %s' % r['exit'])
    lines = log_lines(r)
    check(len(lines) == 3 and '读取窗数 %d | 退出码 3' % (ST['windows'] - 1) in lines[2], 'access record %s' % lines[2:])
    check(public(r)['windows_read'] == ST['windows'] - 1 and public(r)['registered_manifest_sha256'] is None, 'PUBLIC')
    check(not (r['priv'] / 'registered').exists(), 'registered written')
    return 'exit 3; access record second half: %d windows, exit 3; no registered outputs' % (ST['windows'] - 1)


@case('B4_supplementary_item_raises')
def _():
    r = run_case('B4', wrapper='supp_b_raises')
    check(r['exit'] == 0, 'exit %s: %s' % (r['exit'], failure(r)))
    p = public(r)
    check(p['supplementary_skipped'] == 1, 'skipped %s' % p['supplementary_skipped'])
    b = json.loads((r['priv'] / 'supplementary' / 'b.json').read_bytes())
    a = json.loads((r['priv'] / 'supplementary' / 'a.json').read_bytes())
    check(b.get('skipped') and not a.get('skipped'), 'only (b) skipped')
    check(p['registered_manifest_sha256'] == public(RUNS['A'])['registered_manifest_sha256'],
          'registered manifest differs from A')
    for rel in json.loads((r['priv'] / 'registered_manifest.json').read_bytes()):
        check((r['priv'] / rel).read_bytes() == (RUNS['A']['priv'] / rel).read_bytes(), 'registered bytes differ: ' + rel)
    return 'exit 0; only (b) skipped (%s at %s); registered files byte-identical to A' % (b['class'], b['at'])


@case('B5_supplementary_before_seal')
def _():
    sys.path.insert(0, str(CODE))
    import join_entry as JE
    priv = JE.Private(ROOT / 'priv' / 'B5')
    out = []
    for receipt in (None, JE.SealReceipt()):
        try:
            JE.run_supplementary(priv, receipt, None, None)
            raise AssertionError('not refused')
        except JE.Refused as exc:
            out.append(str(exc)[:50])
    check(not (ROOT / 'priv' / 'B5' / 'supplementary').exists(), 'supplementary written')
    return 'refused twice (no receipt; forged receipt): %s' % out[0]


@case('B6_v0L_missing_window')
def _():
    return refused(run_case('B6m'), 'v0/L keys differ')


@case('B6_v0L_extra_window')
def _():
    return refused(run_case('B6x'), 'v0/L keys differ')


@case('C_leakage_bytes')
def _():
    cp = run_case('Cp', wrapper='partial_write')
    check(cp['exit'] == 3 and (cp['priv'] / 'registered').exists(), 'partial write case exit %s' % cp['exit'])
    runs = {'success': RUNS['A'], 'controlled_failure': RUNS['B1'], 'partial_write': cp}
    banned = [str(ROOT), '/home/']
    sys.path.insert(0, str(CODE))
    import join_labels as jl
    common = jl.read_package(Path(json.loads(Path(ST['configs']['A']['path']).read_bytes())['a1_root']) / 'common.npz')
    names = list(common['keys']) + sorted(set(common['recording'])) + sorted(set(common['day']))
    report = {}
    for label, r in runs.items():
        check(r['stdout'] == 0 and r['stderr'] == 0, '%s streams' % label)
        for f in ('stdout.txt', 'stderr.txt'):
            check((r['priv'] / f).stat().st_size == 0 or label != 'success', '%s private %s' % (label, f))
        pub = (r['priv'] / 'PUBLIC.json').read_text()
        logs = r['log'].read_text(encoding='utf-8') if r['log'].exists() else ''
        for text in (pub, logs):
            check(not any(b in text for b in banned), '%s: path in public bytes' % label)
            check(not any(k in text for k in names), '%s: window key, recording or day name in public bytes' % label)
        report[label] = sorted(json.loads(pub))
        norm = re.sub(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} [+-]\d{4}', 'T', logs)
        norm = re.sub(r'[0-9a-f]{64}', 'H', norm)
        norm = re.sub(r'\d+', 'N', norm)
        report[label + '_log_shape'] = norm
    check(report['success'] == report['controlled_failure'] == report['partial_write'], 'PUBLIC key sets differ')
    check(report['success_log_shape'] == report['partial_write_log_shape'], 'access record shapes differ')
    check(report['controlled_failure_log_shape'] == '', 'refused case wrote an access record')
    return ('streams 0 bytes in all three; PUBLIC keys identical; no key/recording/day name or path in public bytes; '
            'access record shape identical between success and partial write')


print('SUMMARY %d/%d PASS' % (sum(ok for _, ok in RESULTS), len(RESULTS)))
sys.exit(0 if all(ok for _, ok in RESULTS) else 1)
