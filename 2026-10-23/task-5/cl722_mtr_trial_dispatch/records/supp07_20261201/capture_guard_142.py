"""Preserve the exact scoped Wayformer baseline and daemon readback."""

import sys

from capture_readback import ROUTES, remote


if __name__ == '__main__':
    ROUTES['142_guard'] = (*ROUTES['142'][:3], 'guard_readback_142.sh')
    sys.exit(remote('142_guard', sys.argv[1]))
