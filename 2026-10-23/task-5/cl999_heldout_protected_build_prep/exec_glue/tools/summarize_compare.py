"""Summarize the compare_packages_02 rows of a saved SSH stdout (prints only).
Replaces an inline python -c used once on the same file (reported); same fields.
usage: python -I -B tools/summarize_compare.py SAVED_STDOUT
"""
import json
import sys

for n, line in enumerate(open(sys.argv[1], encoding='utf-8', errors='replace'), 1):
    if not line.startswith('{"file"'):
        if line.startswith(('==', 'COMPARE02')):
            print(n, line.rstrip())
        continue
    r = json.loads(line)
    print(n, r['file'], 'metadata_differences', r['metadata_differences'], 'unexpected', r['unexpected'],
          'array_differences', [d.get('name') for d in r.get('array_differences', [])],
          'array_unexpected', r.get('array_unexpected'), 'arrays_compared', r.get('arrays_compared'),
          'elements_compared', r.get('elements_compared'))
