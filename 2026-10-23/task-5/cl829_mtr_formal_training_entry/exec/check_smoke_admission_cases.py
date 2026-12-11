"""Check registered entry refusal cases against the completed smoke configuration."""

import json
import sys
from copy import deepcopy
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')


def main():
    sys.path.insert(0, str(ROOT / 'entry'))
    import mtr_runtime
    document = json.loads((ROOT / 'configs/segment_a_supp05.json').read_bytes())
    values = {key: item['value'] for key, item in document['fields'].items()}
    options = document['mtr']
    mtr_runtime.check_options(values, options, 'segment', {})
    cases = [('accumulation', 'accumulate_grad_batches', 1), ('epochs', 'max_epochs', 39),
             ('strict_mode', 'deterministic', False), ('benchmark', 'benchmark', True)]
    report = {'positive': True, 'counterexamples': []}
    for label, field, bad_value in cases:
        changed = deepcopy(values)
        changed[field] = bad_value
        try:
            mtr_runtime.check_options(changed, options, 'segment', {})
        except ValueError as reason:
            report['counterexamples'].append({'case': label, 'rejected': True, 'reason': str(reason)})
        else:
            raise ValueError(f'Single-field admission violation was accepted: {label}')
    bad_options = deepcopy(options)
    bad_options['registered_identity'] = 'unregistered-run'
    try:
        mtr_runtime.check_options(values, bad_options, 'segment', {})
    except ValueError as reason:
        report['counterexamples'].append({'case': 'identity', 'rejected': True, 'reason': str(reason)})
    else:
        raise ValueError('Unregistered run identity was accepted')
    print(json.dumps(report, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
