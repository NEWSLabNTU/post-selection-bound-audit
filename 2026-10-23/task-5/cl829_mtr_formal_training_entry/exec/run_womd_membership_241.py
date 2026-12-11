"""Run the complete planned physical join and three order replays on the prepared WOMD spec."""

import argparse
import re

from run_durable_cpu_job import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec_sha256')
    args = parser.parse_args()
    if not re.fullmatch('[0-9a-f]{64}', args.spec_sha256):
        raise ValueError('The exact prepared membership spec digest is required')
    program = f'''import hashlib, json, sys
from pathlib import Path
stage = Path('/home/thsxw/mtr_formal_241/membership_build_v1')
expected = {{'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
            'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}}
for name, digest in expected.items():
    if hashlib.sha256((stage / name).read_bytes()).hexdigest() != digest:
        raise ValueError('Mapping source changed after preparation')
spec = stage / 'womd_membership_spec.json'
if hashlib.sha256(spec.read_bytes()).hexdigest() != {args.spec_sha256!r}:
    raise ValueError('The prepared full mapping input spec changed')
print('MEMBERSHIP_SPEC_SHA256', {args.spec_sha256!r}, flush=True)
sys.path.insert(0, str(stage))
from build_membership import assert_cpu_priority, freeze
assert_cpu_priority()
output = Path('/home/thsxw/mtr_formal_241/membership_v1')
freeze(json.loads(spec.read_bytes()), output)
print('MEMBERSHIP_COMPLETE_FILE_SHA256', hashlib.sha256((output / 'complete.json').read_bytes()).hexdigest(), flush=True)
'''
    run('241', 'womd_membership_full_v1', program)


if __name__ == '__main__':
    main()
