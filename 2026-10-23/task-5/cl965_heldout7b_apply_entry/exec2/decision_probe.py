"""Exercise the Stage 1 read isolation on the actual projected rehearsal batch."""

import hashlib
import json
import re
import sys
from pathlib import Path


def decision(projection, scratch, rejected=None):
    from read_isolation_retry import restrict

    # The recorded input is a file allowlist. The H5 path exists only in the negative-control invocation.
    abi = restrict([projection], scratch, scratch)
    if rejected is not None:
        try:
            with rejected.open('rb'):
                pass
        except PermissionError:
            print('protected-open-denied')
            return 0
        raise ValueError('decision process opened protected input')
    raw = projection.read_bytes()
    rows = json.loads(raw)
    if any(set(row) != {'key', 'qualified'} or not isinstance(row['key'], str) or type(row['qualified']) is not bool for row in rows):
        raise ValueError('invalid decision projection')
    print(json.dumps({'landlock_abi': abi, 'projection_fields': ['key', 'qualified'], 'rows': len(rows),
                      'projection_sha256': hashlib.sha256(raw).hexdigest()}, sort_keys=True))
    return 0


def audit(root, h5):
    approved = root / 'safe_keys.json'
    prefixes = ('/usr/', '/lib/', '/etc/', '/proc/', '/dev/', '/mnt/evo/thsxw/unitraj_av2_v1/env/')
    printouts = {}
    for case in ('allowed', 'protected'):
        seen, denied = set(), 0
        trace = (root / f'{case}.trace').read_text(encoding='utf-8', errors='replace')
        for line in trace.splitlines():
            match = re.search(r'\)\s*=\s*\d+<(/[^>]+)>', line)
            if match:
                path = match.group(1)
                if path == str(approved):
                    seen.add('safe_keys')
                elif path.startswith(str(root / 'code') + '/') or path.startswith(prefixes):
                    seen.add('runtime_or_code')
                else:
                    raise ValueError('audit saw an unapproved successful open')
            elif str(h5) in line and 'EACCES' in line:
                denied += 1
        if seen != ({'runtime_or_code', 'safe_keys'} if case == 'allowed' else {'runtime_or_code'}) or denied != int(case == 'protected'):
            raise ValueError('read-set or negative case does not match expectation')
        printouts[case] = {'classes': sorted(seen), 'h5_denied': denied}
    print(json.dumps(printouts, sort_keys=True))


if __name__ == '__main__':
    if sys.argv[1] == 'audit':
        audit(*(Path(value) for value in sys.argv[2:]))
    else:
        raise SystemExit(decision(*(Path(value) for value in sys.argv[2:])))
