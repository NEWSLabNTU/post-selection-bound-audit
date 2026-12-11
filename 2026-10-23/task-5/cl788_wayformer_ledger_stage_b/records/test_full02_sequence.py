"""Check the three-seed sequence and the only automatic serial-fallback branch."""

from pathlib import Path
from unittest.mock import patch

import coordinate_full02 as seq


def check(name, observed, expected):
    print(f'{name} observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(name)


def main():
    work = Path(__file__).resolve().parent
    stopped = dict(seed=20261006, status='stopped', reason='RuntimeError: serial audit disagrees: fixture')
    with patch.object(seq.subprocess,'run'), patch.object(seq,'wait_terminal',return_value=stopped), \
         patch.object(Path,'is_file',return_value=True), patch.object(seq.base,'read',return_value={'all_identical': False}), \
         patch.object(seq.base,'bind',return_value={'sha256':'fixture'}), patch.object(seq,'serial_route',return_value='serial') as serial:
        check('explicit audit mismatch selects serial route', seq.certificate_route(work,20261006), 'serial')
        check('only one serial fallback requested', serial.call_count, 1)
    stopped['reason'] = 'RuntimeError: training median exceeded the guard'
    with patch.object(seq.subprocess,'run'), patch.object(seq,'wait_terminal',return_value=stopped), \
         patch.object(Path,'is_file',return_value=False), patch.object(seq,'serial_route') as serial:
        observed = False
        try:
            seq.certificate_route(work,20261006)
        except RuntimeError as error:
            observed = 'training median' in str(error)
        check('guard stop is retained', observed, True)
        check('guard stop has no serial retry', serial.call_count, 0)
    run = {'runs': {'formal-s20261008-v1': {'state':'finished','result':{'status':'finished','exit_code':0,'completed_epochs':150}}}}
    with patch.object(seq.base,'read',return_value=run), patch.object(seq.time,'sleep') as sleep:
        seq.wait_third_terminal()
        check('finished epoch 150 admits third seed directly', sleep.call_count, 0)
    run['runs']['formal-s20261008-v1']['result']['completed_epochs'] = 149
    with patch.object(seq.base,'read',return_value=run):
        observed = False
        try:
            seq.wait_third_terminal()
        except RuntimeError as error:
            observed = 'required terminal' in str(error)
        check('finished 149 epochs remains ineligible', observed, True)
    print('FULL02_SEQUENCE_FIXTURE_PASS')


if __name__ == '__main__':
    main()
