"""Send the saved, plan-bound reference smoke operation through the approved transport."""

import hashlib
import json
import sys

import run_118_saved_script
from run_smoke_118 import HERE


PLAN_SHA = '1c81c4d35a812f30a9bb2c3c7b36b7788c5bc895913be3a0eedb21fd089b328f'
SOURCES = {'prepare': ('prepare_reference_smoke_118.py', 'f46528e7f126c66714ad683f1c60d23ce46875e5a1f854152268c88eafb9cf43'),
           'segment': ('supervise_reference_smoke_118.py', '0c8c9ed006afc50fdf11ea392c1ccb5032a2fbbf88e4bcf4d0d8408381304700')}


def main():
    operation, = sys.argv[1:]
    if operation not in ('prepare', 'a', 'b', 'c'):
        raise ValueError('Unknown reference smoke operation')
    if hashlib.sha256((HERE / 'REFERENCE_SMOKE_PLAN_CL829_118.md').read_bytes()).hexdigest() != PLAN_SHA:
        raise ValueError('Reference smoke plan changed')
    script, expected = SOURCES['prepare' if operation == 'prepare' else 'segment']
    if hashlib.sha256((HERE / script).read_bytes()).hexdigest() != expected:
        raise ValueError('Reference smoke script changed')
    print('REFERENCE_SMOKE_BINDINGS', json.dumps({'plan_sha256': PLAN_SHA, 'script': script, 'sha256': expected}), flush=True)
    arguments = [PLAN_SHA] if operation == 'prepare' else [operation]
    sys.argv = [run_118_saved_script.__file__, script, 'reference_smoke_' + operation,
                '--args', json.dumps(arguments), '--timeout', '1300' if operation != 'prepare' else '90']
    run_118_saved_script.main()


if __name__ == '__main__':
    main()
