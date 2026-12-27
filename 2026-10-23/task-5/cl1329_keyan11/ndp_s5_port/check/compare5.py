"""PC only, research 11, 2026-12-22. Property 1: compares two result digest files (reference JSON of ref_serial5b.py,
or restricted/DIGESTS.json of a lane run): every one of the 107 group rows, its seven retained controls, the group
order, and the reduction (rows, controls, diagnostics, eligibility, fault detection, whole summary).
Prints PASS only if every digest is equal; otherwise FAIL and the differing keys.  A missing file, missing group or
missing reduction is FAIL.  usage: compare5.py <A json> <B json> <out txt (new)>; exit 0 PASS, 1 FAIL."""
import json, sys
from pathlib import Path

a_path, b_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
lines, bad = [], []
try:
    A, B = json.loads(a_path.read_bytes()), json.loads(b_path.read_bytes())
except (OSError, ValueError) as exc:
    A = B = None
    bad.append('unreadable: ' + type(exc).__name__)
if A is not None:
    ga, gb = A.get('per_group', {}), B.get('per_group', {})
    if len(ga) != 107 or len(gb) != 107:
        bad.append('group count %d / %d' % (len(ga), len(gb)))
    for k in sorted(set(ga) | set(gb)):
        if k not in ga or k not in gb:
            bad.append('missing group ' + k)
            continue
        for part in ('row', 'controls'):
            if ga[k][part] != gb[k][part]:
                bad.append('group %s %s' % (k, part))
    ra, rb = A.get('reduction'), B.get('reduction')
    if not ra or not rb:
        bad.append('missing reduction')
    else:
        for part in ('groups', 'order', 'rows', 'controls', 'diagnostics', 'eligibility', 'faults', 'summary', 'proof'):
            if ra.get(part) != rb.get(part) or part not in ra:
                bad.append('reduction ' + part)
    lines.append('groups compared: %d; equal rows: %d; equal controls: %d' % (
        len(set(ga) & set(gb)), sum(ga[k]['row'] == gb[k]['row'] for k in set(ga) & set(gb)),
        sum(ga[k]['controls'] == gb[k]['controls'] for k in set(ga) & set(gb))))
    if ra and rb:
        lines.append('reduction summary A %s / B %s' % (ra.get('summary'), rb.get('summary')))
res = 'PASS' if not bad else 'FAIL'
text = '\n'.join(['A ' + str(a_path), 'B ' + str(b_path)] + lines + ['differences: %d' % len(bad)] +
                 ['  ' + x for x in bad[:60]] + ['RESULT: ' + res]) + '\n'
with out.open('x', encoding='utf8') as f:
    f.write(text)
print(text, end='')
sys.exit(0 if res == 'PASS' else 1)
