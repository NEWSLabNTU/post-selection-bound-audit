"""Research 11, CL1329. After the original CL298 side says GO, send the pinned launch once,
or a bounded status request. Same construction as cl1323_arm241/pc_request.py.
Nothing here is sent by building or testing the package.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
WRAPPER = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
HOST = '10.4.42.241'
WORKER = 'arm241_toff_r2.py'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(ok, code):
    if not ok:
        raise SystemExit(code)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('mode', choices=('launch', 'status'))
    cli.add_argument('--request-sha256', required=True)
    args = cli.parse_args()
    pins = json.loads((HERE / 'REQUEST_PINS_TOFF.json').read_bytes())
    spec = pins['requests'][args.mode]
    request = HERE / f'{args.mode}_toff_241.sh'
    check(args.request_sha256 == spec['sha256'] == sha(request.read_bytes()), 'request SHA differs')
    check(sha(WRAPPER.read_bytes()) == WRAPPER_SHA, 'original wrapper SHA differs')
    check(sha((HERE / WORKER).read_bytes()) == pins['worker_sha256'], 'local contract SHA differs')
    contract = runpy.run_path(str(HERE / WORKER), run_name='arm241_toff_pc_contract')
    if args.mode == 'launch':
        with (HERE / 'PC_LAUNCH_ONCE_TOFF.json').open('xb') as marker:
            marker.write(contract['dump']({'at': contract['now'](), 'request_sha256': spec['sha256']}))
    run = subprocess.run([sys.executable, '-B', str(WRAPPER), HOST, '--script', str(request), '--timeout', '40'],
                         cwd=T5, capture_output=True)
    m = re.search(rb'^\[ssh_log\] #([0-9]+) host=10\.4\.42\.241 rc=[^\r\n]+\r?$', run.stdout, re.M)
    check(run.returncode == 0 and m is not None, 'wrapper receipt unavailable')
    n = int(m[1])
    logs = WRAPPER.parent / 'ssh_log' / f'{n:04d}_{HOST}'
    meta = json.loads((logs / 'meta.json').read_bytes())
    raw = (logs / 'stdout.txt').read_bytes()
    err = (logs / 'stderr.txt').read_bytes()
    check(meta['n'] == n and meta['host'] == HOST and meta['request_sha256'] == spec['sha256'] and
          sha(raw) == meta['stdout_sha256'] and sha(err) == meta['stderr_sha256'], 'wrapper receipt identity')
    if meta['rc'] not in (0, 4):
        print(json.dumps({'ssh_receipt': n, 'remote_exit': meta['rc'], 'status': 'observation_unavailable'}))
        return 4
    check(not err, 'unexpected remote stderr')
    out = json.loads(raw)
    if 'premark' in out:
        expected = contract['premark'](pins['worker_sha256'])
        expected['inputs'] = pins['input_paths_and_pins']
        check(all(out['premark'].get(k) == v for k, v in expected.items()), 'premark identity')
    if meta['rc'] == 0:
        check('premark' in out, 'missing premark')
    publication = {'ssh_receipt': n, 'remote_exit': meta['rc'], 'stdout_sha256': meta['stdout_sha256'],
                   'administrative': {k: v for k, v in out.items()
                                      if k in ('status', 'phase', 'code', 'supervisor_pid', 'premark',
                                               'supervisor', 'worker', 'hold', 'exit', 'reads')}}
    if out['status'] == 'complete':
        aggregate = contract['projection'](out)
        check(sha(contract['dump'](aggregate)) == out['exit']['aggregates_sha256'], 'aggregate receipt SHA differs')
        publication.update(aggregate)
    with (HERE / f'RECEIPT_TOFF_{n:04d}.json').open('xb') as f:
        f.write(contract['dump'](publication))
    print(json.dumps({'ssh_receipt': n, 'status': out['status'], 'remote_exit': meta['rc']}))
    return 0 if meta['rc'] == 0 else 4


if __name__ == '__main__':
    sys.exit(main())
