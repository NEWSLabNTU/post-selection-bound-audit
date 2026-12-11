"""CL674 V3/V4 (and V1 provenance) quote check: every quote in the manifest is (a) found verbatim on the cited line of the cited
record file and (b) found verbatim in the report. Prints observed and expected per quote.
usage: python -I -B check_quotes.py --manifest <manifest json> --report <report md> --out <new result file>
"""
import argparse
import json
import pathlib
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
ap = argparse.ArgumentParser()
ap.add_argument('--manifest', required=True)
ap.add_argument('--report', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
out = pathlib.Path(a.out)
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
manifest = json.loads(pathlib.Path(a.manifest).read_text(encoding='utf-8'))
report = pathlib.Path(a.report).read_text(encoding='utf-8')
lines, bad = [], []
for q in manifest:
    line = (T5/q['file']).read_text(encoding='utf-8').splitlines()[q['line'] - 1]
    in_source, in_report = q['text'] in line, q['text'] in report
    if not (in_source and in_report):
        bad.append(q['id'])
    lines.append('%s %s | %s:%d | in record line %s | in report %s | expected True True | %s'
                 % (q['id'], q['property'], q['file'], q['line'], in_source, in_report, 'PASS' if in_source and in_report else 'FAIL'))
lines.append('quotes checked %d; failing %s' % (len(manifest), bad))
for prop in ('V1', 'V3', 'V4'):
    ids = [q['id'] for q in manifest if q['property'] == prop]
    lines.append('RESULT quotes %s %s (%d quotes)' % (prop, 'PASS' if not set(ids) & set(bad) else 'FAIL', len(ids)))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
