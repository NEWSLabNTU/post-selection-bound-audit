"""PC check of the table-2 run output (t2_01.py on 241; research 11, 2026-12-25).
Refuses when: SELFTEST PASS, OPEN_CHECK PASS, RC 0 or exactly one END is missing; a MUTANT1 line is not DETECTED; a
MUTANT2 line is not DIFF; a line other than DT_FILE / MUTANT1 DT names DenseTNT; for NDP, AB and WF a seed lacks its
CELL line, its 13 F0 or F0-29 G1 lines, its 20 G2 lines or its 2 G3 lines; the joint G2 block lacks 20 lines.
usage: python -I -B t2_check_01.py <call output file>"""
import re
import sys

SEEDS = ('20261006', '20261007', '20261008')


def main(path):
    lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    bad = []
    need = lambda c, why: c or bad.append(why)
    need(any(x.startswith('SELFTEST PASS') for x in lines), 'selftest')
    need(any(x.startswith('OPEN_CHECK PASS') for x in lines), 'open check')
    need('RC 0' in lines, 'rc')
    need(sum(x == 'END' for x in lines) == 1, 'end')
    for x in lines:
        if x.startswith('MUTANT1 '):
            need(x.endswith(' DETECTED'), 'mutant1: ' + x)
        if x.startswith('MUTANT2 '):
            need(x.endswith(' DIFF'), 'mutant2: ' + x)
        if re.search(r'(^|\s)DT(\s|$)', x) and not x.startswith(('DT_FILE ', 'MUTANT1 DT ')):
            need(False, 'DenseTNT line on stdout')
    need(sum(x.startswith('DT_FILE ') for x in lines) == 1, 'dt file line')
    for cell in ('NDP', 'AB', 'WF'):
        need(any(x == 'MUTANT1 %s DETECTED' % cell for x in lines), 'mutant1 missing ' + cell)
        need(any(x == 'MUTANT2 %s DIFF' % cell for x in lines), 'mutant2 missing ' + cell)
        view = 'F0-29' if cell == 'NDP' else 'F0'
        for s in SEEDS:
            need(any(x.startswith('CELL %s SEED %s GATE yes' % (cell, s)) for x in lines), 'cell %s %s' % (cell, s))
            need(sum(x.startswith('G1 %s %s %s ' % (cell, s, view)) for x in lines) == 13, 'g1 %s %s' % (cell, s))
            need(sum(x.startswith('G2 %s %s ' % (cell, s)) for x in lines) == 20, 'g2 %s %s' % (cell, s))
            need(sum(x.startswith('G3 %s %s ' % (cell, s)) for x in lines) == 2, 'g3 %s %s' % (cell, s))
        need(sum(x.startswith('G2 %s joint ' % cell) for x in lines) == 20, 'g2 joint ' + cell)
        need(any(x.startswith('JOINT_SUPPORT %s same_replaceable_set yes' % cell) for x in lines), 'support ' + cell)
    need(any(x == 'MUTANT1 DT DETECTED' for x in lines), 'mutant1 missing DT')
    if bad:
        for b in bad[:30]:
            print('REFUSE ' + b)
        print('CHECK REFUSED %d' % len(bad))
        return 1
    print('CHECK PASS lines %d' % len(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
