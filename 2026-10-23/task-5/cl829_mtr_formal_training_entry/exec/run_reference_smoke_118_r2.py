"""Retry the diagnosed own-tool CLI error with unchanged reference-smoke configs."""

import hashlib
import json
import sys

import run_118_saved_script
from run_smoke_118 import HERE


PLAN_SHA = '1c81c4d35a812f30a9bb2c3c7b36b7788c5bc895913be3a0eedb21fd089b328f'
SCRIPT = 'supervise_reference_smoke_118_r2.py'
SCRIPT_SHA = '646176168f4b66dbc814bad4e2a49729abdfc51a2a6e26cddfab2c76ab5b582a'


def main():
    label, = sys.argv[1:]
    if label not in ('a', 'b', 'c'):
        raise ValueError('Unknown fixed reference smoke segment')
    if hashlib.sha256((HERE / 'REFERENCE_SMOKE_PLAN_CL829_118.md').read_bytes()).hexdigest() != PLAN_SHA:
        raise ValueError('Reference smoke plan changed')
    if hashlib.sha256((HERE / SCRIPT).read_bytes()).hexdigest() != SCRIPT_SHA:
        raise ValueError('Reference smoke supervisor changed')
    print('REFERENCE_SMOKE_BINDINGS', json.dumps({'plan_sha256': PLAN_SHA, 'script': SCRIPT, 'sha256': SCRIPT_SHA}), flush=True)
    sys.argv = [run_118_saved_script.__file__, SCRIPT, 'reference_smoke_' + label + '_r2',
                '--args', json.dumps([label]), '--timeout', '1300']
    run_118_saved_script.main()


if __name__ == '__main__':
    main()
