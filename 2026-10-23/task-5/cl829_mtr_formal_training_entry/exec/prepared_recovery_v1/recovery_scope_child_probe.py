"""Candidate descendant probe: no real data or GPU imports; no external path touch."""

import errno
import json
import os
import subprocess
import sys
from pathlib import Path


def main():
    policy_path = sys.argv[1]
    generation = int(sys.argv[2]) if len(sys.argv) == 3 else 1
    policy = json.loads(Path(policy_path).read_bytes())
    if any(os.environ.get(key) != value for key, value in policy['environment'].items()):
        raise RuntimeError('A descendant fell back to inherited user cache paths')
    if not sys.flags.no_site or not sys.flags.isolated or not sys.dont_write_bytecode:
        raise RuntimeError('Probe initialization flags differ')
    target = Path(policy['denied_probe'] + '_' + str(generation))
    # Both paths remain inside the originally authorized CL829 task root. The
    # sibling is intentionally absent from the narrower Landlock write roots.
    try:
        descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except PermissionError as error:
        if error.errno not in (errno.EACCES, errno.EPERM):
            raise
    else:
        os.close(descriptor)
        raise RuntimeError('Unexpected sibling write success; preserve it and stop')
    inside = Path(policy['environment']['TMPDIR']) / ('descendant_' + str(generation) + '.txt')
    with inside.open('x', encoding='utf-8') as handle:
        handle.write('synthetic task-local write\n')
    print('CL829_DESCENDANT_PROBE', json.dumps({'pid': os.getpid(), 'generation': generation,
          'denied_path': str(target), 'denied': True, 'inside_write': str(inside),
          'effective_environment': policy['environment']}, sort_keys=True), flush=True)
    if generation == 1:
        result = subprocess.run([policy['interpreter'], '-I', '-S', '-B', __file__, policy_path, '2'],
                                env=dict(os.environ), check=False, timeout=15)
        if result.returncode:
            raise RuntimeError('Grandchild probe refused')


if __name__ == '__main__':
    main()
