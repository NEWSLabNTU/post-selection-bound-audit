"""CL739 supplement 11 (builder, not a check): make v1_3_final/code from v1_3_r5/code with exactly two changes:
  - cl162/run_planted.py: line 48 (S07_TIMEOUT_S comment) rebuilt from records/s3_durations_run1.out (no hand-copied
    numbers); line count unchanged;
  - inputs/addendum07_bound.md: the exact bytes of the addendum 07 freeze candidate.
usage (from the task directory): python -I -B tools/make_final_tree.py R5_CODE FINAL_CODE DURATIONS_OUT ADDENDUM07"""
import os
import re
import shutil
import sys

r5, final, dur_path, a07 = sys.argv[1:5]
if os.path.exists(final):
    raise SystemExit('exists: %s' % final)

rows = []
for ln in open(dur_path, encoding='utf-8'):
    m = re.match(r'^(supp\d\d .+?) \| .+ \| ([0-9.]+)$', ln.rstrip('\n'))
    if m:
        rows.append((m.group(1), float(m.group(2))))
g = [d for lab, d in rows if lab.endswith('G')]
p = [d for lab, d in rows if lab.endswith('P')]
if len(g) != 4 or len(p) != 4:
    raise SystemExit('expected 4 G and 4 P rows, got %d, %d' % (len(g), len(p)))
mx = max(g + p)
limit = 3600
new48 = ('S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 '
         '(tools/s3_durations.py): G_direct max %.1f s, P_del max %.1f s; %d s = %.1fx the max\n'
         % (max(g), max(p), limit, limit / mx))

shutil.copytree(r5, final)
rp = os.path.join(final, 'cl162', 'run_planted.py')
lines = open(rp, encoding='utf-8', newline='').read().splitlines(keepends=True)
if not lines[47].startswith('S07_TIMEOUT_S = 3600      # basis:'):
    raise SystemExit('line 48 is not the S07_TIMEOUT_S line: %r' % lines[47][:60])
eol = '\r\n' if lines[47].endswith('\r\n') else '\n'
old48 = lines[47]
lines[47] = new48.rstrip('\n') + eol
open(rp, 'w', encoding='utf-8', newline='').write(''.join(lines))
shutil.copyfile(a07, os.path.join(final, 'inputs', 'addendum07_bound.md'))
print('old line 48:', old48.rstrip())
print('new line 48:', lines[47].rstrip())
print('G durations', g, 'P durations', p)
