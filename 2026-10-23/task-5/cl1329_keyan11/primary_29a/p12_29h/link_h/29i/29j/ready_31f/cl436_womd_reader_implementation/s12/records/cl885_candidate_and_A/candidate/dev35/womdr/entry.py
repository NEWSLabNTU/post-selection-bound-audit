"""Production entry of the WOMD reader.

  python -m womdr.entry --config CFG --mode {standin,real} --root ROOT seed SEED [--release PATH --release-sha SHA]
  python -m womdr.entry --config CFG --mode {standin,real} --root ROOT joint
  python -m womdr.entry --config CFG --mode real --root ROOT --release PATH --release-sha SHA
      autobot-mechanism --seed-history HISTORY06 HISTORY07 HISTORY08

The provider kind is fixed by --mode before any path is resolved. --mode real refuses before constructing the real
provider unless the release verifies in full (release.verify_release) and the loaded code matches its final manifest.
The original `seed` and `joint` steps retain their individual process boundary. The separately released AutoBot
mechanism runs the three seeds in registered order in one owning process, with one provider scan per seed.

Return codes (supplement 02 finding 10; W:83): 0 complete; 4 registered stop (caught Stop); 3 CL168/CL176 run-check
failure; 5 CL168 threshold-triplet mismatch; 7 wrapper precondition (identity, marker, digest, census) failure;
1 any other failure. Only the bounded state/stop labels are printed; no exception text reaches stdout or stderr.
"""
import argparse
import json
import os
import sys
from importlib import import_module
from pathlib import Path

from .common import SEEDS, Stop
from .launch_history import LaunchHistory

RC_RUN_CHECKS = {'cl168_reconciliation', 'cl176_reconciliation', 'cl176_positive_tie'}
RC_THRESHOLD = {'threshold_triplet'}
RC_PRECONDITION = {'joint_census', 'joint_identity', 'matrix_digest', 'prefix_receipt', 'stage_marker', 'stage_digest',
                   'cl168_identity', 'cl176_identity', 'threshold_reference', 'seed_products'}

AUTOBOT_FIRST_READ_ROOT = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')
AUTOBOT_CONFIG_SHA = '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'
MEASURED_NEXT = 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py'
MEASURED_NEXT_SHA = '4440e2d4587ca96d16e1112e846cf3ac972b1aa3cba2865b3b60db14e560610e'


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


def autobot_first_read():
    """Use the first-read Products contract and its existing registered draw prefix."""
    import numpy as np
    from .common import PREFIX_ROWS, TOTAL_ROWS, ids_digest, sha256_bytes
    from .joint_main import Products

    products = Products(os.fspath(AUTOBOT_FIRST_READ_ROOT))
    finals = {seed: products.json(seed, 'FINAL_IDS.json') for seed in SEEDS}
    final = finals[SEEDS[0]]
    ordered = final['ids']
    n = len(ordered)
    axis = ids_digest(ordered)
    axis_keys = ('ids', 'n', 'ordered_ids_sha256', 'fold_sha256', 'mapping_sha256')
    if not n or len(set(ordered)) != n or final['n'] != n or final['ordered_ids_sha256'] != axis:
        raise Stop('joint_identity', 'invalid first-read final axis')
    if any(any(finals[seed][key] != final[key] for key in axis_keys) for seed in SEEDS[1:]):
        raise Stop('joint_identity', 'first-read seed axes differ')

    index = json.loads(products.shared('shared/INDEX_RECEIPT.json'))
    prefix = json.loads(products.shared('shared/PREFIX_RECEIPT.json'))
    matrix = products.shared('shared/SCENE_INDICES.i64')
    if (index['shape'] != [TOTAL_ROWS, n] or index['n'] != n or index['ordered_ids_sha256'] != axis
            or index['fold_sha256'] != final['fold_sha256'] or index['mapping_sha256'] != final['mapping_sha256']
            or len(matrix) != 8 * TOTAL_ROWS * n or index['matrix_sha256_int64_le_c'] != sha256_bytes(matrix)):
        raise Stop('matrix_digest', 'first-read matrix binding differs')
    raw_prefix = memoryview(matrix)[:8 * PREFIX_ROWS * n]
    digest = sha256_bytes(raw_prefix)
    if (prefix['pass'] is not True or prefix['n'] != n or prefix['rows'] != PREFIX_ROWS
            or prefix['ordered_ids_sha256'] != axis or prefix['prefix_sha256'] != digest
            or prefix['reference_sha256'] != digest):
        raise Stop('prefix_receipt', 'first-read draw prefix binding differs')
    ids = np.frombuffer(raw_prefix, dtype='<i8').reshape(PREFIX_ROWS, n).copy()
    del raw_prefix, matrix

    first = {seed: (products.csv(seed, 'ARM_GAINS.csv'), finals[seed],
                    products.json(seed, 'SEED_AGGREGATES.json')) for seed in SEEDS}
    return first, ids


def run_autobot_entry(a, pkg_root):
    """Bind the CL436 owner ports for a separately released three-seed invocation."""
    from . import environment, release
    from .common import sha256_bytes, sha256_file
    from .writers import Writer

    root = Path(a.root).resolve()
    if (a.mode != 'real' or a.launch_history or len(set(a.seed_history)) != len(SEEDS)
            or root == AUTOBOT_FIRST_READ_ROOT or AUTOBOT_FIRST_READ_ROOT in root.parents
            or root in AUTOBOT_FIRST_READ_ROOT.parents):
        raise Stop('mechanism_scope', 'real mode, an independent run root and three external histories required')
    config = Path(a.config).read_bytes()
    if sha256_bytes(config) != AUTOBOT_CONFIG_SHA:
        raise Stop('mechanism_config', 'configuration differs from the issued AutoBot input binding')
    cfg = json.loads(config)
    release_args = (a.release, a.release_sha)
    verified = release.verify_release(*release_args, cfg, a.root, 'real')
    environment.establish(cfg, a.root)

    stage_root = Path(pkg_root).resolve().parents[5]
    measured_file = stage_root / MEASURED_NEXT
    if sha256_file(measured_file) != MEASURED_NEXT_SHA:
        raise Stop('mechanism_code', 'common code differs')
    sys.path.insert(0, str(measured_file.parent))
    measured = import_module('measured_next')
    if Path(measured.__file__).resolve() != measured_file:
        raise Stop('mechanism_code', 'common code came from another path')
    native = (stage_root / measured.MECHANISM['s4cpu'][0]).with_name('libpaired_cpu.so').resolve()
    if verified.code_manifest['files'].get(str(native)) != sha256_file(native):
        raise Stop('mechanism_code', 'the 31H2 native engine differs from the release')
    ports = measured.autobot_sources()
    from parts_30p import prestart
    from .seed_main import check_seed_order

    release.match_manifest(verified, cfg, pkg_root)
    check_seed_order(a.root, SEEDS[0])
    histories = {seed: LaunchHistory(path, a.root, 'seed', seed, 'real')
                 for seed, path in zip(SEEDS, a.seed_history)}
    os.makedirs(root / 'run', exist_ok=True)
    with prestart(workers=8), measured.Engine31H2() as eng:
        products, ids = autobot_first_read()
        statuses, _ = ports.run_owner(measured_next=measured, ports=ports, products=products, ids=ids,
                                     eng=eng, cfg=cfg, root=a.root, release=release_args, pkg_root=pkg_root,
                                     histories=histories, protected_writer=Writer(a.root))
        for seed, status in zip(SEEDS, statuses):
            stop = status.get('stop') or {}
            histories[seed].append('exit', state=status['state'], category=stop.get('category'),
                                   stage=stop.get('stage'), exit_code=return_code(status),
                                   clean_refusal=status.get('clean_refusal', False))
        for seed in SEEDS[len(statuses):]:
            histories[seed].append('not_started')
    return statuses[-1]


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
    mechanism = sub.add_parser('autobot-mechanism')
    mechanism.add_argument('--seed-history', nargs=len(SEEDS), required=True, metavar='PATH')
    a = ap.parse_args(argv)
    history = None
    try:
        from .release import check_mode
        pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if a.step == 'autobot-mechanism':
            check_mode(a.root, a.mode)
            st = run_autobot_entry(a, pkg_root)
        else:
            if a.launch_history:
                history = LaunchHistory(a.launch_history, a.root, a.step, getattr(a, 'seed', None), a.mode)
            check_mode(a.root, a.mode)
            with open(a.config, encoding='utf-8') as f:
                cfg = json.load(f)
            os.makedirs(os.path.join(a.root, 'run'), exist_ok=True)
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
