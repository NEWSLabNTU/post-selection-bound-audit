"""Run one of the four Supplement 05 cache-only steps on its assigned host."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys


TASK = 'cl788_wayformer_ledger_stage_b'
SUPPLEMENT = 'dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c'
RELEASE = '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b'
REGISTRATION = 'bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63'
SIGNATURE = '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4'
CODE = '5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a'
BINDING = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
BUILD = 'b52e4ae9e3884c0ce230120a0867e57f92f937aee2a96ec9684c6e6bc0ed2d3d'
AUTOBOT = '2f841bd8e0670309977585c933991dfe8db4feda3d9b2ca78687fd9195e41fdf'
REHEARSAL_CACHE = '3346ca5964a84631692acd91d5d16bf44da8f739519d9e763f9d0dbc289efa8e'
REHEARSAL_TRANSPORT = '32c25ea74f22772da226fa39bbf3e939c6bc85cc568e382d5d752c3c5e7b9b64'
REHEARSAL_INPUT = '50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3'
HOSTS = {'cache': 241, 'transfer': 241, 'receive': 142, 'input_check': 142}


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def bind(path, expected=None):
    value = sha256(Path(path).read_bytes()).hexdigest()
    if expected is not None and value != expected:
        raise ValueError(f'{path}: observed={value} expected={expected}')
    return dict(path=str(path), sha256=value)


def load(path):
    return json.loads(Path(path).read_bytes())


def put(path, obj):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    return bind(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('op', choices=HOSTS)
    parser.add_argument('predecessor_sha')
    parser.add_argument('--build-sha')
    args = parser.parse_args()
    op, host = args.op, HOSTS[args.op]
    prefix = '/home/thsxw/cl788' if host == 241 else '/tmp3/thsxw_wf/cl788'
    bundle = Path(__file__).resolve().parent
    if bundle != Path(prefix) / 'full01_20261130_s05/bundle':
        raise ValueError('cache step would run outside its named task directory')
    work = bundle.parent / 'full'
    meta = bundle / 'runmeta'
    code = bundle / TASK
    for name, expected in (
        ('GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md', SUPPLEMENT),
        ('GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md', RELEASE),
        ('BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md', REGISTRATION),
        ('SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md', SIGNATURE),
    ):
        bind(meta / name, expected)
    manifest = bind(code / 'SHA256SUMS_CL788_CODE_r5.txt', CODE)
    b = bind(code / 'PRODUCTION_BINDINGS_CL788.json', BINDING)
    dev = load(b['path'])['dev']
    clearance = load(meta / 'rehearsal_clearance.json')
    if clearance != dict(cache_sha256=REHEARSAL_CACHE, scope='rehearsal', transfer_sha256=REHEARSAL_TRANSPORT,
                         receive_sha256=REHEARSAL_TRANSPORT, input_sha256=REHEARSAL_INPUT, input_check='pass'):
        raise ValueError('signed full build needs rehearsal transfer, receive and input acceptance')

    archive = work / 'history_cache.tar'
    transfer_receipt = work / 'history_cache.receipt.json'
    cache = work / ('cache' if host == 241 else 'receive')
    build_receipt = work / ('cache.receipt.json' if host == 241 else 'cache_build_241.receipt.json')
    destination = archive if op == 'transfer' else work / op
    request = dict(step=op, bindings=b, destination=str(destination))
    if op == 'cache':
        start = bind(work / 'access_log_start.json', args.predecessor_sha)
        log = bind(meta / 'build_log_full.json', BUILD)
        witness = load(start['path'])
        if not witness['ok'] or (witness['scope'], witness['phase'], witness['build_log_sha256']) != ('full', 'start', BUILD):
            raise ValueError('full cache build has no registered pre-open append receipt')
        coverage = bind(meta / 'ego_coverage.csv', dev['coverage_sha256'])
        request.update(coverage=coverage['path'], build_log=log)
    elif op == 'receive':
        request.update(archive=str(archive), transfer_receipt=bind(transfer_receipt, args.predecessor_sha))
    else:
        source_receipt = bind(build_receipt, args.build_sha if op == 'input_check' else args.predecessor_sha)
        source = load(source_receipt['path'])
        cache_sha = source['cache_sha256']
        index = load(bind(cache / 'INDEX.json', cache_sha)['path'])
        if (source['status'], source['host'], source['windows'], source['build_log_sha256'], source['h5_sha256'],
            source['window_manifest_sha256'], len(index['windows'])) != (
                'pass', 241, 2915, BUILD, dev['h5']['sha256'], dev['windows']['sha256'], 2915):
            raise ValueError('241 receipt does not bind the full registered historical cache')
        request.update(cache=str(cache), cache_sha256=cache_sha)
        if op == 'transfer':
            request['build_receipt'] = source_receipt
        else:
            if not args.build_sha:
                raise ValueError('full acceptance requires the observed 241 build receipt SHA-256')
            received = load(bind(work / 'receive.receipt.json', args.predecessor_sha)['path'])
            if (received['cache_sha256'], received['members']) != (cache_sha, 2916):
                raise ValueError('transfer and received members disagree')
            request.update(scope='full', autobot=bind(meta / 'autobot_positive_L.json', AUTOBOT),
                           cache_bindings={k: source[k] for k in ('h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256')})

    req = put(work / (op + '.request.json'), request)
    rel = put(work / (op + '.release.json'), dict(schema='cl788-step-release-v1',
              approved_by='owner-supplied Supplement 05 r2 and signed build registration', request_sha256=req['sha256'],
              step=op, host=host, code_sha256=CODE, release_sha256=RELEASE, supplement_05_sha256=SUPPLEMENT,
              registration_sha256=REGISTRATION, signature_sha256=SIGNATURE))
    command = [sys.executable, '-B', str(code / 'code/run_stage_b_r5.py'),
               '--request', req['path'], '--request-sha', req['sha256'], '--release', rel['path'], '--release-sha', rel['sha256'],
               '--code-root', str(bundle), '--code-manifest', manifest['path'], '--code-sha', CODE]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(str(bundle / name) for name in (
        'cl471_wayformer_training/cl787_stage_a', 'cl131_post_seed2_tools/tools')),
        PYTHONDONTWRITEBYTECODE='1', CUDA_VISIBLE_DEVICES='', PYTHONBREAKPOINT='0')
    print('CL788_STEP_START', json.dumps(dict(time=now(), step=op, scope='full', host=host, command=command, parent_pid=os.getpid())), flush=True)
    proc = subprocess.run(command, env=env)
    result = dict(time=now(), step=op, scope='full', host=host, rc=proc.returncode, request_sha256=req['sha256'])
    key = {'cache': build_receipt, 'transfer': transfer_receipt, 'receive': work / 'receive.receipt.json',
           'input_check': destination / 'INPUT_PREFLIGHT.json'}[op]
    if key.is_file():
        result.update(receipt=bind(key), receipt_body=load(key))
        if op == 'transfer':
            result['archive_logical_bytes'] = archive.stat().st_size
    put(work / (op + '.step.json'), result)
    print('CL788_STEP_END', json.dumps(result, sort_keys=True), flush=True)
    return proc.returncode


if __name__ == '__main__':
    sys.exit(main())
