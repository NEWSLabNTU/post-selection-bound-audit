"""Reproduction check for batch 2 item 4 part B (research 11, 2026-12-26; PC only, reads two saved read-backs).
Compares the part-A result lines (prefix I4_) of run item4b01 (read-back look_item4b_02_done.txt) with those of part-A
run item4run03 (read-back look_item4_03_done.txt, #12664).  Every old line must appear unchanged in the new output;
the new-only lines are listed by their first three fields (expected: the added Table H column 'sact').
usage: python -I -B cmp_parta_01.py <old read-back> <new read-back>"""
import collections
import sys


def lines(p):
    with open(p, encoding='utf-8', errors='strict') as f:
        return [x.rstrip('\n') for x in f if x.startswith('I4_')]


old, new = lines(sys.argv[1]), lines(sys.argv[2])
co, cn = collections.Counter(old), collections.Counter(new)
lost = co - cn
added = cn - co
print('OLD_I4_LINES', len(old), 'NEW_I4_LINES', len(new))
print('OLD_LINES_MISSING_OR_CHANGED_IN_NEW', sum(lost.values()))
for x in sorted(lost)[:20]:
    print('  LOST', x[:300])
print('NEW_ONLY_LINES', sum(added.values()))
kinds = collections.Counter(' '.join(x.split()[:2]) + ' ' + next((t.split('=')[0] for t in x.split() if t.startswith(('H=', 'W4=', 'W2=', 'W1=', 'sact='))), '-') for x in added.elements())
for k, v in sorted(kinds.items()):
    print('  NEW_KIND', k, v)
print('RESULT', 'PASS' if not lost else 'FAIL')
