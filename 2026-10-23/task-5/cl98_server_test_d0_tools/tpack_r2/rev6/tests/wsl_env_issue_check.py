#!/usr/bin/env python3
"""WSL-only: what Windows cannot show here.  A real symlink in the root leading out is outside, with raw and resolved paths both recorded,
and an exact entry on the resolved path matches.  Standard library only; synthetic files; no statement about the server.

run in WSL: python3 -B tests/wsl_env_issue_check.py"""
import json
import os
import sys
import tempfile
import types

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

import entry_env as env  # noqa: E402


def main():
    results = {}
    with tempfile.TemporaryDirectory(prefix='cl94w') as d:
        base = os.path.realpath(d)
        purelib, elsewhere = os.path.join(base, 'purelib'), os.path.join(base, 'elsewhere')
        os.makedirs(purelib)
        os.makedirs(elsewhere)
        target = os.path.join(elsewhere, 'mod.py')
        with open(target, 'w', encoding='utf-8') as handle:
            handle.write('# synthetic\n')
        link = os.path.join(purelib, 'mod.py')
        os.symlink(target, link)
        real_import = env._metadata_version
        env._metadata_version = lambda name: '1.0'
        try:
            module = types.SimpleNamespace(__file__=link, __version__='1.0')
            report = env.import_report({'metadrive': module}, {}, purelib, None)
        finally:
            env._metadata_version = real_import
        rows = report['issues']
        results['link_leading_out_is_outside'] = [r['kind'] for r in rows] == [env.OUTSIDE_PURELIB]
        results['raw_and_real_both_recorded'] = rows[0]['raw_path'] == link and rows[0]['real_path'] == target
        results['sha_of_the_real_file'] = rows[0]['sha256'] == env._sha_or_none(target)
        exact = {'kind': env.OUTSIDE_PURELIB, 'module': 'metadrive', 'real_path': target, 'sha256': rows[0]['sha256']}
        results['entry_valid'] = env.approved_entry_problem([exact]) is None
        results['exact_entry_matches'] = env.evaluate_environment(rows, [exact])['unmatched'] == []
        results['raw_path_entry_does_not'] = len(env.evaluate_environment(rows, [dict(exact, real_path=link)])['unmatched']) == 1
    print(json.dumps(results, indent=1, sort_keys=True))
    return 0 if all(results.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
