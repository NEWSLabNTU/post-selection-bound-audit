# v2: fix numeric parser consuming sentence-final period; criteria and input unchanged.
"""Saved, synthetic checks of the consultation's logic; no label access or API."""
from itertools import product
from math import erf, sqrt
from decimal import Decimal
from pathlib import Path
import re

root = Path(__file__).resolve().parent
packet = (root / 'PACKET_FABLE_THREE_RECOMMENDATIONS.md').read_text(encoding='utf-8')
states = ('NA', 'zero', 'positive', 'negative')
rows = []
for j_usable, wide, j, h, hd in product((False, True), (False, True), states[1:], states, states):
    j_only = j_usable and (wide or j in ('positive', 'negative'))
    s3 = j_usable and (wide or any(q in ('positive', 'negative') for q in (j, h, hd)))
    rows.append((j_usable, wide, j, h, hd, j_only, s3))
checks = {}
checks['S3_is_superset_given_fixed_inputs'] = all(not r[5] or r[6] for r in rows)
checks['J_unavailable_aux_positive_does_not_trigger'] = any(not r[0] and r[3] == 'positive' and not r[6] for r in rows)
checks['J_narrow_contains_zero_aux_NA_does_not_trigger'] = (True, False, 'zero', 'NA', 'zero', False, False) in rows
print('enumerated_state_rows', len(rows), '(unavailable-J width/sign placeholders are ignored)')
for r in rows:
    if r == (True, False, 'zero', 'NA', 'zero', False, False) or r == (False, False, 'zero', 'positive', 'zero', False, False):
        print('nonappend_counterexample', r)

# Event containment bounds the actual band error, not its nominal label.
# A deliberately miscalibrated synthetic band misses zero on 20/100 states.
band_excludes_zero = set(range(20))
direction = set(range(20))
checks['subset_alone_does_not_imply_nominal_5pct'] = direction <= band_excludes_zero and len(direction)/100 > .05
print('synthetic_subset_counterexample: direction_subset=True, band_error=0.20, direction_error=0.20, nominal_label=0.05')

# Normal symmetric illustration only: no model for D5 or development coverage.
ratio = 2.09/1.52
coverage = erf((1.96/ratio)/sqrt(2))
print('normal_illustration_only: ratio=', ratio, 'coverage=', coverage)
checks['normal_illustration_rounds_85pct'] = round(100*coverage) == 85

x = Decimal(re.search(r'e_X=([0-9]+\.[0-9]+)', packet).group(1))
y_signed = Decimal(re.search(r'e_Y=(-[0-9]+\.[0-9]+)', packet).group(1))
e = (x+y_signed)/2
delta = (x-y_signed)/2
# Set both exposure components to zero and allow block-dependent raw arm gaps.
gap_x, gap_y = x, -y_signed
checks['heterogeneous_arm_gap_reproduces_e_without_exposure_component'] = (gap_x-gap_y)/2 == e
print('from_packet_rounded_points:', 'gap_X=', gap_x, 'gap_Y=', gap_y, 'e=', e, 'delta=', delta)

# Original support and four-model common support need not give the same sign.
first_original = (10 + (-1))/2
first_common = -1
second_common = 2
checks['original_positive_does_not_imply_common_positive'] = first_original > 0 and first_common < 0 and second_common > 0
print('support_counterexample: first_original=', first_original, 'first_common=', first_common, 'second_common=', second_common)

# A selected publication set can have a higher direction fraction even if
# stopping cannot create a new individual direction statement.
print('availability_illustration: before 20 directions / 100 cases; after dropping 50 nondirections, 20/50. Full disclosure of unavailable cases preserves the denominator.')
checks['losing_directions_is_not_general_selection_immunity'] = 20/50 > 20/100
for name, ok in checks.items():
    print(name, 'observed='+str(ok), 'expected=True')
print('RESULT:', 'PASS' if all(checks.values()) else 'FAIL')
raise SystemExit(0 if all(checks.values()) else 1)
