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

from .common import SEEDS, Stop, mechanism_exception
from .launch_history import LaunchHistory

RC_RUN_CHECKS = {'cl168_reconciliation', 'cl176_reconciliation', 'cl176_positive_tie'}
RC_THRESHOLD = {'threshold_triplet'}
RC_PRECONDITION = {'joint_census', 'joint_identity', 'matrix_digest', 'prefix_receipt', 'stage_marker', 'stage_digest',
                   'cl168_identity', 'cl176_identity', 'threshold_reference', 'seed_products'}

AUTOBOT_FIRST_READ_ROOT = Path('/REDACTED/local_v2_9fb62de2468c9b6162cf4122')
AUTOBOT_CONFIG_SHA = '9d9553cb49e23512ed1ca2e76711f687446793080e82a5c74757451d639af15d'
AUTOBOT_P12 = Path('cl436_womd_reader_implementation/s12/records/p12_29h')
AUTOBOT_S0_SOURCES = (
    ('autobot_p12.py', '491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365'),
    ('fit_h/29i/next/rebuild_s0_29i.py', '79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3'),
)
MEASURED_NEXT = 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py'
MEASURED_NEXT_SHA = '420d8d05e905bc1c3fdd07c95ab12119c766c5dfbd5fe2eac5c23323c80d2446'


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


def autobot_s0_rebuilder(stage_root, pkg_root, cfg, manifest):
    """Bind the original 29I/29K in-memory writer and its signed CSV commitment."""
    from .common import sha256_file

    versions = manifest['versions']
    if (versions.get('python'), versions.get('numpy')) != ('3.10.22', '2.2.6'):
        raise Stop('mechanism_s0', 'release must bind the first-read S0 writer runtime')
    sources = [(stage_root / AUTOBOT_P12 / rel, digest) for rel, digest in AUTOBOT_S0_SOURCES]
    for path, digest in sources:
        if manifest['files'].get(str(path)) != digest or sha256_file(path) != digest:
            raise Stop('mechanism_s0', 'original in-memory S0 source differs from the release')
    sys.path[:0] = [str(path.parent) for path, _ in sources]
    for path, _ in sources:
        module = import_module(path.stem)
        if Path(module.__file__).resolve() != path:
            raise Stop('mechanism_s0', 'original in-memory S0 source came from another path')
    rebuilder = sys.modules['rebuild_s0_29i']
    writer = rebuilder.bind_s0_writer(Path(pkg_root) / 'cl298')
    expected = cfg['s0_features'][str(SEEDS[-1])][1]

    def rebuild(cache):
        return rebuilder.RebuiltS0(tuple(cache.ids), tuple(cache.indices), expected, writer)

    return rebuild


def run_autobot_entry(a, pkg_root):
    """Run the three seeds and hand the report to the holder's in-process projection sink."""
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
    verified = release.verify_release(*release_args, cfg, a.root, 'real', autobot_mechanism=True)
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
    rebuild_s0 = autobot_s0_rebuilder(stage_root, pkg_root, cfg, verified.code_manifest)
    from parts_30p import prestart
    from .seed_main import check_seed_order

    release.match_manifest(verified, cfg, pkg_root)
    receive_summary = measured.packets.receive_summary
    check_seed_order(a.root, SEEDS[0])
    histories = {seed: LaunchHistory(path, a.root, 'seed', seed, 'real')
                 for seed, path in zip(SEEDS, a.seed_history)}
    os.makedirs(root / 'run', exist_ok=True)
    protected_writer = Writer(a.root)
    with prestart(workers=8), measured.Engine31H2() as eng:
        products, ids = autobot_first_read()
        statuses, reports = ports.run_owner(measured_next=measured, ports=ports, products=products, ids=ids,
                                           eng=eng, cfg=cfg, root=a.root, release=release_args, pkg_root=pkg_root,
                                           histories=histories, protected_writer=protected_writer,
                                           rebuild_s0=rebuild_s0)
        for seed, status in zip(SEEDS, statuses):
            stop = status.get('stop') or {}
            histories[seed].append('exit', state=status['state'], category=stop.get('category'),
                                   stage=stop.get('stage'), exit_code=return_code(status),
                                   clean_refusal=status.get('clean_refusal', False))
        for seed in SEEDS[len(statuses):]:
            histories[seed].append('not_started')
    if reports is not None:
        receive_summary(reports, protected_writer)
    return statuses[-1]


def _holder_failure(exc):
    # The original launcher already binds fd 2 to the private capture.
    # Keep its original traceback, never print arbitrary exception text or fields.
    mechanism_exception(exc)
    if type(exc) is ValueError and exc.args == ('training-gap',) and hasattr(exc,'training_gap_rows'):
        import sys
        print(json.dumps(dict(stage='training-gap', issues=exc.training_gap_rows),
                         sort_keys=True, allow_nan=False), file=sys.stderr, flush=True)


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
        if a.step == 'autobot-mechanism':
            _holder_failure(e)
        from .writers import stop_label
        st = {'state': 'stopped', 'stop': stop_label('entry', e), 'seed': getattr(a, 'seed', None)}
    except BaseException as e:                                     # outside run_seed/run_joint: bounded label only
        if a.step == 'autobot-mechanism':
            _holder_failure(e)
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
