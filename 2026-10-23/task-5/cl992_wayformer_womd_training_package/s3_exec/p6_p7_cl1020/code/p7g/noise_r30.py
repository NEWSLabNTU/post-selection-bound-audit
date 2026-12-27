"""Zero gates and positive sets of noise_wf.py, with the R gate on the registered first 30 steps (CL1020-32 section 2).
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
    ('action_ledger.py', '90f5b758a1d3ceb72b8edd3a730ac7af7392d4b7821d041b49afaec512f31caf'),
    ('cl286_noise_controls_execution/stageB/code/cl286_forward.py', '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'),
    ('cl807_wayformer_noise_production/code/cl807_artifacts.py', 'c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e'),
    ('cl807_wayformer_noise_production/code/cl807_forward.py', '2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d'),
    ('cl807_wayformer_noise_production/code/cl807_frozen.py', '8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca'),
    ('cl807_wayformer_noise_production/code/cl807_gates.py', '0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4'),
    ('cl807_wayformer_noise_production/code/cl807_gpu.py', '95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1'),
    ('cl807_wayformer_noise_production/code/cl807_reference.py', 'e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368'),
    ('noise_wf.py', '65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01'),
    ('ref_xy30.py', 'e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393'),
    ('waiter.py', '4866b199a7a3a201ffbad9a87eb7fa0847ea7c3acf52d46974eff59986a9e101'),
    ('wfledger/__init__.py', '1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782'),
    ('wfledger/adapter.py', '21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a'),
    ('wfledger/history.py', '14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f'),
    ('wfledger/ledger.py', '8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a'),
    ('wfledger/storage.py', '3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65'),
]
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
