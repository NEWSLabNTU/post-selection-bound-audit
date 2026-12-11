"""Reclassify the original A5 strace records; distinguish locator FDs from data reads."""

import json
import re
import sys
from pathlib import Path


def audit(root, h5):
    approved = root / 'safe_keys.json'
    runtime = ('/usr/', '/lib/', '/etc/', '/proc/', '/dev/', '/mnt/evo/thsxw/unitraj_av2_v1/env/')
    result = {}
    for case in ('allowed', 'protected'):
        seen, denied, locators = set(), 0, []
        for line in (root / f'{case}.trace').read_text(encoding='utf-8').splitlines():
            match = re.search(r'\)\s*=\s*\d+<(/[^>]+)>', line)
            if not match:
                denied += int(str(h5) in line and 'EACCES' in line)
                continue
            path = Path(match[1])
            if 'O_PATH' in line and path in (approved, root / 'scratch'):
                locators.append(path.name)
            elif path == approved:
                seen.add('safe_keys')
            elif path == root / 'code' or str(path).startswith((str(root / 'code') + '/', *runtime)):
                seen.add('runtime_or_code')
            else:
                raise ValueError('unapproved successful open in the original trace')
        expected = {'runtime_or_code', 'safe_keys'} if case == 'allowed' else {'runtime_or_code'}
        want = int(case == 'protected')
        if seen != expected or denied != want or sorted(locators) != ['safe_keys.json', 'scratch', 'scratch']:
            raise ValueError('read-set or negative case differs from the original acceptance expectation')
        result[case] = {'observed_read_classes': sorted(seen), 'expected_read_classes': sorted(expected),
                        'observed_h5_denials': denied, 'expected_h5_denials': want, 'nonreading_rule_fds': sorted(locators)}
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    audit(*(Path(value) for value in sys.argv[1:]))
