"""code/p7f -> code/p7g: R gates on the registered first 30 steps (CL1020-32 section 2).  Two files change, one is new."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
B = D / 'code/p7g'


def edit(name, pairs):
    t = (B / name).read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    (B / name).write_bytes(t.encode('utf-8'))


edit('waiter.py', [("'zero_gates': 'noise_wf.py', 'positive': 'noise_wf.py'}", "'zero_gates': 'noise_r30.py', 'positive': 'noise_r30.py'}")])
edit('action_ledger.py', [
 ("the module's R gate (CL1020-31 section 4.3) on xy of all six modes and all 60 stored steps, plus Top-1.  Above 1e-4 m a\nwindow is investigated and reported; above 1e-3 m, or with any Top-1 change, the ledger is not sealed (FAILED.json).\n",
  "the module's R gate (CL1020-31 section 4.3) on xy of all six modes over the first 30 steps, as registered (CL1020-32\nsection 2), plus Top-1.  Above 1e-4 m a window is investigated and reported; above 1e-3 m, or with any Top-1 change, the\nledger is not sealed (FAILED.json).  The largest difference over all 60 stored steps is reported and decides nothing.\n"),
 ("R_LIMIT, R_INVESTIGATE, MOST = 1e-3, 1e-4, 64", "R_LIMIT, R_INVESTIGATE, MOST, STEPS = 1e-3, 1e-4, 64, 30"),
 ("            sweep.append(dict(size=size, max_abs_xy_m=float(np.abs(t[..., :2].astype(np.float64) - stored[0][..., :2]).max()),\n",
  "            gap = np.abs(t[..., :2].astype(np.float64) - stored[0][..., :2])\n"
  "            sweep.append(dict(size=size, max_abs_xy30_m=float(gap[:, :, :STEPS].max()), max_abs_xy_m=float(gap.max()),\n"),
 ("    large, changed = {}, []\n", "    large, late, changed = {}, 0, []\n"),
 ("max(s0['max_abs_xy30_m'], float(gap[:, :30].max()))", "max(s0['max_abs_xy30_m'], float(gap[:, :STEPS].max()))"),
 ("        if gap.max() > R_INVESTIGATE:\n            large[i] = float(gap.max())\n",
  "        if gap[:, :STEPS].max() > R_INVESTIGATE:\n            large[i] = float(gap[:, :STEPS].max())\n        late += bool(gap.max() > R_INVESTIGATE)\n"),
 ("s0['max_abs_xy_m'] <= R_LIMIT", "s0['max_abs_xy30_m'] <= R_LIMIT"),
 ("compared='xy of all six modes, all 60 stored steps, of every S0 row in the ledger; Top-1; probabilities reported',\n",
  "compared='xy of all six modes, first 30 steps, of every S0 row in the ledger; Top-1; probabilities and all 60 steps reported',\n"),
 ("windows_above_investigate=len(large),\n", "windows_above_investigate=len(large), windows_above_investigate_on_60_steps=late,\n"),
 ("dict(max_abs_xy_m=large.get(i)", "dict(max_abs_xy30_m=large.get(i)"),
 ("'R gate: max xy difference %.3e m, Top-1 changes %d; the ledger is not sealed' % (s0['max_abs_xy_m'], len(changed))",
  "'R gate: max xy difference %.3e m over the first 30 steps, Top-1 changes %d; the ledger is not sealed' % (s0['max_abs_xy30_m'], len(changed))"),
])
man = dict(reversed(l.split('  ')) for l in (D / 'release_p7f/CODE_MANIFEST.sha256').read_text().splitlines())
table = ''.join("    ('%s', '%s'),\n" % x for x in man.items())
(B / 'noise_r30.py').open('xb').write(('''"""Zero gates and positive sets of noise_wf.py, with the R gate on the registered first 30 steps (CL1020-32 section 2).
usage: noise_r30.py PARAMS_JSON PARAMS_SHA256        segments zero_gates and positive

noise_wf.py and every CL807 and CL286 file are the bytes the input gates ran with.  Added around them:
  R     r_deltas, which CL807's r_window and r_investigation both call, hands them the first 30 steps.  Limits, Top-1 and
        the investigation stay CL807's.  The largest difference over all 60 steps is kept aside and reported.
  code  the sealed input gates were made by the 16-file folder listed in GATED.  Their receipt must carry that folder's
        digest, and every file of it that the input gates can load must be unchanged here.  action_ledger.py and waiter.py
        may differ: noise_wf.py does not import them.  The new results are bound to this whole folder.
"""
import sys

import numpy as np

import noise_wf as N
import ref_xy30 as R

STEPS = 30
GATED = [
''' + table + ''']
NOT_LOADED = {'action_ledger.py', 'waiter.py'}


def gate_code():
    for name, want in GATED:
        R.need(name in NOT_LOADED or R.sha_file(N.HERE / name) == want, 'a file the input gates ran with has changed: ' + name)
    return N.digest(N.canonical([list(x) for x in GATED]))


own_code, plain_bound, plain_zero = N.code_sha, N.bound, N.zero_gates
plain_deltas, plain_window, plain_look = (N.G[k] for k in ('r_deltas', 'r_window', 'r_investigation'))
R.need((N.G['R_LIMIT'], N.G['R_INVESTIGATE']) == (1e-3, 1e-4), 'CL807 limits differ')
seen = dict(gate=True, window=0., set=0.)


def r_deltas(prediction, formal):
    d, dp, wrong = plain_deltas(prediction, formal)
    R.need(d.ndim == 4 and d.shape[1:] == (6, 60, 2), 'R arrays have another shape')
    if seen['gate']:                                    # the investigation's own forwards are not the gate's rows
        seen['window'] = max(seen['window'], float(d.max()))
    return d[:, :, :STEPS], dp, wrong


def r_investigation(*args):
    seen['gate'] = False
    try:
        return plain_look(*args)
    finally:
        seen['gate'] = True


def r_window(*args):
    seen['window'] = 0.
    try:
        got = plain_window(*args)
    except ValueError as error:
        raise ValueError('%s; first 30 steps; largest over all 60 steps %.3e m' % (error, seen['window']))
    seen['set'] = max(seen['set'], seen['window'])
    return dict(got, max_abs_xy60_m=seen['window'])


def bound(p):
    """noise_wf.bound: the input gates' receipt against the folder they ran in, everything new against this folder."""
    N.code_sha = gate_code
    try:
        rows, ledger, gate, model, binding, windows_sha = plain_bound(p)
    finally:
        N.code_sha = own_code
    return rows, ledger, gate, model, dict(binding, code_sha256=own_code()), windows_sha


def zero_gates(p, out):
    info = plain_zero(p, out)
    info['R'].update(steps_judged=STEPS, max_abs_xy60_m=seen['set'])
    return info


def refused(p, out):
    raise ValueError('the input gates run from noise_wf.py')


N.G.update(r_deltas=r_deltas, r_window=r_window, r_investigation=r_investigation)
N.bound, N.zero_gates, N.input_gates = bound, zero_gates, refused

if __name__ == '__main__':
    N.main()
''').encode())
