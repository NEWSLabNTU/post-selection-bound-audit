"""Compare the DenseTNT step-0 structure with NDPNet's without showing any DenseTNT count (research 11, 2026-12-25).
For each pair (NDP_x, DT_x) of inv_01 labels, every digit in the SIG / ARR / ARRAY / ROWS / ENTRY / FILE lines is
replaced by '#', the SHA-256 field is dropped, and the two masked line sets are compared.  Prints per pair SAME or DIFF
with the masked paths present on one side only (masked, so no DenseTNT number is printed).
usage: python -I -B inv_dt_mask_01.py <inv output>"""
import re
import sys

KINDS = ('SIG ', 'ARR ', 'ARRAY ', 'ROWS ', 'ENTRY ', 'FILE ', 'DIR ', 'TRUNC ')


def masked(lines, label):
    out = set()
    for l in lines:
        if not l.startswith(KINDS):
            continue
        parts = l.split(' ', 2)
        if len(parts) < 2 or parts[1] != label:
            continue
        rest = parts[2] if len(parts) > 2 else ''
        rest = re.sub(r'sha256=[0-9a-f]{64}', '', rest)
        out.add(parts[0] + ' ' + re.sub(r'\d+', '#', rest).strip())
    return out


lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().splitlines()
pairs = [('NDP_r', 'DT_r')] + [('NDP_%s%s' % (k, s), 'DT_%s%s' % (k, s)) for s in ('06', '07', '08')
                               for k in ('d', 'a', 's', 'c')]
for a, b in pairs:
    A, B = masked(lines, a), masked(lines, b)
    if A == B:
        print('SAME %s %s lines=%d' % (a, b, len(A)))
    else:
        print('DIFF %s %s ndp_only=%d dt_only=%d' % (a, b, len(A - B), len(B - A)))
        for x in sorted(A - B):
            print('  NDP_ONLY ' + x[:200])
        for x in sorted(B - A):
            print('  DT_ONLY ' + x[:200])
