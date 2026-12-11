"""Run a planned extraction, fit or pair comparison on the complete bound cluster input."""

import argparse
import re

from prepare_cluster_cpu_job import SOURCES
from run_durable_cpu_job import ROOTS, run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('241', '243'))
    parser.add_argument('operation', choices=('extract', 'fit_a', 'fit_b', 'compare', 'explicit_fit_a', 'explicit_fit_b', 'compare_explicit'))
    parser.add_argument('cluster_spec_sha256')
    parser.add_argument('--endpoint-receipt-sha256')
    args = parser.parse_args()
    if not re.fullmatch('[0-9a-f]{64}', args.cluster_spec_sha256):
        raise ValueError('The cluster input spec digest is required')
    fit = args.operation in ('fit_a', 'fit_b', 'explicit_fit_a', 'explicit_fit_b')
    if fit and (args.endpoint_receipt_sha256 is None or not re.fullmatch('[0-9a-f]{64}', args.endpoint_receipt_sha256)):
        raise ValueError('Fitting requires the completed endpoint receipt digest')
    stage = ROOTS[args.host] + '/cluster_v1'
    program = f'''import hashlib, json, sys
from pathlib import Path
stage = Path({stage!r})
expected = {SOURCES!r}
for name, digest in expected.items():
    if hashlib.sha256((stage / name).read_bytes()).hexdigest() != digest:
        raise ValueError('A staged clustering module changed')
spec = stage / 'cluster_input_spec.json'
if hashlib.sha256(spec.read_bytes()).hexdigest() != {args.cluster_spec_sha256!r}:
    raise ValueError('Cluster input spec changed')
sys.path.insert(0, str(stage))
'''
    if args.operation == 'extract':
        program += f'''from extract_cluster_endpoints import main
sys.argv = ['extract_cluster_endpoints.py', str(spec), {args.cluster_spec_sha256!r}, str(stage / 'endpoints_v1')]
main()
print('ENDPOINT_RECEIPT_SHA256', hashlib.sha256((stage / 'endpoints_v1/complete.json').read_bytes()).hexdigest(), flush=True)
'''
    elif fit:
        label = args.operation[-1].upper()
        explicit = args.operation.startswith('explicit_')
        filename = ('intention_explicit_' if explicit else 'intention_') + label + '.pkl'
        program += f'''from fit_cluster_from_endpoints import main
sys.argv = ['fit_cluster_from_endpoints.py', str(spec), {args.cluster_spec_sha256!r}, str(stage / 'endpoints_v1/complete.json'), {args.endpoint_receipt_sha256!r}, str(stage / {filename!r})]
'''
        if explicit:
            program += "sys.argv.append('--explicit-random-state')\n"
        program += 'main()\n'
    else:
        explicit = args.operation == 'compare_explicit'
        prefix = 'intention_explicit_' if explicit else 'intention_'
        program += f'''from compare_cluster_outputs import main
first, second = stage / {prefix + 'A.pkl'!r}, stage / {prefix + 'B.pkl'!r}
sys.argv = ['compare_cluster_outputs.py', str(first), str(second)]
status = main()
receipt = {{'bitwise_equal': status == 0, 'comparator_return_code': status,
           'explicit_random_state_pair': {explicit!r},
           'first_sha256': hashlib.sha256(first.read_bytes()).hexdigest(),
           'second_sha256': hashlib.sha256(second.read_bytes()).hexdigest()}}
with (stage / {args.operation + '_receipt.json'!r}).open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print('CLUSTER_PAIR_COMPARISON', json.dumps(receipt, sort_keys=True), flush=True)
'''
        if explicit:
            program += "if status:\n    raise ValueError('The explicitly seeded clustering pair is still not identical')\n"
    run(args.host, 'cluster_' + args.operation + '_v1', program)


if __name__ == '__main__':
    main()
