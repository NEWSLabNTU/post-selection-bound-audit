"""CL999F: counts of forbidden path fragments in the strace open trace (dispatch section 1 item 4). Prints counts only.

Each trace line that records an open/openat/openat2 call is classified as succeeded (return value >= 0) or failed;
for every fragment, the number of such lines whose path text (lower-cased) contains it is printed. No path is printed.
Fragments: the r3 driver's FORBIDDEN_INPUT_TOKENS (apply_heldout_r3.py lines 138-139), unchanged.
usage: python -I -B - TRACE  (script text on stdin)
"""
import re
import sys

TOKENS = ('.h5', 'truth', 'unlock', 'label', 'sealed', 'confirmation', 'judgement', 'scenario', 'real_fit',
          'cl149_seed2_usability_gate', '真值', '封存')
CALL = re.compile(r'\b(open|openat|openat2)\((.*)\)\s*=\s*(-?\d+)')

counts = {t: {'succeeded': 0, 'failed': 0} for t in TOKENS}
lines = calls = ok = 0
with open(sys.argv[1], encoding='utf-8', errors='replace') as trace:
    for line in trace:
        lines += 1
        m = CALL.search(line)
        if not m:
            continue
        calls += 1
        good = int(m.group(3)) >= 0
        ok += good
        text = m.group(2).lower()
        for t in TOKENS:
            if t in text:
                counts[t]['succeeded' if good else 'failed'] += 1
print('trace lines %d, open calls %d, succeeded %d, failed %d' % (lines, calls, ok, calls - ok))
for t in TOKENS:
    print('fragment %r: succeeded %d, failed %d' % (t, counts[t]['succeeded'], counts[t]['failed']))
