"""Production entry of the WOMD single-read reader.

  python -m womdr.entry --config CFG --mode {standin,real} --root ROOT seed SEED [--release PATH --release-sha SHA]
  python -m womdr.entry --config CFG --mode {standin,real} --root ROOT joint

The provider kind is fixed by --mode before any path is resolved. --mode real refuses before constructing the real
provider unless the release verifies in full (release.verify_release) and the loaded code matches its final manifest.
Each seed runs in its own process in registered order (one source scan, eligibility first); `joint` runs without any
label provider.

Return codes (supplement 02 finding 10; W:83): 0 complete; 4 registered stop (caught Stop); 3 CL168/CL176 run-check
failure; 5 CL168 threshold-triplet mismatch; 7 wrapper precondition (identity, marker, digest, census) failure;
1 any other failure. Only the bounded state/stop labels are printed; no exception text reaches stdout or stderr.
"""
import argparse
import json
import os
import sys

from .common import SEEDS, Stop
from .launch_history import LaunchHistory

RC_RUN_CHECKS = {'cl168_reconciliation', 'cl176_reconciliation', 'cl176_positive_tie'}
RC_THRESHOLD = {'threshold_triplet'}
RC_PRECONDITION = {'joint_census', 'joint_identity', 'matrix_digest', 'prefix_receipt', 'stage_marker', 'stage_digest',
                   'cl168_identity', 'cl176_identity', 'threshold_reference', 'seed_products'}


def return_code(st):
    if st.get('state') == 'complete':
        return 0
    stop = st.get('stop') or {}
    if st.get('unexpected') or not stop:
        return 1
    cat = stop.get('category', '')
    if st.get('step') == 'joint':
        if cat in RC_RUN_CHECKS:
            return 3
        if cat in RC_THRESHOLD:
            return 5
        if cat in RC_PRECONDITION:
            return 7
    return 4


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--mode', required=True, choices=('standin', 'real'))
    ap.add_argument('--root', required=True)
    ap.add_argument('--release')
    ap.add_argument('--release-sha')
    ap.add_argument('--launch-history')
    sub = ap.add_subparsers(dest='step', required=True)
    s = sub.add_parser('seed')
    s.add_argument('seed', type=int, choices=SEEDS)
    sub.add_parser('joint')
    a = ap.parse_args(argv)
    history = None
    try:
        from .release import check_mode
        if a.launch_history:
            history = LaunchHistory(a.launch_history, a.root, a.step, getattr(a, 'seed', None), a.mode)
        check_mode(a.root, a.mode)
        with open(a.config, encoding='utf-8') as f:
            cfg = json.load(f)
        os.makedirs(os.path.join(a.root, 'run'), exist_ok=True)
        pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if a.step == 'seed':
            from .seed_main import run_seed
            from .hooks import default_hooks
            st = run_seed(a.seed, cfg, a.mode, a.root, (a.release, a.release_sha), hooks=default_hooks(cfg),
                          pkg_root=pkg_root, history=history)
        else:
            if a.mode == 'real' and history is None:
                raise Stop('launch_history', 'real joint requires an external history')
            from .joint_main import run_joint
            st = dict(run_joint(cfg, a.root, a.mode), step='joint')
    except Stop as e:
        from .writers import stop_label
        st = {'state': 'stopped', 'stop': stop_label('entry', e), 'seed': getattr(a, 'seed', None)}
    except BaseException as e:                                     # outside run_seed/run_joint: bounded label only
        st = {'state': 'failed', 'unexpected': True, 'stop': {'category': 'entry_' + type(e).__name__[:40]}}
    if history is not None:
        try:
            history.append('exit', state=st.get('state'), category=(st.get('stop') or {}).get('category'),
                           stage=(st.get('stop') or {}).get('stage'), exit_code=return_code(st),
                           clean_refusal=st.get('clean_refusal', False))
        except OSError:
            st = {'state': 'failed', 'unexpected': True, 'stop': {'category': 'launch_history_io'}}
    print(json.dumps({'state': st.get('state'), 'seed': st.get('seed'),
                      'category': (st.get('stop') or {}).get('category')}), flush=True)
    return return_code(st)


if __name__ == '__main__':
    sys.exit(main())
